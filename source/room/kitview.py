"""contact sheet of kit pieces: python3 kitview.py out.png <columns> id...   (az=, el= to turn)"""
import sys,json,numpy as np,make as K;from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh;from PIL import Image,ImageDraw;from multiprocessing import Pool
AZ=[float(a[3:]) for a in sys.argv if a[:3]=='az='] or [28];EL=[float(a[3:]) for a in sys.argv if a[:3]=='el='] or [16];AV=[a for a in sys.argv[1:] if a[:3] not in('az=','el=')]
MT=json.load(open('site/mats.json'));TX={}
def col(k):
    d=MT.get(k,{'c':(.6,.6,.6)});c=np.array(d['c'],float)
    if d.get('t') and 'glass' not in d:
        t=d['t']
        if t not in TX:
            import glob;f=glob.glob(f'site/mats/{t}_d.jpg')+glob.glob(f'site/fin/{t}_d.jpg');TX[t]=(np.asarray(Image.open(f[0]).convert('RGB').resize((1,1)),float)/255)**2.2 if f else .5
        c=c*TX[t]
    return c.ravel()[:3]
def shot(m,W=330,H=330):
    V=[];N=[];C=[];X=[];G=[]
    for k,l in m.p.items():
        g=k in('clear','water');tr=.55 if g else 0
        for P,F,U,c,n in l:P=np.asarray(P,float);n=K.smooth(P,F) if n is None else np.asarray(n,float);V.append(P[F]);N.append(n[F]);C.append(np.broadcast_to(col(k)*np.asarray(c),P.shape)[F[:,0]]);X.append(np.full(len(F),2.5 if k in('glow','neon') else 0.));G.append(np.full(len(F),g))
    V,N,C,X,G=map(np.concatenate,(V,N,C,X,G));lo,hi=V.min((0,1)),V.max((0,1));t=(lo+hi)/2;R=np.linalg.norm(hi-lo)/2;k0=~G if (~G).any() else G
    if lo[1]>-.2:g=np.array([[[-30,lo[1]-.001,-30],[-30,lo[1]-.001,30],[30,lo[1]-.001,30]],[[-30,lo[1]-.001,-30],[30,lo[1]-.001,30],[30,lo[1]-.001,-30]]],float);V=np.concatenate([V,g]);N=np.concatenate([N,np.tile([0,1.,0],(2,3,1))]);C=np.concatenate([C,np.tile([.30,.36,.20],(2,1))]);X=np.concatenate([X,[0,0]]);G=np.concatenate([G,[False]*2]);k0=~G
    C[G]=C[G]*.5+.2
    s=rs.EmbreeScene();TriangleMesh(s,V.astype('f4'));a,e=np.radians([AZ[0],EL[0]]);d=np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)]);r=np.cross([0,1,0],d);r/=np.linalg.norm(r);u=np.cross(d,r);o=t+d*R*4.4;fov=.235
    y,x=np.mgrid[0:H,0:W];q=((x-W/2)/(W/2))[...,None]*r*fov-((y-H/2)/(W/2))[...,None]*u*fov-d;q=q.reshape(-1,3);q/=np.linalg.norm(q,axis=1,keepdims=True);O=np.tile(o,(len(q),1));L=np.array([.5,.75,.45]);L/=np.linalg.norm(L);I=np.tile([.62,.74,.88],(len(q),1))
    h=s.run(O.astype('f4'),q.astype('f4'),query='INTERSECT',output=1);g=h['primID'];ok=g>=0;gg=g[ok];b=np.c_[h['u'],h['v']][ok];n=N[gg,0]*(1-b[:,:1]-b[:,1:])+N[gg,1]*b[:,:1]+N[gg,2]*b[:,1:];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    p=O[ok]+q[ok]*h['tfar'][ok][:,None]+n*.004*max(1,R);sh=(s.run(p.astype('f4'),np.tile(L,(len(p),1)).astype('f4'))<0)*1.;ao=np.zeros(len(p));rg=np.random.RandomState(0)
    for i in range(8):w=n+rg.randn(len(p),3)*.6;w/=np.linalg.norm(w,axis=1,keepdims=True);ao+=(s.run(p.astype('f4'),w.astype('f4'))<0)/8
    back=(q[ok]*n).sum(1)>.02;I[ok]=C[gg]*((np.clip(n@L,0,1)*sh*1.9)[:,None]+(.25+.75*ao)[:,None]*.75)+X[gg][:,None]*C[gg]
    return (np.clip(I,0,1)**(1/2.2)*255).astype('u1').reshape(H,W,3)
def one(i):
    import kit2;ks=list(kit2.KIT2)
    try:import garage;ks+=garage.GAR
    except Exception:pass
    k=[k for k in ks if k[0]==i][0];im=Image.fromarray(shot(k[5]()));ImageDraw.Draw(im).text((5,3),i,fill=(0,0,0));return np.asarray(im)
if __name__=='__main__':
    c=int(AV[1])
    with Pool(3) as p:l=p.map(one,AV[2:],1)
    while len(l)%c:l.append(l[0]*0)
    Image.fromarray(np.concatenate([np.concatenate(l[i:i+c],1) for i in range(0,len(l),c)])).save(AV[0])
