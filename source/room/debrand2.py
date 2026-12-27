"""Second pass over the downloaded CC0 models: wipes every remaining maker's name, real or made up. Boxes are in 944-wide units.
mode t = only the marks that differ from the box's own color, f = the whole box, a color = painted flat. Runs once per model (dl_orig2/ keeps what was there)."""
import os,glob,shutil,cv2,numpy as np,sys
R={
'american_football':{0:[('f',170,84,255,172),('f',274,78,366,194),('f',342,134,440,212),('f',50,568,156,806),('f',548,186,578,212),('f',62,702,82,724)]},
'all_purpose_cleaner':{0:[('f',255,274,488,410),('f',234,530,478,882),('f',486,548,604,768),((236,240,238),262,282,480,402),((96,158,84),262,282,300,402),((236,240,238),270,570,560,850),((96,158,84),270,570,320,850),((96,158,84),510,570,560,850)]},
'multi_cleaner_bottle':{0:[('f',216,890,262,934),((58,118,132),40,536,240,930),((228,232,230),40,650,240,820),((228,232,230),272,674,474,930)]},
'long_life_food':{0:[((196,44,40),36,404,126,426),((196,44,40),313,404,401,426),((226,222,218),30,426,60,442),((226,222,218),104,426,130,442),((226,222,218),306,426,336,442),((226,222,218),380,426,406,442),('t',190,404,306,470),('t',664,210,742,234),('A',300,838,58,100,860),('t',462,777,588,812),('t',45,690,175,725),('t',320,700,470,725)]},
'CoffeeCart_01':{0:[('t',50,836,121,922)],1:[('t',322,96,352,154),('t',533,180,562,248),('t',276,243,297,314),('t',135,202,171,264),('t',210,196,230,252),('t',664,25,752,305),('t',682,400,760,640),('t',145,485,255,525),('t',345,570,378,675),('t',388,575,462,665),('t',872,536,916,614),('t',545,550,602,602),((202,112,74),411,780,492,884),('f',788,856,838,908)]},
'measuring_tape_01':{0:[('f',512,236,668,392)]},
'vintage_telephone_wall_clock':{0:[('A',197,198,11,48,0)]},
'garden_gloves_01':{0:[('t',172,648,243,697)]},
'classic_laptop':{0:[('f',421,446,468,476),('f',523,708,554,766),('f',36,366,304,494),('t',150,785,245,908),('f',246,706,268,760),('t',10,92,34,120)]},
'vintage_microwave':{0:[('t',40,222,135,246),('t',350,436,418,466)]},
'cassette_player':{0:[('f',346,730,502,758),('f',796,95,840,112),('t',4,340,24,420)]},
'vintage_video_camera':{0:[((44,42,38),7,371,114,404),('t',20,564,180,588),('t',480,226,706,247),('t',710,480,728,690),('t',92,460,168,476)]},
'vintage_stapler':{0:[('t',74,40,232,78)]},
'Television_01':{0:[('t',348,653,432,678),('t',784,43,814,110)]},
'binder_notebook':{0:[('f',172,252,252,330)]},
'Camera_01':{2:[('f',586,774,656,806)]},
'Ukulele_01':{0:[('t',489,250,592,284)]},
'television_02':{0:[('f',252,414,270,494)]},
'electric_stove':{0:[('t',620,896,640,940)]},
'boombox':{1:[('t',12,106,96,124),('t',300,850,370,868)]}}
only=sys.argv[1:]
def pics(k):return [f for f in glob.glob(f'dl/{k}/**/*',recursive=True) if f.lower().endswith(('.jpg','.png'))]
for k,D in R.items():
    if only and k not in only:continue
    O=f'dl_orig2/{k}'
    if os.path.exists(O):shutil.copytree(O,f'dl/{k}',dirs_exist_ok=True)
    else:shutil.copytree(f'dl/{k}',O)
    P=pics(k);DF=[f for f in P if 'diff' in f.lower() or 'col' in f.lower()]
    for i,L in D.items():
        d=DF[i];stem=os.path.basename(d).lower().split('_diff')[0].split('_col')[0]
        im=cv2.imread(d,cv2.IMREAD_UNCHANGED);s=im.shape[1]/944;H,W=im.shape[:2];full=np.zeros((H,W),np.uint8);flat=full.copy()
        for b in L:
            if b[0]=='A':
                _,cx,cy,r0,r1,ym=b;x0,y0,x1,y1=[int(v*s) for v in(cx-r1,cy-r1,cx+r1,cy+r1)]
            else:x0,y0,x1,y1=[int(v*s) for v in b[1:]]
            x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H);t=im[y0:y1,x0:x1,:3]
            if isinstance(b[0],tuple):t[:]=np.clip(np.array(b[0][::-1],float)+np.random.RandomState(1).randn(y1-y0,x1-x0,1)*1.5,0,255);full[y0:y1,x0:x1]=255;flat[y0:y1,x0:x1]=255;continue
            m=np.zeros((y1-y0,x1-x0),np.uint8)
            if b[0]=='f':m[:]=255
            else:
                Y,X=np.mgrid[y0:y1,x0:x1]/s;ok=np.ones(m.shape,bool)
                if b[0]=='A':r=np.hypot(X-cx,Y-cy);ok=(r>r0)&(r<r1)&(Y>ym)
                med=np.median(t[ok].reshape(-1,3).astype(float),axis=0);df=np.abs(t.astype(float)-med).max(2);th=26
                m[(df>th)&ok]=255;m=cv2.dilate(m,np.ones((max(int(3*s),3),)*2,np.uint8));m[~ok]=0
            q=int(14*s);A,B,C,E=max(x0-q,0),max(y0-q,0),min(x1+q,W),min(y1+q,H);mk=np.zeros((E-B,C-A),np.uint8);mk[y0-B:y1-B,x0-A:x1-A]=m
            z=cv2.inpaint(im[B:E,A:C,:3].copy(),mk,5,cv2.INPAINT_TELEA)
            if b[0]=='f':g=np.random.RandomState(2).randn(E-B,C-A,1)*3;z=np.where(mk[...,None]>0,np.clip(z+g,0,255),z).astype(np.uint8)
            im[B:E,A:C,:3]=z;full[B:E,A:C]|=mk
        cv2.imwrite(d,im,[cv2.IMWRITE_JPEG_QUALITY,95])
        for f in P:   # the raised lettering and the shine go too
            b=os.path.basename(f).lower()
            if f==d or not(b.startswith(stem) and any(w in b for w in('nor','rough','arm','gloss'))):continue
            m=cv2.imread(f,cv2.IMREAD_UNCHANGED);mk=cv2.resize(full,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_NEAREST);t8=m if m.dtype==np.uint8 else (m/257).astype(np.uint8);t8=t8[...,:3] if t8.ndim==3 else t8;z=cv2.inpaint(t8,mk,3,cv2.INPAINT_TELEA);z=z if m.dtype==np.uint8 else z.astype(np.uint16)*257;z=np.where(cv2.resize(flat,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_NEAREST)[...,None]>0,np.array([255,128,128]) if 'nor' in b else z,z).astype(m.dtype) if z.ndim==3 and m.dtype==np.uint8 else z
            if m.ndim==3:m[...,:3]=z
            else:m[:]=z
            cv2.imwrite(f,m,[cv2.IMWRITE_JPEG_QUALITY,95])
        print(k,i,os.path.basename(d),flush=True)
