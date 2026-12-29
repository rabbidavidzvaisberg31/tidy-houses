"""Lighter versions of the houses on the street: python3 far.py site/h_street.bin ...  Flat parts lose corners nobody can see, and each big piece gets versions for when it is far away."""
import sys,json,zlib,struct,numpy as np,meshoptimizer as mo,lightsm
import ctypes;from meshoptimizer import simplifier as _s;_f=_s.lib.meshopt_simplifyWithAttributes;_p=ctypes.c_void_p;_z=ctypes.c_size_t;_f.argtypes=[_p,_p,_z,_p,_z,_z,_p,_z,_p,_z,_p,_z,ctypes.c_float,ctypes.c_uint,_p];_f.restype=_z
def go(I,P,A,err,wn,wc,op=0):
    d=np.zeros_like(I);w=np.array([err/wn]*3+[err/wc]*A[:,3:].shape[1],'f4');sc=float(mo.simplify_scale(P));n=mo.simplify_with_attributes(d,I,P,A,w/sc,target_index_count=0,target_error=float(err/sc),options=op);return d[:n].copy()
THIN={'palmf','mgrass','duneg','flowY','flowW','flowR','flowB','flowP','flowL','agave','ocot','leafm','petal','pearc'}   # blades, petals and fronds: far away, fewer and larger ones
def thinner(I,P):   # -> [(how far, triangles)], [(corner copied, where it stands)]
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    F=I.reshape(-1,3);_,w=np.unique(np.round(P*2000).astype(int),axis=0,return_inverse=True);w=w.ravel();J=w[F];m=w.max()+1;k,c=cc(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(m,m)),False);cv=c[w];cf=cv[F[:,0]]
    if k<150:return [],[],[]
    lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,cv,P);np.maximum.at(hi,cv,P);md=float(np.median(np.linalg.norm(hi-lo,axis=1)));od=np.random.default_rng(1).permutation(k);rk=np.empty(k,int);rk[od]=np.arange(k);mid=(lo+hi)/2;mid[:,1]=lo[:,1];L=[];src=[];at=[];b=len(P)
    for part,grow,key in((.36,1.6,.07),(.13,2.6,.18)):
        f=F[rk[cf]<k*part];u,inv=np.unique(f,return_inverse=True);src.append(u);at.append(mid[cv[u]]+(P[u]-mid[cv[u]])*grow);L.append((max(.006,md*key)/.55,(inv.ravel()+b).astype('u4')));b+=len(u)
    return L,np.concatenate(src),np.concatenate(at)
def run(f):
    b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);o0=4+n;out=[];pos=0;t=[0,0,0]
    if h.get('far'):print(f,'already light');return
    def put(x):
        nonlocal pos
        x=x if isinstance(x,bytes) else np.ascontiguousarray(x).tobytes();x+=b'\0'*(-len(x)%4);p=pos;out.append(x);pos+=len(x);return p
    raw=lambda o,c,ty:np.frombuffer(b,ty,c,o0+o)
    hd={k:v for k,v in h.items() if k!='groups'};aw,ah,o=h['atlas'];hd['atlas']=[aw,ah,put(b[o0+o:o0+o+aw*ah*3])];gw,gh,o=h['glight'];hd['glight']=[gw,gh,put(b[o0+o:o0+o+gw*gh*3])];gw,gh,o=h['gmask'];hd['gmask']=[gw,gh,put(b[o0+o:o0+o+gw*gh])];hd['groups']=[];hd['far']=1
    if 'bin' in h:hd['bin']={k:[w,q,put(b[o0+o:o0+o+l]),l] for k,(w,q,o,l) in h['bin'].items()}
    for g in h['groups']:
        k=g['n'];Q=raw(g['P'],k*3,'<u2').reshape(-1,3);N=raw(g['N'],k*3,'i1').reshape(-1,3);I=raw(g['I'],g['i'],'<u4').copy();X=raw(g['X'],k*4,'<f4').reshape(-1,4) if 'X' in g else None;C=raw(g['C'],k*4,'u1').reshape(-1,4) if 'C' in g else None;L=[];t[0]+=len(I)//3
        if g['t']=='corner' and g['m'] in THIN:
            if len(I)>6000 and g['m']!='palmf':
                L,src,at=thinner(I,Q/65535*np.array(g['sp']))
                if L:Q=np.r_[Q,np.clip(np.round(at/np.array(g['sp'])*65535),0,65535).astype('<u2')];N=np.r_[N,N[src]];C=np.r_[C,C[src]];k=len(Q)
        elif g['t']=='corner' and len(I)>3000 and C is not None:
            P=np.ascontiguousarray((Q/65535*np.array(g['sp'])).astype('f4'));A=np.ascontiguousarray(np.c_[N/127,C/255].astype('f4'));I0=go(I,P,A,.0012,.06,.018)
            if len(I0)>300:
                last=I=I0
                for e,wn,wc in(((.006,.12,.03),(.016,.25,.05)) if g['m']=='skin' else ((.012,.2,.03),(.035,.35,.05),(.09,.6,.08))):
                    J=go(I,P,A,e,wn,wc)
                    if len(J)>60 and len(J)<len(last)*.72:L.append((e,J));last=J
        t[1]+=len(I)//3;t[2]+=len(L[-1][1] if L else I)//3
        use,inv=np.unique(I,return_inverse=True);m=np.full(k,-1);m[use]=np.arange(len(use));ex=np.setdiff1d(np.unique(np.concatenate([j for _,j in L])) if L else [],use).astype(int);m[ex]=len(use)+np.arange(len(ex));keep=np.concatenate([use,ex]).astype(int)
        e=dict(g,n=len(keep),i=len(I),P=put(Q[keep]),N=put(N[keep]),I=put(m[I].astype('<u4')))
        if g.get('lf'):e['lf']=[[j,int(np.searchsorted(use,p)),int(np.searchsorted(use,q))] for j,p,q in g['lf']]
        if L:e['l']=[[round(q*.55,4),put(m[j].astype('<u4')),len(j)] for q,j in L]
        if X is not None:e['X']=put(X[keep])
        if C is not None:e['C']=put(C[keep])
        hd['groups'].append(e)
    j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(out),9);open(f,'wb').write(z);print(f.split('/')[-1],'ktris',[round(x/1e3) for x in t],'MB',round(len(z)/1e6,2))
def parts(I,P,area,big,mid):   # leaves out faces nobody sees from far away: undersides, slivers, and pieces that are too small or too thin
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    F=I.reshape(-1,3);_,w=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);w=w.ravel();J=w[F];m=w.max()+1;k,c=cc(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(m,m)),False);cv=c[w];cf=cv[F[:,0]]
    a=P[F[:,1]]-P[F[:,0]];b=P[F[:,2]]-P[F[:,0]];n=np.cross(a,b);l=np.linalg.norm(n,axis=1);ar=l/2;ny=np.abs(n[:,1])/np.maximum(l,1e-12);u=np.unique(F);cu=cv[u];q=P[u].astype(float)
    cnt=np.bincount(cu,minlength=k).clip(1);me=np.stack([np.bincount(cu,q[:,i],k) for i in range(3)],1)/cnt[:,None];d=q-me[cu];M=np.zeros((k,3,3))
    for i in range(3):
        for j in range(3):M[:,i,j]=np.bincount(cu,d[:,i]*d[:,j],k)/cnt
    _,V=np.linalg.eigh(M);r=np.einsum('ni,nij->nj',d,V[cu]);lo_=np.full((k,3),9e9);hi_=-lo_;np.minimum.at(lo_,cu,r);np.maximum.at(hi_,cu,r);e=np.sort(np.maximum(hi_-lo_,0),1)
    ok=(e[:,2]>big)&(e[:,1]>mid);low=(ny>.8)&(P[F].mean(1)[:,1]<me[cf,1]-1e-3)&(e[cf,0]>.01)&(e[cf,1]<.6)&(np.bincount(cf,minlength=k)[cf]<60);return F[ok[cf]&(ar>area)&~low].ravel()
def comps(I,P):   # which piece every triangle belongs to
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    F=I.reshape(-1,3);_,w=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);w=w.ravel();J=w[F];m=w.max()+1;_,c=cc(coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),(m,m)),False);u,q=np.unique(c[J[:,0]],return_inverse=True);return q.ravel(),len(u)
def blades(I,P):
    u,c=comps(I,P)
    if c<40:n=len(I)//3;return np.arange(n)//2,n//2+1   # one connected piece: by pairs of triangles
    return u,c
def poles(I,P):   # triangles of pieces that are tall and thin
    u,c=comps(I,P);F=I.reshape(-1,3);lo_=np.full((c,3),9e9);hi_=-lo_
    for i in range(3):np.minimum.at(lo_,u,P[F[:,i]]);np.maximum.at(hi_,u,P[F[:,i]])
    e=hi_-lo_;y=e[:,1];w=np.maximum(e[:,0],e[:,2]);return((y>2.2)&(w<np.maximum(.5,y*.30))&(w<2.2)&(np.minimum(e[:,0],e[:,2])>.03))[u]
def lo(f):   # h_lot_x_L.bin -> h_far_x_L.bin: the same house as seen from down the street, with few triangles and small light pictures
    import cv2
    b=zlib.decompress(open(f,'rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);o0=4+n;out=[];pos=0;t=0
    def put(x):
        nonlocal pos
        x=x if isinstance(x,bytes) else np.ascontiguousarray(x).tobytes();x+=b'\0'*(-len(x)%4);p=pos;out.append(x);pos+=len(x);return p
    raw=lambda o,c,ty:np.frombuffer(b,ty,c,o0+o);hd={k:v for k,v in h.items() if k!='groups'};hd['groups']=[]
    pg=[i for i,g in enumerate(h['groups']) if g['t']=='plane' and 'X' in g];NX={}
    if pg:w,H,o=h['atlas'];im,Y_=lightsm.coarse(raw(o,w*H*3,'u1').reshape(H,w,3),[(raw(h['groups'][i]['X'],h['groups'][i]['n']*4,'<f4').reshape(-1,4),raw(h['groups'][i]['I'],h['groups'][i]['i'],'<u4')) for i in pg]);hd['atlas']=[im.shape[1],im.shape[0],put(im)];NX={h['groups'][i]['X']:y for i,y in zip(pg,Y_)}
    for k,d in(('glight',3),) if pg else(('atlas',4),('glight',3)):
        w,H,o=h[k];im=raw(o,w*H*3,'u1').reshape(H,w,3);W,G=max(1,w//d),max(1,H//d);hd[k]=[W,G,put(cv2.resize(im,(W,G),interpolation=cv2.INTER_AREA) if min(w,H)>=d else im[:G,:W])]
    w,H,o=h['gmask'];hd['gmask']=[w,H,put(raw(o,w*H,'u1'))]
    GND=dict(lawn=0,meadow=1,road=2,curb=3,walk=4,drive=5,gravel=6,sand=7,bed=8,courtb=9,courtg=10,courtw=11);sets={};t2=0
    for g in h['groups']:
        k=g['n'];I=raw(g['I'],g['i'],'<u4')
        if 'l' in g:I=raw(g['l'][-1][1],g['l'][-1][2],'<u4')
        elif g['t']=='corner' and g['i']<3000 and max(g['sp'])<.5:continue   # door knobs and the like
        P_=raw(g['P'],k*3,'<u2').reshape(-1,3);sp=np.array(g['sp']);N_=raw(g['N'],k*3,'i1').reshape(-1,3);C_=raw(g['C'],k*4,'u1').reshape(-1,4) if 'C' in g else None;I2=None
        if g['t']=='leaf' and k>400 and g['i']*4==k*6:   # every third leaf, larger
            W=P_*(sp/65535);R_=np.random.default_rng(2).permutation(k//4);F=I.reshape(-1,3);S_=[]
            for part,grow in((3,1.7),(12,3.1)):q=np.flatnonzero(R_<k//(4*part));q=np.intersect1d(q,np.unique(F[:,0]//4));Q=W.reshape(-1,4,3)[q];Q=Q.mean(1,keepdims=True)+(Q-Q.mean(1,keepdims=True))*grow;S_.append((q,Q))
            n0=len(S_[0][0])*4;ix=np.concatenate([(q[:,None]*4+np.arange(4)).ravel() for q,_ in S_]);Q=np.concatenate([Q for _,Q in S_]).reshape(-1,3);P_=np.clip(np.round(Q/sp*65535),0,65535).astype('<u2');N_=N_[ix];C_=C_[ix];f6=lambda a,n:(a+np.arange(n)[:,None]*4+np.array([[0,1,2,0,2,3]])).ravel().astype('<u4')
            f0=F[F[:,0]//4==S_[0][0][0]] if n0 else F;pat=(f0-S_[0][0][0]*4).ravel();fx=lambda a,n:(a+np.arange(n)[:,None]*4+pat[None]).ravel().astype('<u4');I=fx(0,len(S_[0][0]));I2=fx(n0,len(S_[1][0]));k=len(P_);X_=np.tile(raw(g['X'],16,'<f4').reshape(4,4),(k//4,1))
        else:
            X_=(NX[g['X']] if g['t']=='plane' else raw(g['X'],k*4,'<f4').reshape(-1,4)) if 'X' in g else None
            if g['t']=='corner' and len(I)>300 and g['m'] not in THIN and C_ is not None:
                PP=np.ascontiguousarray((P_/65535*sp).astype('f4'));AA=np.ascontiguousarray(np.c_[N_/127,C_/255].astype('f4'));pr=8 if g['m'] not in('skin',) else 0
                po=poles(I,PP) if g['m'] not in('skin','ext') else None;keep=None   # trunks, masts and posts: they carry something, so they stay whole
                if po is not None and po.any():T_=I.reshape(-1,3);keep=T_[po].ravel();I=T_[~po].ravel()
                if g['m'] not in('skin','ext'):I=parts(I,PP,.0025,.16,.012)
                elif g['m']=='ext':I=parts(I,PP,.004,.2,.02)
                for er,wn,wc in((.10,.9,.12),(.18,1.4,.2)):
                    J=go(np.ascontiguousarray(I),PP,AA,er,wn,wc,pr)
                    if len(J)>30:I=J
                J=parts(I,PP,.02,.5,.09);J=go(np.ascontiguousarray(J),PP,AA,.45,3.,.5,8) if len(J) else J;I2=J if len(J)<len(I)*.8 else None
                if keep is not None:
                    K1=go(np.ascontiguousarray(keep),PP,AA,.03,1.2,.3);K2=go(np.ascontiguousarray(K1),PP,AA,.06,3.,.6);K2=K2 if len(K2) else K1;I2=np.r_[I if I2 is None else I2,K2];I=np.r_[I,K1]
            elif g['m'] in THIN and len(I)>2400:
                if g['m']=='palmf':u,c=blades(I,P_/65535*sp);I2=I.reshape(-1,3)[u%4==0].ravel();I=I.reshape(-1,3)[u%2==0].ravel()   # every other leaflet, all round every crown
                else:u,c=blades(I,P_/65535*sp);rk=np.random.default_rng(3).permutation(c)[u];I2=I.reshape(-1,3)[rk<c/6].ravel();I=I.reshape(-1,3)[rk<c/2].ravel()
                if not len(I2):I2=I
        kind='leaf' if g['t']=='leaf' and g['m']!='leafN' else 'gnd' if g['t']=='ground' and g['m'] in GND and 'gr2' not in g else 'many' if g['t']=='corner' and g['m'] not in('sailw','saild','sailr','skin','trenc','brickt','granr','pane','clearp','pool','tide','sign','shops','river') else g['m']+'|'+g['k']+'|'+g['t']+'|'+str(len(sets))
        PW=P_/65535*sp+np.array(g['lo']);q=sets.setdefault((g['h'],kind),dict(g=g,P=[],N=[],C=[],X=[],I=[],J=[],n=0,pal=[]))
        C2=None if C_ is None else C_.copy()
        if kind in('many','leaf'):
            id_=(g['m'],g['k'])
            if id_ not in q['pal']:q['pal'].append(id_)
            ix=q['pal'].index(id_)
            if kind=='many':C2[:,3]=ix
            else:X_=X_.copy();X_[:,2]=ix
        elif kind=='gnd':C2=np.zeros((k,4),'u1');C2[:,0]=GND[g['m']]*16;C2[:,1]=128 if g['m']=='road' else 0;X_=None
        q['P'].append(PW);q['N'].append(N_);q['C'].append(C2);q['X'].append(X_);q['I'].append(I+q['n']);q['J'].append((I if I2 is None else I2)+q['n']);q['n']+=k
    for (hh,kind),q in sets.items():
        g=q['g'];P=np.concatenate(q['P']);N=np.concatenate(q['N']);C=None if q['C'][0] is None else np.concatenate(q['C']);X=None if q['X'][0] is None else np.concatenate(q['X']);I=np.concatenate(q['I']);J=np.concatenate(q['J']);use,inv=np.unique(np.r_[I,J],return_inverse=True);inv=inv.ravel().astype('<u4');P=P[use];J=J if len(J) else I[:3];inv=inv if len(inv)>len(I) else np.r_[inv,inv[:3]];t+=len(I)//3;t2+=len(J)//3
        lo_=P.min(0);sp=np.maximum(P.max(0)-lo_,1e-4);e={k_:v for k_,v in g.items() if k_ not in('l','lf','X','Y','C')};e.update(n=len(use),i=len(I),lo=lo_.round(5).tolist(),sp=sp.round(5).tolist(),P=put(np.clip(np.round((P-lo_)/sp*65535),0,65535).astype('<u2')),N=put(N[use]),I=put(inv[:len(I)]))
        if len(J)<len(I)*.85:e['l']=[[.09,put(inv[len(I):]),len(J)]]
        if X is not None:e['X']=put(X[use].astype('<f4'))
        if C is not None:e['C']=put(C[use])
        if kind in('many','leaf'):e.update(k='',m=kind,pal=[list(a) for a in q['pal']]);assert len(q['pal'])<=(32 if kind=='many' else 16),q['pal']
        if kind=='gnd':e.update(k='',m='town')
        hd['groups'].append(e)
    j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(out),9);g=f.replace('h_lot_','h_far_');open(g,'wb').write(z);print(g.split('/')[-1],'ktris',round(t/1e3,1),round(t2/1e3,1),'groups',len(hd['groups']),'KB',len(z)//1000)
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f=='--lo':continue
        (lo if '--lo' in sys.argv else run)(f)
