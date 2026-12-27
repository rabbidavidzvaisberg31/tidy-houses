"""Is the way on and off every flight of stairs free? python3 stairway.py [house...]  -- wants .8 m of floor and no furniture in it at both ends"""
import sys,json,importlib,glob,os
cat={e['id']:e for e in json.load(open('site/catalog.json'))};bad=0
H=sys.argv[1:] or [os.path.basename(f)[6:-5] for f in sorted(glob.glob('site/start_*.json'))]
for h in H:
    if h=='beach' or not os.path.exists(h+'.py'):continue
    P=importlib.import_module(h).PLAN;R=P['rooms'];st=[r for r in json.load(open(f'site/start_{h}.json'))['i'] if r[3] and not r[6]]
    Y=lambda i:R[i][8] if len(R[i])>8 and R[i][8] is not None else 0
    for q in P.get('stairs',[]):
        if not isinstance(q,dict):continue
        s=q['s'];ax=q['ax'];lo,hi=(q['z0'],q['z1']) if ax==1 else (q['x0'],q['x1']);w0,w1=(q['x0'],q['x1']) if ax==1 else (q['z0'],q['z1']);k=(4,5) if ax==1 else (2,3);j=2 if ax==1 else 0;i=0 if ax==1 else 2
        for room,e,d in((q['b'],hi if s>0 else lo,s),(q['a'],lo if s>0 else hi,-s)):   # top end, foot
            r=R[room];free=(r[k[1]]-e) if d>0 else (e-r[k[0]]);o=[]
            if q.get('own') or q.get('cap')=='x':continue
            for t in st:
                c=cat.get(t[1]);
                if not c or c['k']!='f' or c.get('y') and 0:continue
                y=t[3][1]
                if not -.1<y-Y(room)<1.2:continue
                a=(t[3][j]-e)*d;b=t[3][i];sz=max(c['s'][0],c['s'][2])/2 if isinstance(c.get('s'),list) and len(c['s'])>2 else .2
                if c.get('g')=='Rugs' or (isinstance(c.get('s'),list) and c['s'][1]<.06):continue
                if -.1<a-sz*.7<.75 and a+sz>0 and b+sz*.7>w0+.15 and b-sz*.7<w1-.15:o.append((t[1],round(a,2)))
            if free<.79 or o:bad+=1;print(h,r[0],'floor %.2f'%free,o)
print('bad',bad)
