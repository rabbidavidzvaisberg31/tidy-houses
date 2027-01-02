"""Rain gutters and downspouts for houses with sloping roofs: python3 gutters.py house ...   (after NOGUT=1 house.py <h> --geo)
Finds the low edges of the roof, feels where the fascia board and the wall stand, and writes gutters.json: {house: {m: material, g: [[x0,z0,x1,z1,y,nx,nz] ...], d: [[[x,y,z] ...] ...]}}, drawn by house.py."""
import sys,json,os,pickle,math,importlib,numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
S=os.environ.get('S','')+'/'
MAT=dict(levan='copper',queen='white',auck='white',cape='white',colon='copper',dacha='white',vic='white',craft='mgreen',prair='copper',farmh='white',neco='white',ranch='white',spanish='copper',villa='copper',finca='copper',shot='white',chalet='copper',bavar='copper',lodge='black',eigh='white',seven='black',palaf='white',tiny='black',greek='white',beach='alu')
def load(h):
    it=pickle.load(open(S+f'geo_{h}.pkl','rb'))['items'];P=[];F=[];R=[];n=0
    for q in it:
        p=np.asarray(q[2],float).reshape(-1,3);t=np.asarray(q[3]).reshape(-1,3)
        if not len(t):continue
        P.append(p);F.append(t+n);n+=len(p)
        if q[0]=='ext.2':R.append(p[t])
    s=rs.EmbreeScene();P=np.concatenate(P);F=np.concatenate(F);TriangleMesh(s,P[F].astype('f4'));return s,np.concatenate(R) if R else np.zeros((0,3,3))
def hit(s,o,d,far=99.):
    o=np.atleast_2d(np.asarray(o,float));d=np.broadcast_to(np.asarray(d,float),o.shape);q=s.run(o.astype('f4'),d.astype('f4'),query='DISTANCE');return np.minimum(np.where(np.isfinite(q),q,far),far)
def eaves(R):   # low, level edges with nothing of the roof beyond them
    N=np.cross(R[:,1]-R[:,0],R[:,2]-R[:,0]);l=np.linalg.norm(N,axis=1);ok=l>1e-6;R=R[ok];N=N[ok]/l[ok,None];N*=np.sign(N[:,1])[:,None];E={}
    for t,n in zip(R,N):
        if not .15<n[1]<.992:continue
        for i in range(3):
            a,b=t[i],t[(i+1)%3];c=t[(i+2)%3]
            if abs(a[1]-b[1])>.004 or np.hypot(*(a-b)[[0,2]])<.05 or c[1]<a[1]+.01:continue
            h=n[[0,2]]/np.hypot(n[0],n[2]);u=np.array((-h[1],h[0]));k=(round(a[1],2),round(math.atan2(h[0],h[1]),2),round(float(a[[0,2]]@h),2));E.setdefault(k,[]).append((h,u,*sorted((a[[0,2]]@u,b[[0,2]]@u)),a[1],a[[0,2]]@h))
    o=[]
    for L in E.values():
        L.sort(key=lambda v:v[2]);cur=list(L[0])
        for v in L[1:]:
            if v[2]<=cur[3]+.05:cur[3]=max(cur[3],v[3])
            else:o.append(cur);cur=list(v)
        o.append(cur)
    return [v for v in o if v[3]-v[2]>.9]
def run(h):
    s,R=load(h);P=importlib.import_module(h).PLAN;gy=P.get('gy',0);G=[];D=[]
    for hh,u,a,b,y,off in sorted(eaves(R),key=lambda v:-v[4]):
        n=np.array((hh[0],0,hh[1]));at=lambda t,o,yy:np.array((u[0]*t+hh[0]*(off+o),yy,u[1]*t+hh[1]*(off+o)))
        T=np.arange(a+.03,b,.06);o=np.array([at(t,.9,y-.035) for t in T]);d=hit(s,o,-n,9);ob=np.array([at(t,.03,y+.12) for t in T]);up=hit(s,ob,(0,1,0),9);fr=hit(s,ob,n,9);un=hit(s,[at(t,.16,y+.10) for t in T],(0,-1,0),9)
        good=(d>.55)&(d<1.35)&(fr>.35)&(un>1.3)   # open in front, the fascia close behind
        i=0
        while i<len(T):
            if not good[i]:i+=1;continue
            j=i
            while j+1<len(T) and good[j+1] and abs(d[j+1]-d[i])<.05:j+=1
            if T[j]-T[i]>.8:
                f=.9-float(np.median(d[i:j+1]));e0,e1=max(a,T[i]-.03),min(b,T[j]+.03);p,q=at(e0,f,y-.02),at(e1,f,y-.02);G.append([round(float(v),3) for v in (p[0],p[2],q[0],q[2],y-.02,n[0],n[2])]);L=e1-e0
                # downspouts: near the ends, one for a short run, two for a long one
                got=[]
                for side in((0,1) if L>7.5 else (0,)):
                    c=[]
                    for k in np.arange(.10,min(L*.5,3.2),.08):
                        for t in((e0+k,) if side==0 and L>7.5 else (e1-k,) if side==1 else (e0+k,e1-k)):c.append((k,t))
                    for k,t in sorted(c):
                        w=hit(s,[at(t,f+.06,y-.42)],-n,3.5)[0]   # the wall behind the eave
                        if w>(1.8 if h=='ranch' else 1.25):continue   # across a porch no pipe is led
                        ys=np.arange(y-.42,gy+.12,-.12);wm=hit(s,[at(t,f+.06,yy) for yy in ys],-n,3.5);low_=wm[(wm>w-.24)&(wm<w)];wo=f+.06-(low_.min() if len(low_) else w)+.055;z=[at(t+q,wo+.02,yy) for yy in ys for q in(-.07,0,.07)];wd=hit(s,z,-n,3)
                        dn=y-.42-hit(s,[at(t+q,wo,y-.42) for q in(-.05,.05)],(0,-1,0),60).min()
                        if len(ys)<4:continue
                        m=wd.reshape(-1,3);bad=np.where((m.max(1)>.34)|(m.min(1)<.03))[0];low=ys[bad[0]] if len(bad) else gy;low=gy if low<gy+1.1 else low;end=max(dn,low)
                        if end>gy+.45 and not(dn>gy+2.2 and low<=dn+.15 and y-.42-dn>.7):continue   # must reach the ground, or a lower roof
                        side_=hit(s,[at(t,wo,yy) for yy in ys if yy>end+.05],(u[0],0,u[1]),1),hit(s,[at(t,wo,yy) for yy in ys if yy>end+.05],(-u[0],0,-u[1]),1)
                        if min(v.min() for v in side_)<.05:continue
                        e=end+.10;got.append([at(t,f+.06,y-.09),at(t,f+.06,y-.17),at(t,wo,y-.17-max(.12,abs(f+.06-wo)*.75)),at(t,wo,e),at(t,wo+.13,e-.06)]);break
                D+=[[[round(float(c),3) for c in q] for q in g] for g in got]
            i=j+1
    if h=='ranch':   # not across the front door: down the post of the carport instead
        D=[d for d in D if not(d[0][2]>0 and -1<d[0][0]<6)];D.append([[10.9,2.45,5.05],[10.9,2.37,5.05],[10.9,1.87,4.31],[10.9,-.20,4.31],[10.9,-.26,4.44]])
    if h=='lagos':D=[d for d in D if not(d[0][2]>6 and abs(d[0][0])<5.3)]   # the two at the corners are enough, none before the windows
    return dict(m=MAT.get(h,'white'),g=G,d=D)
PRO=[(0,0),(0,-.105),(.075,-.105),(.110,-.055),(.115,0),(.098,0),(.094,-.045),(.012,-.045),(.012,0)]
def draw(m,q):   # m: the mesh of the house's outside
    mt=q['m']
    for x0,z0,x1,z1,y,nx,nz in q['g']:
        n=np.array((nx,0,nz));A=np.array((x0,y,z0));B=np.array((x1,y,z1));t=(B-A)/np.linalg.norm(B-A);V=[];F=[];N=[]
        for i,(a,b) in enumerate(zip(PRO,PRO[1:]+PRO[:1])):
            k=len(V);V+=[A+n*a[0]+(0,a[1],0),B+n*a[0]+(0,a[1],0),B+n*b[0]+(0,b[1],0),A+n*b[0]+(0,b[1],0)];e=np.cross(V[k+1]-V[k],V[k+2]-V[k]);e/=np.linalg.norm(e);o=n*(b[1]-a[1])-np.array((0,b[0]-a[0],0));w=1 if e@o>0 else -1
            F+=[[k,k+1,k+2],[k,k+2,k+3]] if w>0 else [[k,k+2,k+1],[k,k+3,k+2]];N+=[e*w]*4
        for P_,s_ in((A,-1),(B,1)):   # the ends
            k=len(V);I=(0,1,2,3,4,5,6,7,8);V+=[P_+n*PRO[i][0]+(0,PRO[i][1],0) for i in I];N+=[t*s_]*9;c=np.cross(V[k+1]-V[k],V[k+2]-V[k])@(t*s_)>0
            for a in((0,1,8),(8,1,7),(7,1,2),(7,2,6),(6,2,3),(6,3,4),(6,4,5)):F.append([k+a[0],k+a[1],k+a[2]] if c else [k+a[0],k+a[2],k+a[1]])
        m.add(mt,np.array(V),np.array(F),np.zeros((len(V),2)),N=np.array(N))
    import spiral
    for d in q['d']:spiral.tube(m,mt,[np.array(p,float) for p in d],.036,8)
def of(h):
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'gutters.json');return json.load(open(p)).get(h) if os.path.exists(p) else None
if __name__=='__main__':
    J=json.load(open('gutters.json')) if os.path.exists('gutters.json') else {}
    for h in sys.argv[1:]:
        J[h]=run(h)
        if h=='colon':J[h]['g']=[]   # its gutters lie inside the white cornice; only the pipes show
        print(h,len(J[h]['g']),'gutters',round(sum(math.hypot(g[2]-g[0],g[3]-g[1]) for g in J[h]['g']),1),'m',len(J[h]['d']),'downspouts',[round(d[3][1],1) for d in J[h]['d']])
    json.dump(J,open('gutters.json','w'),separators=(',',':'))
