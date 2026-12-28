"""Lighter versions of the houses on the street: python3 far.py site/h_street.bin ...  Flat parts lose corners nobody can see, and each big piece gets versions for when it is far away."""
import sys,json,zlib,struct,numpy as np,meshoptimizer as mo,lightsm
import ctypes;from meshoptimizer import simplifier as _s;_f=_s.lib.meshopt_simplifyWithAttributes;_p=ctypes.c_void_p;_z=ctypes.c_size_t;_f.argtypes=[_p,_p,_z,_p,_z,_z,_p,_z,_p,_z,_p,_z,ctypes.c_float,ctypes.c_uint,_p];_f.restype=_z
def go(I,P,A,err,wn,wc):
    d=np.zeros_like(I);w=np.array([err/wn]*3+[err/wc]*A[:,3:].shape[1],'f4');sc=float(mo.simplify_scale(P));n=mo.simplify_with_attributes(d,I,P,A,w/sc,target_index_count=0,target_error=float(err/sc));return d[:n].copy()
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
    for g in h['groups']:
        k=g['n'];I=raw(g['I'],g['i'],'<u4')
        if 'l' in g:I=raw(g['l'][-1][1],g['l'][-1][2],'<u4')
        elif g['t']=='corner' and g['i']<3000 and max(g['sp'])<.5:continue   # door knobs and the like
        P_=raw(g['P'],k*3,'<u2').reshape(-1,3)
        if g['t']=='leaf' and k>400:   # every third leaf, larger
            q=np.arange(k//4)[np.random.default_rng(2).permutation(k//4)<k//12];ix=(q[:,None]*4+np.arange(4)).ravel();F=I.reshape(-1,3);on=np.isin(F[:,0]//4,q);I=F[on].ravel();sp=np.array(g['sp']);W=P_*(sp/65535);Q=W[ix].reshape(-1,4,3);Q=Q.mean(1,keepdims=True)+(Q-Q.mean(1,keepdims=True))*1.7;P_=P_.copy();P_[ix]=np.clip(np.round(Q.reshape(-1,3)/sp*65535),0,65535)
        elif g['t']=='corner' and len(I)>1500 and g['m'] not in THIN and 'C' in g:
            for er,wn,wc in((.10,.9,.12),(.18,1.4,.2)):
                J=go(np.ascontiguousarray(I),np.ascontiguousarray((P_/65535*np.array(g['sp'])).astype('f4')),np.ascontiguousarray(np.c_[raw(g['N'],k*3,'i1').reshape(-1,3)/127,raw(g['C'],k*4,'u1').reshape(-1,4)/255].astype('f4')),er,wn,wc)
                if len(J)>60:I=J
        elif g['m'] in THIN and len(I)>2400:I=I.reshape(-1,3)[:len(I)//3//2].ravel()
        use,inv=np.unique(I,return_inverse=True);t+=len(I)//3;e={k_:v for k_,v in g.items() if k_ not in('l','lf')};e.update(n=len(use),i=len(I),P=put(P_[use]),N=put(raw(g['N'],k*3,'i1').reshape(-1,3)[use]),I=put(inv.ravel().astype('<u4')))
        if 'X' in g:e['X']=put((NX[g['X']] if g['t']=='plane' else raw(g['X'],k*4,'<f4').reshape(-1,4))[use])
        if 'C' in g:e['C']=put(raw(g['C'],k*4,'u1').reshape(-1,4)[use])
        hd['groups'].append(e)
    j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(out),9);g=f.replace('h_lot_','h_far_');open(g,'wb').write(z);print(g.split('/')[-1],'ktris',round(t/1e3),'groups',len(hd['groups']),'KB',len(z)//1000)
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f=='--lo':continue
        (lo if '--lo' in sys.argv else run)(f)
