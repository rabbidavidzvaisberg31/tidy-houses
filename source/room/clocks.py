#!/usr/bin/env python3
# Clocks that go: takes the hands and pendulums out of the finished models and stores each as a part of its own,
# turned to twelve o'clock, with "h" = [kind, middle x, y, z, face (0 looks forward, 1 looks up), length].
# Kinds: 0 hour, 1 minute, 2 seconds, 3 pendulum, 4 sun (once a day), 5 moon, 6 digits, 7 the shaft of a windmill (turns with the sails). The engine turns them (main.gd, _clocks).
#   python3 clocks.py [ids]   (after zfix.py; a model that has been done is left alone)
import sys,json,zlib,struct,os,numpy as np
D='/home/user/realroom/site/items/'
# middle of the face; then, where it hangs one, the pendulum: point it hangs from, and the lowest a piece of it reaches
P0=dict(clock=(0,0),alarm=(0,.066),mantc=(0,.091),grcl=(0,1.733),telcl=(.005,.029),de_ran=(.27,1.02),mclok=(0,1.641),vcloc=(0,1.699),domec=(0,.212),dclok=(0,0),lf_clk=(0,0),lf_tim=(-.21,.075),bc_clk=(.003,-.107),bc_mcl=(-.004,.15),de_wck=(0,0),de_clk=(0,.135),gr_tcl=(0,1.63),gr_shc=(0,.5),gw_clk=(0,.159),pm_clk=(0,.101),no_clk=(0,.05),pr_clk=(0,.199),pr_man=(0,.132),ky_clk=(0,.119),vn_clk=(0,.319),vn_man=(0,.215),bs_clk=(0,.063),bs_clm=(0,.13),cg_clk=(0,0),sv_clk=(0,0),cs_clk=(0,-.051),ps_clk=(0,.235),lh_clk=(0,0),ch_clk=(-.001,.266),og_clo=(0,.139),cn_bnj=(-.001,.247),sc_clk=(0,.119),tu_clk=(0,1.67))
PEN=dict(sc_clk=[(1,0),(1,1)],pm_clk=[(0,'pm')],no_clk=[(2,0),(2,2)],pr_clk=[(1,1),(1,2)],ky_clk=[(2,0),(2,1)],vn_clk=[(2,2),(2,3)],bs_clk=[(1,8),(1,9)],cs_clk=[(2,6),(2,7)],og_clo=[(2,1),(4,0)],mclok=[(1,0),(1,1)],vcloc=[(1,1),(1,2)],gw_clk=[(3,0),(3,1)])
TOP=dict(no_clk=.05)   # hangs from higher up, behind the face
DIG=dict(dclock=(0,0,0,0,.105,None),whub=(.0745,.035,0,0,.0235,None),watch=(-.0006,.0,-.0181,1,.0043,[.40,.51,.155,.0162,.0053]))   # middle, face, height, plate: color, width, height
UP=('cl_wt1','cl_wtb','dr_isl')
def read(i):
    b=zlib.decompress(open(D+i+'.bin','rb').read());n=int.from_bytes(b[:4],'little');H=json.loads(b[4:4+n]);o=4+n;o+=(4-o%4)%4;L=[]
    for p in H['parts']:
        k=p['n'];V=np.frombuffer(b,np.uint8,k*18,o);o+=k*18;o+=(4-o%4)%4;I=np.frombuffer(b,np.uint32,p['i'],o);o+=p['i']*4;l=[]
        for e,c in p.get('l',[]):l.append((e,np.frombuffer(b,np.uint32,c,o)));o+=c*4
        L.append(dict(p=p,P=V[:k*6].view(np.uint16).reshape(-1,3).copy(),N=V[k*6:k*10].view(np.uint16).reshape(-1,2).copy(),U=V[k*10:k*14].view(np.uint16).reshape(-1,2).copy(),C=V[k*14:].reshape(-1,4).copy(),I=I.copy(),l=l))
    return H,L,b[o:]
def write(i,H,L,tail):
    out=b'';H['parts']=[]
    for q in L:
        p=dict(q['p'],n=len(q['P']),i=len(q['I']),l=[[e,len(x)] for e,x in q['l']]);H['parts'].append(p)
        out+=q['P'].tobytes()+q['N'].tobytes()+q['U'].tobytes()+q['C'].tobytes();out+=b'\0'*((4-len(out)%4)%4);out+=q['I'].astype(np.uint32).tobytes()+b''.join(x.astype(np.uint32).tobytes() for e,x in q['l'])
    h=json.dumps(H,separators=(',',':'),ensure_ascii=False).encode();z=struct.pack('<I',len(h))+h;z+=b'\0'*((4-len(z)%4)%4);open(D+i+'.bin','wb').write(zlib.compress(z+out+tail,9))
def comps(P,I):
    _,u=np.unique(np.round(P*20000).astype(np.int64),axis=0,return_inverse=True);u=u.ravel();up=list(range(u.max()+1))
    def f(a):
        while up[a]!=a:up[a]=up[up[a]];a=up[a]
        return a
    F=I.reshape(-1,3)
    for a,b,c in u[F]:
        x,y,z=f(a),f(b),f(c);up[y]=x;up[f(z)]=f(x)
    r=np.array([f(a) for a in u]);t=r[F[:,0]];return [np.nonzero(t==k)[0] for k in np.unique(t)]
def octd(N):
    x=N[:,0]/32767.5-1;z=N[:,1]/32767.5-1;y=1-abs(x)-abs(z);m=y<0;a=np.where(m,(1-abs(z))*np.where(x>=0,1,-1),x);c=np.where(m,(1-abs(x))*np.where(z>=0,1,-1),z);v=np.stack([a,y,c],1);return v/np.linalg.norm(v,axis=1,keepdims=True)
def octe(v):
    v=v/abs(v).sum(1,keepdims=True);x,y,z=v.T;m=y<0;a=np.where(m,(1-abs(z))*np.where(x>=0,1,-1),x);c=np.where(m,(1-abs(x))*np.where(z>=0,1,-1),z);return np.round((np.stack([a,c],1)+1)*32767.5).astype(np.uint16)
def do(i):
    H,L,tail=read(i);io=i;i=i.removesuffix('_o')
    if any('h' in q['p'] for q in L):print(i,'done before');return
    lo,sp=np.array(H['lo']),np.array(H['sp']);W=lambda q,v:lo+q['P'][v]/65535*sp;new=[];gone={}
    def take(j,tris,kind,mid,face,turn,lift=0.,ln=None):   # these triangles of part j become a part of their own, turned back by so many degrees
        q=L[j];T=q['I'].reshape(-1,3)[tris];v,inv=np.unique(T,return_inverse=True);p=W(q,v)-mid;n=octd(q['N'][v]);a=np.radians(turn);c,s=np.cos(a),np.sin(a)
        R=np.array([[c,-s,0],[s,c,0],[0,0,1]]) if face==0 else np.array([[c,0,s],[0,1,0],[-s,0,c]])   # anticlockwise as one looks at the face
        p=p@R.T+mid;n=n@R.T;p[:,2 if face==0 else 1]+=lift;r=np.linalg.norm((p-mid)[:,[0,1] if face==0 else [0,2]],axis=1).max()
        new.append(dict(p=dict({k:x for k,x in q['p'].items() if k not in('l','n','i')},h=[kind,*[round(float(x),5) for x in mid],face,round(float(ln or r),4)]),w=p,N=octe(n),U=q['U'][v],C=q['C'][v],I=inv.reshape(-1).astype(np.uint32),l=[]))
        gone.setdefault(j,[]).append(T)
    ang=lambda x,y:float(np.degrees(np.arctan2(x,y)))
    CO={j:comps(W(q,slice(None)),q['I']) for j,q in enumerate(L)}
    def V(j,k):return W(L[j],np.unique(L[j]['I'].reshape(-1,3)[CO[j][k]]))
    if i in P0:
        m=np.array(P0[i]);R=[]
        for j in CO:
            for k in range(len(CO[j])):
                v=V(j,k);d=v[:,:2]-m;r=np.linalg.norm(d,axis=1);mx=r.max()
                if np.ptp(v[:,2])>.006 or mx<.02 or r.min()>.04 or mx>.32:continue
                far=d[r>mx*.8].mean(0);e=far/max(np.linalg.norm(far),1e-9);w=np.ptp(d@np.array([e[1],-e[0]]));b=(d@e).min()
                if b>.004 or b<-mx*.45 or w>mx*.4:continue
                R.append((mx,j,k,ang(*far),v[:,2].min(),v[:,2].mean()))
        R.sort()
        if i=='alarm':R=[q for q in R if q[2]!=12]   # the thin red hand shows when it rings
        if i=='clock':sec=R.pop();take(sec[1],CO[sec[1]][sec[2]],2,np.array([*m,sec[5]]),0,sec[3])
        if i=='grcl':R=[q for q in R if q[0]>.05]
        assert len(R)==2,(i,[(round(q[0],3),q[1],q[2],round(q[3])) for q in R])
        for kd,q in enumerate(R):take(q[1],CO[q[1]][q[2]],kd,np.array([*m,q[5]]),0,q[3],.0012 if kd and R[1][4]-R[0][4]<.0008 else 0)
    if i in PEN:
        K=[]
        for j,k in PEN[i]:
            if k=='pm':K+=[(j,a) for a in range(len(CO[j])) if (lambda v:v[:,1].max()<-.07 and np.ptp(v[:,1])>.03)(V(j,a))]
            else:K.append((j,k))
        A=[V(j,k) for j,k in K];Y=max(v[:,1].max() for v in A);low=min(A,key=lambda v:v[:,1].min());rod=max(A,key=lambda v:v[:,1].max());y=TOP.get(i,Y);b=(low.min(0)+low.max(0))/2
        t=rod[rod[:,1]>Y-.004].mean(0);x=t[0] if abs(b[0])>.004 else 0.;mid=np.array([x,y,b[2]]);turn=ang(b[0]-x,y-b[1])   # hang straight down
        for j,k in K:take(j,CO[j][k],3,mid,0,-turn,ln=y-b[1])
        print('  pendulum',[c[:2] for c in K],'at',mid.round(3),'length',round(y-b[1],3),'was at',round(turn,1))
    if i in UP:
        C=[]
        for j in CO:
            if L[j]['p']['m']!='steel':continue
            for k in range(len(CO[j])):
                v=V(j,k);a,b=v.min(0),v.max(0)
                if b[1]-a[1]<.0009 and max(b-a)<.0125 and (b[0]-a[0])*(b[2]-a[2])>4e-5:C.append((j,k,a,b))
        for j,k,a,b in C:
            hr=b[0]-a[0]<.009;c=(np.array([a[0]+.0009,0,b[2]-.0009]) if hr else np.array([b[0]-.0011,0,a[2]+.001]));c[1]=(a[1]+b[1])/2
            v=V(j,k)-c;f=v[np.linalg.norm(v,axis=1)>.0065 if hr else np.linalg.norm(v,axis=1)>.009].mean(0);take(j,CO[j][k],0 if hr else 1,c,1,ang(f[0],-f[2]),0 if hr else .0003)
        print('  hands',len(C))
    if i=='wm_whl':   # the shaft and its great wheel turn with the sails; the timbers and straps that carry them stay
        B=[(j,k,V(j,k)) for j in CO for k in range(len(CO[j]))];ax=max((v for j,k,v in B if L[j]['p']['m']=='oak'),key=lambda v:np.ptp(v[:,2]));mid=np.array([0,(ax[:,1].min()+ax[:,1].max())/2,0]);G={}
        for j,k,v in B:
            z=(v[:,2].min()+v[:,2].max())/2
            if np.ptp(v[:,2])<.3 and min(abs(z+.84),abs(z-.78))<.10 and not(-.45<z<-.1):continue
            G.setdefault(j,[]).append(CO[j][k])
        for j,t in G.items():take(j,np.concatenate(t),7,mid,0,0)
        print('  shaft at',mid.round(3),'moving',{L[j]['p']['m']:len(t) for j,t in G.items()},'of',len(B))
    if i=='ck_clk':
        take(2,CO[2][23],4,np.array([0,0,.082]),0,ang(-.2873,.2076));t=ang(.2943,-.104)
        for k in range(len(CO[2])):
            v=V(2,k)
            if k!=23 and v[:,0].min()>-.25 and v[:,0].max()<-.19 and v[:,1].min()>.12 and v[:,1].max()<.19:take(2,CO[2][k],4,np.array([0,0,.082]),0,ang(-.2873,.2076))
        take(2,CO[2][128],5,np.array([0,0,.088]),0,ang(.2943,-.104));take(3,CO[3][0],5,np.array([0,0,.088]),0,ang(.2943,-.104))
    if i=='tw_sta':   # too small a pair to part: two new ones
        q=L[4];v=V(4,0);c=np.array([(-.0) ,0,0]);cc=None
        F=[V(1,k) for k in range(len(CO[1]))];z=v[:,2].mean();mid=np.array([-.144,.19,z]);take(4,CO[4][0],0,mid,0,0);new.pop()
        for kd,ln,w,dz in((0,.0062,.0018,0),(1,.0095,.0012,.0006)):
            p=np.array([[-w/2,-.001,0],[w/2,-.001,0],[w/2,ln,0],[-w/2,ln,0]])+mid+[0,0,.0008+dz]
            new.append(dict(p=dict(m='black',u=q['p']['u'],h=[kd,*map(float,mid.round(5)),0,ln]),w=p,N=octe(np.tile([0,1e-6,1.],(4,1))),U=q['U'][:4]*0,C=np.tile(np.array([26,26,28,255],np.uint8),(4,1)),I=np.array([0,2,1,0,3,2],np.uint32),l=[]))
    if i in DIG:   # numbers: the engine writes them; what was there goes, or is covered by a plate
        x,y,z,face,h,plate=DIG[i];
        if plate:v=W(L[0],slice(None));y=float(v[(abs(v[:,0]-x)<.009)&(abs(v[:,2]-z)<.006)][:,1].max())+.0001;print('  on top at',round(y,5))
        j=next((j for j,q in enumerate(L) if q['p']['m']=='led'),0);c=[13/255.,16/255.,8/255.]
        if not plate:
            K=[k for k in range(len(CO[j])) if (lambda v:abs((v[:,0].min()+v[:,0].max())/2-x)<h*1.75 and abs(v[:,1].mean()-y)<h*.56)(V(j,k))];T=[L[j]['I'].reshape(-1,3)[CO[j][k]] for k in K];gone[j]=T;c=(L[j]['C'][np.unique(np.concatenate(T))][:,:3].mean(0)/255).tolist();z=min(V(j,k)[:,2].max() for k in K);print('  number pieces',len(K))
        q=L[j];new.append(dict(p=dict(m='led' if not plate else 'plas',u=q['p']['u'],h=[6,x,y,round(float(z),5),face,h,*[round(v,3) for v in c],*(plate or [])]),w=W(q,np.arange(3)),N=q['N'][:3],U=q['U'][:3],C=q['C'][:3],I=np.array([0,1,2],np.uint32),l=[]))
    # what is left of the parts they came from
    for j,T in gone.items():
        q=L[j];bad=np.zeros(len(q['P']),bool)
        for t in T:bad[t]=True
        ok=lambda I:I.reshape(-1,3)[~bad[I.reshape(-1,3)].any(1)].ravel()
        q['I']=ok(q['I']);q['l']=[(e,ok(x)) for e,x in q['l']];q['l']=[(e,x) for e,x in q['l'] if len(x)];keep=np.unique(np.concatenate([q['I']]+[x for e,x in q['l']])).astype(np.int64);mp=np.zeros(len(bad),np.int64);mp[keep]=np.arange(len(keep))
        for a in 'PNUC':q[a]=q[a][keep]
        q['I']=mp[q['I']];q['l']=[(e,mp[x]) for e,x in q['l']]
    # hands turned round may reach past the box the numbers are written in
    L=[q for q in L if len(q['I'])];A=[W(q,np.arange(len(q['P']))) for q in L]+[q['w'] for q in new];l2=np.minimum(lo,min((a.min(0) for a in A),key=lambda x:0) if 0 else np.min([a.min(0) for a in A],0));h2=np.maximum(lo+sp,np.max([a.max(0) for a in A],0));s2=np.maximum(h2-l2,1e-6)
    if (abs(l2-lo)>1e-6).any() or (abs(s2-sp)>1e-6).any():
        for q,a in zip(L,A):q['P']=np.round((a-l2)/s2*65535).astype(np.uint16)
        print('  box grew',(l2-lo).round(4),(h2-lo-sp).round(4))
    for q in new:q['P']=np.round((q.pop('w')-l2)/s2*65535).astype(np.uint16)
    H['lo']=[round(float(x),6) for x in l2];H['sp']=[round(float(x),6) for x in s2];write(io,H,L+new,tail);print(i,[(q['p']['m'],q['p']['h'][0]) for q in new])
ALL=[*P0,*UP,'ck_clk','wm_whl','tw_sta',*DIG]
if __name__=='__main__':
    for i in [x for x in sys.argv[1:] if x.removesuffix('_o') in ALL] if len(sys.argv)>1 else ALL:do(i)
