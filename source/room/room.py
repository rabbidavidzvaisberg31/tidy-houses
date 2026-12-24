"""Builds the empty living room and bakes its daylight: lightmaps, light grid and reflections -> site/room.bin"""
import numpy as np,json,struct,zlib,sys,make as K; from math import pi; from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh; import cv2; from scipy.ndimage import gaussian_filter,zoom; from multiprocessing import Pool
W,H,D=6.4,2.75,5.4;x0,z0=-W/2,-D/2;QF=.15 if '--fast' in sys.argv else 1
WB=(-1.75,1.35,.42,2.38);WL=(-1.35,.95,.0,2.38)      # back window x0,x1,y0,y1; left window z0,z1,y0,y1
U0=.73;SUN=np.array([-np.sin(.13*2*pi)*np.cos(.55),np.sin(.55),-np.cos(.13*2*pi)*np.cos(.55)]);SC=np.array([1.,.90,.76])*15
hd=cv2.imread('hd/lakeside.hdr',-1)[:,:,::-1].astype(float);hd=np.minimum(hd,np.percentile(hd,99.5));hd=zoom(hd,(.25,.25,1),order=1)
sky_e=hd*(5.5/np.mean(hd[:hd.shape[0]//2]));print('sky',sky_e[:128].mean((0,1)).round(2))
def sky(d):
    u=(U0+np.arctan2(d[:,0],-d[:,2])/(2*pi))%1;v=np.arccos(np.clip(d[:,1],-1,1))/pi;h,w=sky_e.shape[:2];return sky_e[np.minimum((v*h).astype(int),h-1),np.minimum((u*w).astype(int),w-1)]
# planes: name, origin, u axis, v axis (metres), size, normal, albedo, hole (u0,u1,v0,v1)
PL=[('floor',(x0,0,z0),(1,0,0),(0,0,1),W,D,(0,1,0),(.42,.31,.21),None),('ceil',(x0,H,z0),(1,0,0),(0,0,1),W,D,(0,-1,0),(.84,.84,.83),None),
 ('back',(x0,H,z0),(1,0,0),(0,-1,0),W,H,(0,0,1),(.76,.74,.70),(WB[0]-x0,WB[1]-x0,H-WB[3],H-WB[2])),('front',(x0,H,-z0),(1,0,0),(0,-1,0),W,H,(0,0,-1),(.76,.74,.70),None),
 ('left',(x0,H,z0),(0,0,1),(0,-1,0),D,H,(1,0,0),(.76,.74,.70),(WL[0]-z0,WL[1]-z0,H-WL[3],H-WL[2])),('right',(-x0,H,z0),(0,0,1),(0,-1,0),D,H,(-1,0,0),(.76,.74,.70),None)]
def trims():
    G={k:K.M() for k in('back','left','front','right')}
    def bx(g,w,h,d,c,ry=0,mat='white',r=.003):K.B(G[g],mat,w,h,d,c,r=r,seg=.35,ry=ry)
    dp=.14
    def window(g,a0,a1,y0,y1,n,put):
        w=a1-a0;c=(a0+a1)/2;e=.012
        put(w+2*e,e*2,dp,c,y1+e-.0,-dp/2);
        for s,a in((-1,a0),(1,a1)):put(e*2,y1-y0,dp,a+s*e,(y0+y1)/2,-dp/2)
        put(w+(.12 if y0>.1 else 0),.03,dp+(.06 if y0>.1 else 0),c,y0-.015+(.0 if y0>.1 else .002),-dp/2+(.03 if y0>.1 else 0))
        f=.045
        for i in range(n+1):put(f if 0<i<n else f*1.0,y1-y0,.05,a0+w*i/n+(f/2 if i==0 else -f/2 if i==n else 0),(y0+y1)/2,-dp+.03)
        for y in(y0+f/2,y1-f/2):put(w,f,.05,c,y,-dp+.03)
        cs=.075
        for s,a in((-1,a0),(1,a1)):put(cs,y1-y0+cs+(.0 if y0>.1 else 0),.018,a+s*cs/2,(y0+y1+cs)/2,.009)
        put(w+2*cs,cs,.02,c,y1+cs/2,.010)
    window('back',*WB,3,lambda w,h,d,a,y,o:bx('back',w,h,d,(a,y,z0+o)));window('left',*WL,2,lambda w,h,d,a,y,o:bx('left',w,h,d,(x0+o,y,a),ry=pi/2))
    b=.11;t=.016
    bx('back',W,b,t,(0,b/2,z0+t/2));bx('front',W,b,t,(0,b/2,-z0-t/2));bx('right',D,b,t,(-x0-t/2,b/2,0),ry=pi/2)
    for a,e in((z0,WL[0]-.075),(WL[1]+.075,-z0)):bx('left',e-a,b,t,(x0+t/2,b/2,(a+e)/2),ry=pi/2)
    return {k:v.parts()[0] for k,v in G.items()}
def quads(p):
    n,o,u,v,sw,sh,nn,al,h=p;o,u,v=map(np.array,(o,u,v));e=.03;us=[-e,sw+e];vs=[-e,sh+e]
    if h:us=[-e,h[0],h[1],sw+e];vs=[-e,h[2],min(h[3],sh+(0 if h[3]<sh-.01 else e)),sh+e]
    P=[];
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            if h and i==1 and j==1:continue
            if us[i+1]-us[i]<1e-4 or vs[j+1]-vs[j]<1e-4:continue
            P.append([o+u*a+v*b for a,b in((us[i],vs[j]),(us[i+1],vs[j]),(us[i+1],vs[j+1]),(us[i],vs[j+1]))])
    P=np.array(P).reshape(-1,3);k=np.arange(0,len(P),4)[:,None];F=np.concatenate([k+[0,1,2],k+[0,2,3]]);N=np.cross(P[1]-P[0],P[3]-P[0]);
    if N@np.array(nn)<0:F=F[:,::-1]
    return P,F
T=trims();P=[];F=[];ow=[];o=0
for i,p in enumerate(PL):
    a,b=quads(p);P.append(a);F.append(b+o);ow+=[i]*len(b);o+=len(a)
for k in T:P.append(T[k]['P']);F.append(T[k]['F']+o);ow+=[9]*len(T[k]['F']);o+=len(T[k]['P'])
P=np.concatenate(P);F=np.concatenate(F);ow=np.array(ow);FN=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);FN/=np.linalg.norm(FN,axis=1,keepdims=True)+1e-12
S=rs.EmbreeScene();TriangleMesh(S,P[F].astype('f4'));TX=.05;RAD=None;TRIM=np.array([1.2,1.15,1.05])
def shape(p):return int(round(p[5]/TX)),int(round(p[4]/TX))
def texels(p):
    h,w=shape(p);u,v=np.meshgrid((np.arange(w)+.5)*p[4]/w,(np.arange(h)+.5)*p[5]/h);return np.array(p[1])+u.reshape(-1,1)*np.array(p[2])+v.reshape(-1,1)*np.array(p[3])
def radiance(O,Dr,prim=False):
    h=S.run(O.astype('f4'),Dr.astype('f4'),output=1);t=h['primID'];hit=t>=0;c=np.zeros((len(O),3));c[~hit]=sky(Dr[~hit])*(1 if prim else 1);q=O+Dr*h['tfar'][:,None];w=ow[np.maximum(t,0)]
    for i,p in enumerate(PL):
        k=hit&(w==i)
        if k.any():
            r=q[k]-np.array(p[1]);a=(r@np.array(p[2]))/p[4];b=(r@np.array(p[3]))/p[5];R=RAD[i];hh,ww=R.shape[:2];x=np.clip(a*ww-.5,0,ww-1.001);y=np.clip(b*hh-.5,0,hh-1.001);i0=x.astype(int);j0=y.astype(int);fx=(x-i0)[:,None];fy=(y-j0)[:,None];i1=np.minimum(i0+1,ww-1);j1=np.minimum(j0+1,hh-1);c[k]=(R[j0,i0]*(1-fx)+R[j0,i1]*fx)*(1-fy)+(R[j1,i0]*(1-fx)+R[j1,i1]*fx)*fy
    k=hit&(w==9);c[k]=TRIM*(.8+.4*np.abs(FN[t[k],1:2]));return c
def gather(O,N,n,seed):
    N=np.asarray(N,float);a=np.array([0,1.,0]) if abs(N[1])<.9 else np.array([1.,0,0]);t=np.cross(a,N);t/=np.linalg.norm(t);b=np.cross(N,t);g=np.random.RandomState(seed);acc=np.zeros((len(O),3));O=O+N*.003
    for k in range(n):
        r=np.sqrt((k+g.rand(len(O)))/n);ph=2*pi*(k*.618034+g.rand(len(O))*.35);d=(r*np.cos(ph))[:,None]*t+(r*np.sin(ph))[:,None]*b+np.sqrt(1-r*r)[:,None]*N;acc+=radiance(O,d)
    return acc/n
def job(a):
    global RAD
    i,rad,n,s=a;RAD=rad;p=PL[i];return gather(texels(p),p[6],n,s).reshape(*shape(p),3)
def job2(a):
    global RAD
    O,N,rad,n,s=a;RAD=rad;return gather(O,N,n,s)
if __name__=='__main__':
    sun=[]
    for p in PL:
        O=texels(p)+np.array(p[6])*.004;nl=max(0,np.dot(p[6],SUN));vis=S.run(O.astype('f4'),np.tile(SUN,(len(O),1)).astype('f4'),query='DISTANCE')>50;sun.append((vis*nl).reshape(*shape(p),1)*SC)
    rad=[s*np.array(p[7]) for s,p in zip(sun,PL)]
    with Pool(4) as pool:
        for it in range(4):
            n=int((96,96,128,420)[it]*QF);E=pool.map(job,[(i,rad,n,it*7+i) for i in range(6)]);E=[np.stack([gaussian_filter(e[:,:,c],1.0 if it==3 else 1.5,mode='nearest') for c in range(3)],2) for e in E];rad=[(s+e)*np.array(p[7]) for s,e,p in zip(sun,E,PL)];print(it,[round(float(e.mean()),2) for e in E],flush=True)
        TRIM=np.array(E[2]).mean((0,1))*.8;gx,gy,gz=14,6,12;gr=np.stack(np.meshgrid(np.arange(gx),np.arange(gy),np.arange(gz),indexing='ij'),-1).reshape(-1,3)
        O=np.array([x0,0,z0])+(gr+.5)/[gx,gy,gz]*[W,H,D];Ns=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)];A=pool.map(job2,[(O,n,rad,int(500*QF),k) for k,n in enumerate(Ns)])
    RAD=rad;w,h=512,256;u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);th=v*pi;ph=(u-.5)*2*pi;d=np.stack([np.sin(th)*np.sin(ph),np.cos(th),-np.sin(th)*np.cos(ph)],2).reshape(-1,3);C0=np.array([0,1.25,.2]);pano=np.minimum(radiance(np.tile(C0,(len(d),1)),d).reshape(h,w,3),24)
    # blurred copies for rough reflections
    lv=[pano];b=pano.reshape(128,2,256,2,3).mean((1,3));src=pano.reshape(64,4,128,4,3).mean((1,3))
    def dirs(w,h):u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);t=v*pi;p=(u-.5)*2*pi;return np.stack([np.sin(t)*np.sin(p),np.cos(t),-np.sin(t)*np.cos(p)],2).reshape(-1,3),np.sin(t).ravel()
    ds,sa=dirs(128,64);s2=src.reshape(-1,3)
    for (w_,h_),e in(((128,64),90),((64,32),28),((32,16),9),((32,16),3)):
        dt,_=dirs(w_,h_);k=np.clip(dt@ds.T,0,1)**e*sa;k/=k.sum(1,keepdims=True);lv.append((k@s2).reshape(h_,w_,3))
    atlas=np.zeros((256+64,512,3));atlas[:256]=lv[0];x=0
    for l in lv[1:]:atlas[256:256+l.shape[0],x:x+l.shape[1]]=l;x+=l.shape[1]+2
    G=np.stack(A,1).reshape(gx,gy,gz,6,3);parts=[];blob=b'';hf=lambda a:np.minimum(a,60000).astype('<f2').tobytes()
    lm=[]
    for p,e in zip(PL,E):
        a,f=quads(p);parts.append(dict(n=p[0],m='plane',v=len(a),i=int(f.size),o=p[1],ua=p[2],va=p[3],sz=[p[4],p[5]],nn=p[6],lm=[e.shape[1],e.shape[0]]));blob+=a.astype('<f4').tobytes()+np.tile(np.array(p[6]),(len(a),1)).astype('<f4').tobytes()+f[:,::-1].astype('<u4').tobytes();lm.append(hf(e))
    for k,t in T.items():parts.append(dict(n=k,m='trim',v=len(t['P']),i=int(t['F'].size)));blob+=t['P'].astype('<f4').tobytes()+t['N'].astype('<f4').tobytes()+t['F'][:,::-1].astype('<u4').tobytes()
    hdr=json.dumps(dict(parts=parts,size=[W,H,D],grid=[gx,gy,gz],atlas=[512,320],c0=C0.tolist(),sun=SUN.tolist(),sunc=SC.tolist(),u0=U0,win=[WB,WL])).encode();hdr+=b' '*(-len(hdr)%4)
    raw=struct.pack('<I',len(hdr))+hdr+blob+b''.join(lm)+hf(G.transpose(3,2,1,0,4))+hf(atlas);open('site/room.bin','wb').write(zlib.compress(raw,9));print(len(raw)>>10,'K; grid mean',G.mean().round(2))
    from PIL import Image
    t=lambda a:Image.fromarray((np.clip(a*.55/(1+a*.55*.6),0,1)**(1/2.2)*255).astype('u1'));t(atlas).resize((1024,640)).save('/tmp/claude-0/s/865137171667/scratchpad/pano.png')
