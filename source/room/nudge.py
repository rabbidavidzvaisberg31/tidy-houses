"""Pushes apart furniture found by clash.py: python3 nudge.py [--write]. Moves the second piece named, with whatever lies on it, to the nearest free spot; run after any start_*.py named here"""
import json,sys,importlib,re
import numpy as np
src=open('clash.py').read();_a=sys.argv;sys.argv=['x','none'];exec(src[:src.index("SK=")]);sys.argv=_a
T=dict(barca=['wheat1:boilr','bc_bnc:bc_ch3'],beach=['fbox:adir','spole:adir','adir:birdb'],brown=['bs_flo:swagc'],craft=['farmt:fridge','booklow:firepl'],deco=['de_flo:de_div'],glas=['gw_cab:gw_sof'],
 lodge=['lo_wst:tub','toilet:tub'],vic=['gchr:firepl','grcl:parlor','sidet:faint','rocker:oside'],greek=['gr_cra:gr_man'])
for h,ps in T.items():
    f=f'site/start_{h}.json';J=json.load(open(f));I=J['i'];P=importlib.import_module(h).PLAN if h not in('beach','craft','vic','villa') else None
    if P is None:
        try:P=importlib.import_module(h).PLAN
        except Exception:P=None
    rooms=[list(q[2:6])+[q[8] if len(q)>8 else 0] for q in P['rooms']] if P else None
    B=lambda r:box(r) if r[1] in C else None
    solid=[r for r in I if C[r[1]]['k'] in'fw' and not(r[1].startswith('dr') and C[r[1]]['g']=='Doors') and C[r[1]]['g']!='Rugs' and C[r[1]]['s'][1]>.1 and min(C[r[1]]['s'][0],C[r[1]]['s'][2])>.12]
    doors=[r for r in I if C[r[1]]['g']=='Doors']
    for p in ps:
        m,s=p.split(':')
        for a in [r for r in I if r[1]==m]:
            for b in [r for r in I if r[1]==s]:
                A,b_=B(a),B(b)
                if not A or not b_ or min(A[6],b_[6])-max(A[5],b_[5])<.1 or pen(A,b_)<=.08:continue
                ride=[r for r in I if r is not a and (a[6]==0 or 1) and r[3][1]>=A[5]+.05 and r[3][1]<A[6]+.02 and C[r[1]]['k']!='c' and (B(r) and abs((np.array([r[3][0],r[3][2]])-A[0])@A[1])<A[3]*.98 and abs((np.array([r[3][0],r[3][2]])-A[0])@A[2])<A[4]*.98) and not(C[r[1]]['k']=='w') and C[r[1]]['s'][0]<C[a[1]]['s'][0]]
                if C[a[1]]['k']=='w':ride=[]
                oth=[(r,B(r)) for r in solid if r is not a and r not in ride];oth=[(r,q) for r,q in oth if q]
                base={id(r):pen(A,q) for r,q in oth}
                rm=[q for q in rooms or [] if q[0]-.05<=A[0][0]<=q[1]+.05 and q[2]-.05<=A[0][1]<=q[3]+.05 and abs(q[4]-A[5])<1.2]
                best=None
                for R in np.arange(.02,.90,.02):
                    for t in np.arange(0,2*np.pi,np.pi/8):
                        d=R*np.array([np.cos(t),np.sin(t)]);Q=(A[0]+d,)+A[1:]
                        if C[a[1]]['k']=='w' and abs(d@A[2])>1e-6:continue
                        if rm:
                            x0,x1,z0,z1,_=rm[0];ex=abs(A[1][0])*A[3]+abs(A[2][0])*A[4];ez=abs(A[1][1])*A[3]+abs(A[2][1])*A[4];lim=lambda lo,hi,c,e,c0:(c-e<lo-.01 and c-e<c0-e-1e-6) or (c+e>hi+.01 and c+e>c0+e+1e-6)
                            if lim(x0,x1,Q[0][0],ex,A[0][0]) or lim(z0,z1,Q[0][1],ez,A[0][1]):continue
                        if any(min(Q[6],q[6])-max(Q[5],q[5])>.1 and pen(Q,q)>(.03 if r is b else max(.02,base[id(r)]+.005)) for r,q in oth):continue
                        if any(abs(r[3][1]-Q[5])<1 and np.hypot(*(np.array([r[3][0],r[3][2]])-Q[0]))-max(A[3],A[4])*.8<.45 and np.hypot(*(np.array([r[3][0],r[3][2]])-Q[0]))<np.hypot(*(np.array([r[3][0],r[3][2]])-A[0])) for r in doors):continue
                        best=d;break
                    if best is not None:break
                print(h,m,'from',s,'room' if rm else 'no room',[round(v,2) for v in a[3]],'->',None if best is None else [round(float(v),2) for v in best],'with',[r[1] for r in ride])
                if best is not None:
                    for r in[a]+ride:r[3][0]=round(r[3][0]+float(best[0]),4);r[3][2]=round(r[3][2]+float(best[1]),4)
    if '--write' in sys.argv:json.dump(J,open(f,'w'),separators=(',',':'))
