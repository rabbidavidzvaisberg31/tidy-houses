"""What the furnishing scripts of the newer houses share: from startlib import *; H=House('chalet')  ... H.save()"""
import json,math,importlib
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
YAW=(0,90,180,-90)
class House:
    def __init__(s,h):s.h=h;s.M=importlib.import_module(h);s.P=s.M.PLAN;s.L=[];s.S={};s.y=0.;s.R=s.P['rooms'];s.lit=set()
    def a(s,id,x,z,y=0,yaw=0,t=None,wl=-1,ab=False):   # a thing on the floor of the level at hand; wl: hangs on that wall
        y+=0 if ab else s.y;r=math.radians(yaw);s.L.append([len(s.L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],0,wl]);return len(s.L)
    def on(s,h,lx,ly,lz,id,yaw=0,t=None):   # on top of h, at a place measured from its own middle
        e=s.L[h-1];c,q=math.cos(e[4]),math.sin(e[4]);return s.a(id,e[3][0]+lx*c+lz*q,e[3][2]-lx*q+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
    def w(s,r,wall,u,y,id,t=None):   # on a wall of room r, u along it, its middle y above the floor
        q=s.R[r];at=(q[4],q[2],q[5],q[3])[wall];x,z=(u,at) if wall in(0,2) else (at,u);return s.a(id,x,z,(q[8] if len(q)>8 else 0)+y,YAW[wall],t,wl=wall,ab=True)
    def c(s,r,x,z,id,t=None,on=1):   # hangs from the ceiling of room r
        q=s.R[r];v=s.P.get('vault',{}).get(r);k=s.a(id,x,z,float(__import__('vault').top(v['p'],x,z)) if v else (q[8] if len(q)>8 else 0)+(q[9] if len(q)>9 else s.P['H']),t=t,ab=True);on and s.L[k-1].append(1);return k
    def doors(s,front,back,inner,only=(),skip=(),extra={}):   # (model,color) each; doors swing into the room they serve
        EX=s.M.EXT;cab=s.P.get('lift',{}).get('cells',())   # an elevator brings its own doors
        for d in s.P['doors']:
            A,B,lo,hi,h=d[:5];out=A>=EX or B>=EX or A in s.P['out'] or B in s.P['out']
            if (A,B) in skip or A in cab or B in cab:continue
            W_=hi-lo
            if not out and W_>1.05 and (A,B) not in only:continue
            x0,x1,z0,z1=s.R[A][2:6];X0,X1,Z0,Z1=s.R[B][2:6];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0
            dw=s.P.get('round',{}).get(B,{}).get('dw')
            if dw is not None:w=dw[A] if isinstance(dw,dict) else dw   # a door out to a porch that goes round the house
            if not out:A,B=B,A;w=(w+2)%4;x0,x1,z0,z1=s.R[A][2:6]
            at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;x,z=(c,at) if w in(0,2) else (at,c);m,t=extra.get(tuple(d[:2])) or ((front if w==2 else back) if out else inner);s.a(m+('' if W_<1.3 else 'w' if W_<2.5 else 'q'),x,z,s.R[A][8] if len(s.R[A])>8 else 0,YAW[w],t,wl=w,ab=True)
    def paint(s,r,c,ws=(0,1,2,3)):
        r=[i for i in r.split()]
        for q in r:
            for w in ws:s.S[f'{q}.{w}']=['paint',c] if isinstance(c,str) else c
    def floor(s,**k):
        for r,f in k.items():s.S[r+'.5']=f if isinstance(f,list) else [f,None]
    def ceil(s,rs,f):
        for r in rs.split():s.S[r+'.4']=f
    def save(s,l=dict(t=.3,b=0,w=0,k=1)):
        json.dump(dict(i=s.L,s=s.S,l=l,settle=True),open(f'site/start_{s.h}.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K=json.load(open('site/mats.json'));rn={q[0] for q in s.R}|{'ext'};print(s.h,len(s.L),'things; unknown:',{x[1] for x in s.L}-C,{v[0] for v in s.S.values()}-set(K)-{'paint'},{k.split('.')[0] for k in s.S}-rn)
