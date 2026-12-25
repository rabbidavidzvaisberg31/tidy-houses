"""Wipes brand lettering and stickers off the downloaded CC0 models' pictures. Keeps the originals in dl_orig/."""
import os,glob,shutil,cv2,numpy as np
R={'Camera_01':[(0,(15,210,462,232)),(1,(745,573,876,648)),(1,(628,648,737,676))],'boombox':[(1,(546,378,678,512)),(1,(733,508,854,640)),(1,(716,773,837,882))],'wall_clock':[(0,(250,610,310,662))],'digital_wrist_watch':[(0,(549,460,571,522))],'rubber_boots':[(0,(443,46,505,76)),(0,(645,396,707,427)),(1,(443,46,505,76)),(1,(645,396,707,427))],'Ukulele_01':[(0,(539,210,634,264))],'fishermans_hat':[(0,(538,378,620,470))],'gaming_console':[(0,(203,666,253,914))],'measuring_tape_01':[(0,(568,336,722,414))],'plastic_thermos':[(0,(810,923,926,970))],'modified_thermos':[(0,(280,774,352,894))],'plastic_broom':[(0,(732,824,776,930))],'Television_01':[(0,(507,750,539,856))]}
def pics(k):return [f for f in glob.glob(f'dl/{k}/**/*',recursive=True) if f.lower().endswith(('.jpg','.png'))]
for k,L in R.items():
    if not os.path.exists(f'dl_orig/{k}'):shutil.copytree(f'dl/{k}',f'dl_orig/{k}')
    P=pics(k);D=[f for f in P if 'diff' in f.lower() or 'col' in f.lower()]
    for i,(x0,y0,x1,y1) in L:
        if i>=len(D):print('no picture',k,i);continue
        d=D[i];stem=os.path.basename(d).lower().split('_diff')[0].split('_col')[0]
        for f in P:
            b=os.path.basename(f).lower()
            if f!=d and not(b.startswith(stem) and ('nor' in b or 'rough' in b or 'arm' in b)):continue
            m=cv2.imread(f,cv2.IMREAD_UNCHANGED);s=m.shape[1]/1024;a,b_,c,e=[int(v*s) for v in(x0,y0,x1,y1)];q=max(int(24*s),8);A,B,C,E=max(a-q,0),max(b_-q,0),min(c+q,m.shape[1]),min(e+q,m.shape[0]);t=m[B:E,A:C].copy();mk=np.zeros(t.shape[:2],np.uint8);mk[b_-B:e-B,a-A:c-A]=255
            t8=t if t.dtype==np.uint8 else (t/257).astype(np.uint8);t8=t8[...,:3] if t8.ndim==3 else t8;z=cv2.inpaint(t8,mk,4,cv2.INPAINT_TELEA);z=z if t.dtype==np.uint8 else z.astype(np.uint16)*257
            if t.ndim==3:t[...,:3]=z
            else:t[:]=z
            m[B:E,A:C]=t;cv2.imwrite(f,m,[cv2.IMWRITE_JPEG_QUALITY,95]);print(k,os.path.basename(f))
