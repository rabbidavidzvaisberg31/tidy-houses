"""Large pieces standing inside one another: python3 clash.py [house ...]"""
import json,sys,glob,math
import numpy as np
C={e['id']:e for e in json.load(open('site/catalog.json'))}
def box(r):
    e=C[r[1]];w,h,d=e['s'];q=r[5];x,y,z,k=q
    if abs(x)>.05 or abs(z)>.05:return None
    a=2*math.atan2(y,k);u=np.array([math.cos(a),-math.sin(a)]);v=np.array([math.sin(a),math.cos(a)]);p=np.array([r[3][0],r[3][2]]);y0=r[3][1]
    if e['k']=='w':p=p+v*d/2;y0-=h/2
    if e['k']=='c':y0-=h
    return p,u,v,w/2,d/2,y0,y0+h
def pen(A,B):
    m=9
    for ax in(A[1],A[2],B[1],B[2]):
        ra=A[3]*abs(ax@A[1])+A[4]*abs(ax@A[2]);rb=B[3]*abs(ax@B[1])+B[4]*abs(ax@B[2]);m=min(m,ra+rb-abs(ax@(A[0]-B[0])))
        if m<=0:return 0
    return m
SK=('dr','rug','bmat')
for h in sys.argv[1:] or sorted(f[11:-5] for f in glob.glob('site/start_*.json')):
    L=[]
    for r in json.load(open(f'site/start_{h}.json'))['i']:
        e=C[r[1]]
        if r[1].startswith(SK) and e['g'] in('Doors','Rugs') or e['k']=='c' or min(e['s'][0],e['s'][2])<.12 or e['s'][1]<.10:continue
        b=box(r)
        if b:L.append((r,b,e))
    for i in range(len(L)):
        for j in range(i):
            (a,A,e),(b,B,f)=L[i],L[j]
            if a[6]==b[0] or b[6]==a[0]:continue
            hy=min(A[6],B[6])-max(A[5],B[5])
            if hy<.10:continue
            m=pen(A,B)
            if m>.08 and not((e['k']=='f' and f['k']=='f') and (max(A[5],B[5])>min(A[5],B[5])+.25)):print(f'{h:7s}{b[1]:9s}{a[1]:9s} {m:.2f} deep, {hy:.2f} high at',[round(v,2) for v in a[3]],[round(v,2) for v in b[3]])
