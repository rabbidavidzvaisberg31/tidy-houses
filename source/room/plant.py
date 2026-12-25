"""Puts the furnace, hot water, electrical panel and the rest into each house's own mechanical room -> site/start_<house>.json (run after start_*.py and restyle.py)"""
import json,math
P=dict(
 beach=dict(id='mech',box=(9.12,11.2,1.72,5.8),y=0,h=2.85,door=(9.05,3.675,3,'#f4f2ec'),s=dict(w=['paint','#eceae4'],f=['concr',None],c=['paint','#f4f3f0']),it=[
  ('furn',10.80,2.35,0,3),('wheat2',10.90,5.15,0,3),('epanl',9.75,1.72,1.45,0),('wsoft',10.1,5.58,0,2),('ductr',10.72,3.9,2.85,1),('cage',10.0,4.6,2.85,0),('cage',10.0,2.7,2.85,0),('smokd',10.0,3.7,2.85,0),('exting',9.30,5.62,0,1),('broom',9.32,2.5,0,1)]),
 vic=dict(id='boiler',box=(-6,-1.32,-3,.78),y=-2.7,h=2.35,door=(-1.33,-2.475,3,'#f4f2ec'),s=dict(w=['brickb',None],f=['concr',None],c=['darkpl',None]),it=[
  ('boilr',-5.60,-1.2,0,1),('wheat1',-5.66,.35,0,1),('epanl',-3.0,-3.0,1.45,0),('usink',-3.3,.48,0,2),('gmetr',-4.5,.66,0,2),('steelsh',-4.45,-2.73,0,0),('radc',-2.2,.64,0,2),('ladder',-2.0,-1.0,0,3),('cage',-4.4,-1.1,2.35,0),('cage',-2.3,-1.1,2.35,0),('exting',-1.5,.55,0,3),('smokd',-3.3,-2.0,2.35,0)]),
 craft=dict(id='mech',box=(-6.5,-3.02,3.02,5),y=-2.7,h=2.35,door=(-2.96,3.95,1,'#7a4a2a'),s=dict(w=['paint','#e4e0d6'],f=['concr',None],c=['darkpl',None]),it=[
  ('furn',-6.10,4.25,0,1),('wheat1',-5.05,4.68,0,2),('epanl',-4.1,3.02,1.45,0),('wsoft',-5.2,3.24,0,0),('usink',-4.05,4.70,0,2),('ductr',-5.05,3.6,2.35,0),('cage',-3.9,3.9,2.35,0),('cage',-5.4,4.0,2.35,0),('smokd',-3.5,3.4,2.35,0),('exting',-3.3,4.82,0,2)]),
 villa=dict(id='mech',box=(-4.6,-.9,-4.2,-.6),y=-2.7,h=2.35,door=(-.84,-3.75,1,'#6b3f26'),s=dict(w=['paint','#f0e6d6'],f=['cobble',None],c=['darkpl',None]),it=[
  ('boilr',-4.22,-2.5,0,1),('wsoft',-4.38,-1.15,0,1),('ptank',-3.4,-.90,0,2),('tankl',-2.55,-.6,1.55,2),('epanl',-2.1,-4.2,1.45,0),('usink',-1.45,-.90,0,2),('steelsh',-3.6,-3.93,0,0),('cage',-3.2,-2.3,2.35,0),('cage',-1.7,-2.0,2.35,0),('exting',-1.1,-1.5,0,3),('smokd',-2.4,-2.9,2.35,0)]))
WALL={'epanl','tankl'}
def go(h):
    f=f'site/start_{h}.json';d=json.load(open(f));p=P[h];old=set(d.get('pl',[]));L=[r for r in d['i'] if r[0] not in old];n=max(r[0] for r in L);new=[]
    def a(id,x,z,y,w,t=None,wl=-1):
        nonlocal n;n+=1;yaw=math.radians((0,90,180,-90)[w]);L.append([n,id,t,[x,y+p['y'],z],yaw,[0,math.sin(yaw/2),0,math.cos(yaw/2)],0,wl]+([1] if id=='cage' else []));new.append(n)
    for id,x,z,y,w in p['it']:a(id,x,z,y,w,None,w if id in WALL else -1)
    s=next((r[0] for r in L if r[1]=='steelsh' and r[0] in new),None)
    if s:
        q=next(r for r in L if r[0]==s)
        for y,id,dx in((.128,'crate',-.2),(.634,'toolb',.15),(1.14,'cardb',-.15)):a(id,q[3][0]+dx,q[3][2],y+.01,0)
    x,z,w,t=p['door'];a('drpan',x,z,0,w,t,w)
    S=d['s'];[S.__setitem__(f"{p['id']}.{k}",p['s']['w']) for k in range(4)];S[p['id']+'.4']=p['s']['c'];S[p['id']+'.5']=p['s']['f'];d['i']=L;d['pl']=new;json.dump(d,open(f,'w'));print(h,len(L),len(new))
for h in P:go(h)
