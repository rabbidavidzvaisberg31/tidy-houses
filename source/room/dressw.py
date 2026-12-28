"""Dresses the windows of a house: drapes where there is room for them, shades between the casings where there is not. python3 dressw.py [--write] houses…"""
import sys,json,math,importlib,fixlib
from fixlib import Fix,C
YAW=(0,90,180,-90)
# house: drapes (style, color, drawn), shade (style, color, drawn), kitchen and bath (style, color, drawn)
T=dict(
 beach=(('mk_wrip','#efece6',2),('mk_wrom','#efece6',3),('mk_wrol','#f6f1e6',3)),vic=(('mk_wpel','#2f5d56',4),('mk_wrol','#e6d9bd',3),('mk_wcaf','#f6f1e6',10)),craft=(('mk_wpin','#a9a39b',2),('mk_wrol','#e6d9bd',3),('mk_wcaf','#a9b99b',9)),
 villa=(('mk_wirn','#d9d2c5',2),('mk_wrom','#d9d2c5',3),('mk_wcaf','#f6f1e6',9)),ranch=(('mk_wpin','#8f9a8b',2),('mk_wven','#ffffff',4),('mk_wcaf','#e2b23e',9)),tiny=(None,('mk_wrol','#f6f1e6',3),('mk_wcaf','#8fa9bd',9)),
 lodge=(('mk_wtab','#c9584a',2),('mk_wrom','#c9a66b',3),('mk_wtab','#f6f1e6',2)),school=(None,('mk_wrol','#e6d9bd',4),('mk_wrol','#e6d9bd',4)),factory=(None,('mk_wrol','#5a6b7c',3),('mk_wmin','#e9e6df',6)),
 barca=(('mk_wirn','#c9a66b',2),('mk_wrom','#d9d2c5',3),('mk_wrom','#efece6',3)),deco=(('mk_wstp','#2f5d56',2),('mk_wven','#ffffff',4),('mk_wven','#ffffff',4)),greek=(('mk_wpel','#a77a35',4),('mk_wrol','#f6f1e6',3),('mk_wcaf','#f6f1e6',10)),
 glas=(('mk_wpin','#6d7f92',2),('mk_wrom','#efece6',3),('mk_wcaf','#f6f1e6',9)),pomo=(('mk_wrip','#8f9a8b',2),('mk_wmin','#d9c39a',5),('mk_wmin','#ffffff',5)),shot=(('mk_wbrs','#efe6d2',4),('mk_wrol','#f6f1e6',3),('mk_wcaf','#d9a9a0',9)),
 kyoto=(None,('mk_wbam','#d8d2c6',4),('mk_wbam','#d8d2c6',4)),vien=(('mk_wpin','#efece6',2),('mk_wrom','#c9a66b',3),('mk_wrol','#f6f1e6',3)),brown=(('mk_wbrs','#7a2436',4),('mk_wrol','#e6d9bd',3),('mk_wcaf','#f6f1e6',10)),
 riad=(('mk_wirn','#b98b7a',2),None,None),cargo=(None,('mk_wrol','#5a6b7c',3),('mk_wmin','#e9e6df',5)),tudor=(('mk_wirn','#7d4a45',2),('mk_wrom','#c9a66b',3),('mk_wcaf','#f6f1e6',9)),treeh=(None,('mk_wbam','#d8d2c6',4),('mk_wbam','#d8d2c6',4)),
 seven=(('mk_wpin','#c9a66b',2),('mk_wbam','#a89a88',4),('mk_wcaf','#e2b23e',9)),castle=(('mk_wirn','#7d4a45',2),None,None),paris=(('mk_wbrs','#c79a96',4),('mk_wrom','#efece6',3),('mk_wcaf','#f6f1e6',10)),
 lhouse=(('mk_wtab','#8fa9bd',2),('mk_wrol','#f6f1e6',3),('mk_wcaf','#8fa9bd',9)),jer=(('mk_wirn','#efece6',2),('mk_wrom','#efece6',3),('mk_wcaf','#f6f1e6',9)),splt=(('mk_wpin','#a9a39b',2),('mk_wmin','#ffffff',5),('mk_wcaf','#c9584a',9)),
 sovi=(('mk_wpin','#c9a66b',3),('mk_wrol','#f6f1e6',3),('mk_wcaf','#f6f1e6',9)),mobil=(('mk_wpin','#8f9a8b',2),('mk_wmin','#ffffff',5),('mk_wcaf','#e2b23e',9)),eigh=(('mk_wpel','#c79a96',4),('mk_wmin','#d9c39a',5),('mk_wmin','#ffffff',5)),
 bauh=(('mk_wrip','#a9a39b',2),('mk_wrol','#f6f1e6',3),('mk_wrol','#f6f1e6',3)),swah=(None,('mk_wrom','#efece6',3),None),palaf=(('mk_wtab','#c9584a',2),('mk_wrol','#f6f1e6',3),('mk_wcaf','#f6f1e6',9)),
 finca=(('mk_wirn','#efece6',2),('mk_wrom','#c9a66b',3),('mk_wcaf','#f6f1e6',9)),chalet=(('mk_wtab','#c9584a',2),('mk_wrol','#f6f1e6',3),('mk_wcaf','#c9584a',8)),spanish=(('mk_wirn','#d9d2c5',2),('mk_wrom','#d9d2c5',3),('mk_wcaf','#f6f1e6',9)),
 sailb=(None,('mk_wbrt','#8fa9bd',2),('mk_wbrt','#8fa9bd',2)),van=(None,('mk_wbrt','#5a6b7c',2),('mk_wbrt','#5a6b7c',2)),camper=(None,('mk_wbrt','#a9b99b',2),('mk_wbrt','#a9b99b',2)),hbot=(None,('mk_wbrt','#c9584a',2),('mk_wbrt','#f6f1e6',2)),
 yach=(('mk_wrip','#efece6',1),('mk_wrol','#f6f1e6',2),('mk_wrol','#f6f1e6',2)))
BAD=('mech','garage','base','cellar','shop','stair','stairs','hall','closet','clos','stor','store','attic','roof','deck','porch','util','laun')
def boxes(F):   # what stands and hangs in the house, as upright boxes
    B=[]
    for r in F.L:
        b=r[1].split('~')[0];e=C.get(r[1]) or C.get(b)
        if not e or r[1].startswith('mk_w'):continue
        w,h,d=e['s']
        if '~' in r[1] and b[:2]=='mk':v=r[1].split('~')[1].split('x');w,h,d=[int(q)/100 for q in v[:3]]
        elif '~h' in r[1]:h=int(r[1].split('~h')[1])/100
        c,s=abs(math.cos(r[4])),abs(math.sin(r[4]));x,y,z=r[3];k=e['k']
        if k=='d':continue
        if k=='w':
            X,Z=x+math.sin(r[4])*d/2,z+math.cos(r[4])*d/2;y0=y-h/2
        else:X,Z=x,z;y0=y-h if k=='c' else y
        a,q=(w*c+d*s)/2,(w*s+d*c)/2;B.append((X-a,y0,Z-q,X+a,y0+h,Z+q,r[1],e['g']))
    return B
def run(h,write=False,log=True):
    P=importlib.import_module(h).PLAN if h!='beach' else None
    if P is None:
        import base as P_;P=dict(win=P_.WIN,doors=P_.DOORS) if hasattr(P_,'WIN') else None
    F=Fix(h);G=F.G;F.group();B=boxes(F);n=[0,0,0];t=T[h];W={};seen=set()
    for w in P['win']:
        r,wl,a,b,y0,y1=w[:6];W.setdefault((r,wl),[]).append([a,b,y0,y1])
    D={}
    for r,R in enumerate(F.R):D[r]=R
    for (r,wl),L in W.items():
        if r>=len(F.R):continue
        R=F.R[r];lo,hi=R['lo'],R['hi'];nm=R['id'];ax=0 if wl%2==0 else 2
        if R.get('out') or R.get('sides') or any(nm.startswith(q) for q in BAD) or R.get('crv') or R.get('poly'):continue
        L.sort();g=[]
        for a,b,y0,y1 in L:
            if g and a-g[-1][1]<.42 and abs(y1-g[-1][3])<.02 and abs(y0-g[-1][2])<.02:g[-1][1]=b;g[-1][4].append((a,b))
            else:g.append([a,b,y0,y1,[(a,b)]])
        kb=any(q in nm for q in('kitch','bath','wc','pantry','galley','head','shower','wash'))
        ds=[(d['p'],d['q'],d['h']) for d in G['doors'] if (d['a']==r and d['wa']==wl) or (d['b']==r and d['wb']==wl)]
        def free(a,b,y0,y1,dep):
            if a<lo[ax]+.01 or b>hi[ax]-.01 or y1>hi[1]-lo[1]-.02:return False
            if any(p-.08<b and q+.08>a and y0<k for p,q,k in ds):return False
            if any(p-.02<b and q+.02>a and v>y0 and u<y1 and not(p>=a-.05 and q<=b+.05) for p,q,u,v in L):return False
            wp=(lo[2],lo[0],hi[2],hi[0])[wl];s=1 if wl<2 else -1;o0,o1=sorted((wp,wp+s*dep));bx=(a,lo[1]+y0,o0+.012,b,lo[1]+y1,o1) if ax==0 else (o0+.012,lo[1]+y0,a,o1,lo[1]+y1,b)
            return not any(q[0]<bx[3]-.005 and q[3]>bx[0]+.005 and q[1]<bx[4]-.005 and q[4]>bx[1]+.005 and q[2]<bx[5]-.005 and q[5]>bx[2]+.005 for q in B)
        def put(st,a,b,y0,y1,k):
            i,c,dr=st;w,hh=int((b-a)*100+.2),int((y1-y0)*100+.2);id=f'{i}~{w}x{hh}x8x{dr}';C.setdefault(id,{**C[i],'s':[w/100,hh/100,.08]});F.onwall(id,r,wl,(a+b)/2,(y0+y1)/2,c);n[k]+=1
        for a,b,y0,y1,S in g:
            if y0<.12 or y1-y0>3.0 or y1>3.6:continue
            done=False
            if t[0] and not kb and n[0]<10:
                sd=.26 if t[0][0] not in('mk_wbrs','mk_wpel') else .30;top=y1+.17
                for tp in(top,y1+.13):
                    for sdd in(sd,.18):
                        for bot in(.008,max(.008,y0-.16)):
                            if not done and free(a-sdd,b+sdd,bot,tp,.14):put(t[0],a-sdd,b+sdd,bot,tp,0);done=True
            if done:continue
            st=t[2] if kb else t[1]
            if not kb and n[1]>=14 and r not in seen:continue
            seen.add(r)
            if not st:continue
            for p,q in S:
                if st[0]=='mk_wcaf':
                    m=y0+(y1-y0)*.52
                    if free(p+.01,q-.01,y0+.02,m,.075):put(st,p+.004,q-.004,y0+.028,m,2);continue
                    continue
                if st[0] in('mk_wbrt','mk_wtab'):
                    e=.05 if st[0]=='mk_wbrt' else .16
                    if free(p-e,q+e,y0-.05,y1+.05 if e<.1 else y1+.14,.05):put(st,p-e,q+e,y0-.05,y1+.05 if e<.1 else y1+.14,1)
                    continue
                if q-p<.35:continue
                if free(p+.01,q-.01,y0+.45*(y1-y0),y1-.002,.07):put(st,p+.004,q-.004,y0+.030,y1-.003,1)
    print(h,'drapes',n[0],'shades',n[1],'kitchen',n[2],end=' ')
    if write:F.save()
    else:print()
if __name__=='__main__':
    A=[a for a in sys.argv[1:] if a[0]!='-'] or [h for h in T if h!='beach']
    for h in A:run(h,'--write' in sys.argv)
