"""Doors stand 1.5 mm deeper than the face of the wall, so no leaf lies in the plane of its own casing. python3 doorset.py house..."""
import sys,json,importlib
for h in sys.argv[1:]:
    R=importlib.import_module(h).PLAN['rooms'];f=f'site/start_{h}.json';d=json.load(open(f));n=0
    for r in d['i']:
        if not(r[1][:2]=='dr' and r[3] and r[7]>=0) or r[1][:6] in('drying','dresse'):continue
        x,y,z=r[3];w=r[7]
        for q in R:
            if w>3 or abs((q[8] if len(q)>8 else 0)-y)>.05:continue
            pl=(q[4],q[2],q[5],q[3])[w];k=0 if w in(1,3) else 2;o=2-k;lo,hi=(q[2],q[3]) if o==0 else (q[4],q[5])
            g=(r[3][k]-pl)*(1 if w<2 else -1)
            if lo<r[3][o]<hi and min(abs(g),abs(g-.01))<.0006:r[3][k]=round(r[3][k]+(-.0015 if w<2 else .0015),4);n+=1;break
    json.dump(d,open(f,'w'),separators=(',',':'));print(h,'doors set',n)
