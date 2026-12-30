"""Daylight for the town, and its file site/h_town.bin; run by street.py --town (copies() is used while the light is worked out)."""
AW=2048;gs=.55 if FAST else .4;GR=(G_.X0,G_.Z_0,G_.X1,G_.Z_1);gw,gh=round((GR[2]-GR[0])/gs),round((GR[3]-GR[1])/gs);gs=(GR[2]-GR[0])/gw;O=[];N=[];cnt=[]
for q in PLN:
    q['w']=max(3,q['w']);X,Y=np.meshgrid(np.linspace(0,1,q['w']),np.linspace(0,1,q['hh']));O.append(q['o']+q['u']*(np.clip(X.ravel(),.004,.996)*q['sw'])[:,None]+q['v']*(np.clip(Y.ravel(),.004,.996)*q['sh'])[:,None]);N.append(np.tile(q['n'],(len(O[-1]),1)));cnt.append(len(O[-1]))
X,Y=np.meshgrid(GR[0]+(np.arange(gw)+.5)*gs,GR[1]+(np.arange(gh)+.5)*(GR[3]-GR[1])/gh);
def gmesh():   # the land as it is really drawn
    t=[P[F] for (h,m),L in SOIL.items() if h[:1] in('t','m','s') or h[:3]=='lot' or h[:4]=='ring' or h[:2]=='bk' for P,N,F in L];sc=rs.EmbreeScene();TriangleMesh(sc,np.concatenate(t).astype('f4'));return sc
_gs=gmesh()
def down(X,Y):O_=np.c_[X.ravel(),np.full(X.size,90.),Y.ravel()].astype('f4');t=_gs.run(O_,np.tile([0,-1.,0],(X.size,1)).astype('f4'),query='DISTANCE').reshape(X.shape);return np.where(t<200,90.-t,Y_(X,Y))
h_=down(X,Y)
for r in FLR:   # on the bridges the light of the road, not of the river bed
    if len(r)>9 and r[9][0]=='m':continue
    c,s=cos(r[2]),sin(r[2]);dx,dz=X-r[0],Y-r[1];u,v=dx*c-dz*s,dx*s+dz*c;m=(u>r[3])&(u<r[4])&(v>r[5])&(v<r[6]);
    if r[7]>LEVEL+.5 or r[7]<LEVEL-.05:h_[m]=np.maximum(h_[m],(r[7]+(r[8]-r[7])*(v-r[5])/(r[6]-r[5]))[m]+.05)
gy_,gx_=np.gradient(h_,(GR[3]-GR[1])/gh,gs);GN=np.stack([-gx_,np.ones_like(h_),-gy_],-1).reshape(-1,3);GN/=np.linalg.norm(GN,axis=1,keepdims=True);GO=np.c_[X.ravel(),h_.ravel()+.14,Y.ravel()]
for k in VT:
    if not k[2].startswith('leaf') and k[2] not in('sign','shops','pane','clearp') and k[0][:2]!='p_':VT[k]=[split(*x,m=2.4 if k[2]=='river' else 1.6 if k[2] in('stoneb','stonec') else .8) for x in VT[k]]
keys=list(VT);VO=[p[0] if k[2].startswith('leaf') or k[2]=='granr' else pull(p[0],p[2],p[1]) for k in keys for p in VT[k]];VN=[p[1] for k in keys for p in VT[k]];print('patches',sum(cnt),'ground',gw,gh,'corners',sum(map(len,VO)),flush=True)
L=run(np.concatenate(O+[GO]+VO),np.concatenate(N+[GN]+VN));i=0
for q,n in zip(PLN,cnt):q['L']=cv2.GaussianBlur(np.pad(L[i:i+n].reshape(q['hh'],q['w'],3),((1,1),(1,1),(0,0)),'edge'),(3,3),.7);i+=n
GL_=cv2.GaussianBlur(L[i:i+gw*gh].reshape(gh,gw,3).astype('f4'),(3,3),.7);i+=gw*gh;PL={}
for k in keys:
    PL[k]=[]
    for p in VT[k]:PL[k].append(L[i:i+len(p[0])]);i+=len(p[0])
undark(keys,PL)
for k in keys:   # the water runs on a little under its banks: there it takes the light of the open water beside it
    if k[2]=='river':
        A=np.concatenate([p[0] for p in VT[k]]);B_=np.concatenate(PL[k]).copy();in_=shapely.contains_xy(RIV.buffer(-.25),A[:,0],A[:,2]);j_=G_.cKDTree(A[in_][:,[0,2]]).query(A[:,[0,2]])[1];B_=np.where(in_[:,None],B_,B_[in_][j_]);n_=np.cumsum([0]+[len(p[0]) for p in VT[k]]);PL[k]=[B_[a:b] for a,b in zip(n_[:-1],n_[1:])]
gm=np.full((gh,gw),255,'u1');px=lambda c:np.stack([(np.asarray(c)[:,0]-GR[0])/gs,(np.asarray(c)[:,1]-GR[1])/(GR[3]-GR[1])*gh],1).round().astype('i4')
for q in NOG.geoms if hasattr(NOG,'geoms') else [NOG]:
    if q.geom_type=='Polygon':
        t_=np.zeros_like(gm);cv2.fillPoly(t_,[px(q.exterior.coords)],1);[cv2.fillPoly(t_,[px(k.coords)],0) for k in q.interiors];gm[t_>0]=0
q8=lambda a:np.clip(np.sqrt(np.clip(a,0,1))*255+.5,0,255).astype('u1')
blob=[];off=0;r3=lambda a:[round(float(v),3) for v in a]
def put(a):
    global off;b=a.tobytes();b+=b'\0'*(-len(b)%4);blob.append(b);r=off;off+=len(b);return r
SOL+=FSOL
hs=H['show'];hd=dict(town=1,groups=[],houses=[dict(id='show',n=hs[3],x=hs[0],z=hs[1],a=pi,door=DOOR['show'],y=GY['show'],path=PATH['show'],back=[],doors=[],lab=LAB['show'],out=[],leaf=[])],sol=SOL,lamps=LAMPS,floor=FLR,ground=[*map(float,GR)],sun=SUN.tolist(),gs=gs,park=PARKED,models=MODELS,gate=GATES,pier=list(map(float,PIER)),berth=BERTH)
x=y=rh=0
for q in sorted(PLN,key=lambda q:-q['hh']):
    w,h=q['w']+2,q['hh']+2
    if x+w>AW:x=0;y+=rh;rh=0
    q['ax'],q['ay']=x+1,y+1;x+=w;rh=max(rh,h)
AH=y+rh;at_=np.zeros((max(AH,1),AW,3))
for q in PLN:at_[q['ay']-1:q['ay']+q['hh']+1,q['ax']-1:q['ax']+q['w']+1]=q['L']
hd['gmask']=[gw,gh,put(gm)];hd['atlas']=[AW,at_.shape[0],put(q8(at_))];hd['glight']=[gw,gh,put(q8(GL_))]
hm_=down(np.clip(G_.XX,GR[0]+.02,GR[2]-.02),np.clip(G_.ZZ,GR[1]+.02,GR[3]-.02));_d=np.abs(hm_-G_.H);print('drawn land against the plan, m:',np.percentile(_d,[50,90,99,100]).round(2));_dk=shapely.contains_xy(decks.buffer(.4),G_.PT[:,0],G_.PT[:,1]).reshape(G_.XX.shape);hm_=np.where(_dk,np.minimum(hm_,G_.H),hm_);hc=np.round(hm_*100).astype('<i2');_wz=unary_union(list(G_.WZONE.values()))
for k_,g_ in G_.WZONE.items():i_=shapely.contains_xy(g_.buffer(1.5).difference(_wz.difference(g_)),G_.PT[:,0],G_.PT[:,1]).reshape(G_.XX.shape);hc[i_]=round(LY_[k_]*100)
wet=(cv2.distanceTransform((~shapely.contains_xy(RIV,G_.PT[:,0],G_.PT[:,1]).reshape(G_.XX.shape)).astype('u1'),cv2.DIST_L2,5)<.6).astype('u1');wet[(G_.XX<-46)]=1
hd['wild']={}   # how much the land lies otherwise while a road with a bridge is not built
for k,(z,H0) in WILD.items():
    d_=np.round(np.where((np.abs(H0-G_.H)>.005)|(_dk&shapely.contains_xy(z,G_.PT[:,0],G_.PT[:,1]).reshape(G_.XX.shape)),H0-hm_,0)*100).astype(int);jj,ii=np.nonzero(d_);a,b,c,e=ii.min()-1,ii.max()+2,jj.min()-1,jj.max()+2;hd['wild'][k]=[float(G_.gx_[a]),float(G_.gz_[c]),int(b-a),int(e-c),d_[c:e,a:b].ravel().tolist()]
hd['bin']=dict(h=[hc.shape[1],hc.shape[0],put(hc),hc.nbytes],wet=[wet.shape[1],wet.shape[0],put(wet),wet.nbytes])
def group(h,key,mat,kind,P,N,F,X,C):
    P=np.asarray(P,float);F=np.asarray(F)[:,::-1];lo=P.min(0);sp=np.maximum(P.max(0)-lo,1e-4);e=dict(h=h,k=key,m=mat,t=kind,n=len(P),i=F.size,lo=lo.round(5).tolist(),sp=sp.round(5).tolist(),P=put(((P-lo)/sp*65535+.5).astype('<u2')),N=put(np.clip(np.asarray(N)*127,-127,127).round().astype('i1')),I=put(F.astype('<u4').ravel()))
    if X is not None:e['X']=put(X.astype('<f4'))
    if C is not None:e['C']=put(C)
    hd['groups'].append(e)
by={}
for q in PLN:by.setdefault((q['h'],q['key']),[]).append(q)
for (h,k),Q in by.items():
    P=[];N=[];F=[];X=[];b=0
    for q in Q:d=q['P']-q['o'];a,c=d@q['u'],d@q['v'];P.append(q['P']);N.append(np.tile(q['n'],(len(a),1)));F.append(q['F']+b);b+=len(a);X.append(np.c_[a,c,(q['ax']+.5+np.clip(a/q['sw'],0,1)*(q['w']-1))/AW,(q['ay']+.5+np.clip(c/q['sh'],0,1)*(q['hh']-1))/AH])
    group(h,k,'','plane',*map(np.concatenate,(P,N,F,X)),None)
# all the ground of one piece in one go; its corners say what it is, where across the road, and how far along (joints)
MID=dict(lawn=0,alpine=1,road=2,curb=3,walk=4,drive=5,gravel=6,sand=7,bed=8)
def onroad(L,P):   # signed distance from the middle of the road, and distance along it
    L=np.asarray(L,float);S=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];best=np.full(len(P),1e9);D_=np.zeros(len(P));A_=np.zeros(len(P))
    for i in range(len(L)-1):
        d=L[i+1]-L[i];l=np.hypot(*d);d=d/l;q=P-L[i];t=q@d;t_=np.clip(t,0,l);r=np.hypot(*(q-t_[:,None]*d).T);m=r<best-1e-9;best[m]=r[m];D_[m]=np.where(q@np.array([-d[1],d[0]])>=0,r,-r)[m];A_[m]=S[i]+t_[m]
    return D_,A_
SG={}
for (h,m),L_ in SOIL.items():SG.setdefault(h,[]).append((m,L_))
for h,G__ in SG.items():
    P_=[];N_=[];F_=[];C_=[];b=0
    for m,L_ in G__:
        for P,N,f in L_:
            C=np.zeros((len(P),4),'u1');C[:,0]=MID[m]*16
            u=UNITS.get(h[1:]) if h[:1]=='s' else None
            if u and u['k']!='node' and m in('road','walk'):
                d,s_=onroad(u['L'][0],P[:,[0,2]])
                if m=='road':C[:,1]=np.clip((.5+d/7.6)*255,0,255).round();C[:,2]=255
                else:v=np.clip(s_/100*65535,0,65535).round().astype(int);C[:,1]=v>>8;C[:,2]=255;C[:,3]=v&255
            elif h[:1]=='t' and m=='walk':v=np.clip((P[:,0]+50)/100*65535,0,65535).round().astype(int);C[:,1]=v>>8;C[:,2]=255;C[:,3]=v&255
            elif m=='road':C[:,1]=128
            P_.append(P);N_.append(N);F_.append(f+b);C_.append(C);b+=len(P)
    group(h,'','town','ground',np.concatenate(P_),np.concatenate(N_),np.concatenate(F_),None,np.concatenate(C_))
for k in keys:
    A=VT[k];P,N,t=(np.concatenate([p[j] for p in A]) for j in(0,1,3));l=np.concatenate(PL[k]);F=[];b=0;X=None
    for p in A:F.append(p[2]+b);b+=len(p[0])
    F=np.concatenate(F)
    if k[0][:2]=='p_':P=P-[PRO[k[0][2:]]['x'],0,PRO[k[0][2:]]['z']]
    if k[2].startswith('leaf'):X=np.tile(np.array([[0,0,0,0],[1,0,0,0],[1,1,0,0],[0,1,0,0]],float),(len(P)//4,1))
    if k[2]=='shops':X=np.concatenate(UVS)
    if k[2]=='sign':X=np.array([[0,1,0,0],[1,1,0,0],[1,0,0,0],[0,0,0,0]],float)
    C=np.c_[q8(l),(np.clip(t,0,1)*255).astype('u1')]
    if X is None:K_=np.c_[(P*2000).round(),(N*100).round(),C//6];_,ix,inv=np.unique(K_,axis=0,return_index=True,return_inverse=True);P,N,C=P[ix],N[ix],C[ix];F=inv.ravel()[F]
    group(*k,'leaf' if X is not None and k[2] not in('sign','shops') else 'corner',P,N,F,X,C)
# lighter leaves and needles for farther away: a third, and a ninth, of the cards, each larger
for e in list(hd['groups']):
    if e['t']=='leaf' and e['h'][:2]=='p_':
        raw=lambda o,c,ty:np.frombuffer(b''.join(blob),ty,c,o)
        P=raw(e['P'],e['n']*3,'<u2').reshape(-1,4,3)/65535*np.array(e['sp'])+e['lo'];N=raw(e['N'],e['n']*3,'i1').reshape(-1,3)/127;C=raw(e['C'],e['n']*4,'u1').reshape(-1,4);n=len(P);od=np.random.default_rng(3).permutation(n)
        for lv,(pt,gr_) in enumerate(((.34,1.62),(.10,2.75)),1):
            q=np.sort(od[:max(4,int(n*pt))]);p=P[q];p=p.mean(1,keepdims=True)+(p-p.mean(1,keepdims=True))*gr_;p[...,1]=np.maximum(p[...,1],.02);ix=(q[:,None]*4+np.arange(4)).ravel();i=np.arange(len(q))[:,None]*4;group(f"q{lv}_{e['h'][2:]}",'',e['m'],'leaf',p.reshape(-1,3),N[ix],np.r_[np.c_[i,i+1,i+2],np.c_[i,i+2,i+3]],np.tile(np.array([[0,0,0,0],[1,0,0,0],[1,1,0,0],[0,1,0,0]],float),(len(q),1)),C[ix])
dn_=lambda P,st=4:[[round(float(a),2) for a in p] for p in list(P[::st])+([P[-1]] if (len(P)-1)%st else [])]
yl=lambda P:np.array([next((float(np.interp(0,[0],[d['y'][int(np.argmin(np.hypot(*(d['P']-p).T)))]])) for d in DECKS if np.hypot(*(d['P']-p).T).min()<.3),yat(*p)) for p in P])
def fyl(k,P):   # how high the footpath lies: on the land as it is without the road, or on its bridge
    y=np.array(G_.terr(WILD[k][1])(P[:,0],P[:,1])) if k in WILD else np.array([yat(*p) for p in P])
    if 'fy' in UNITS[k]:
        s,b=UNITS[k]['fy'];f=LineString(P);t=np.array([f.project(Point(p)) for p in P]);y=np.where((t>=s[0])&(t<=s[-1]),np.interp(t,s,b),y)
    return y
hd['units']=[dict(id=k,k=u['k'],st=u['st'],L=[dn_(np.c_[L[:,0],yl(L),L[:,1]]) for L in u['L']]) for k,u in UNITS.items()];hd['foot']={k:[dn_(np.c_[f_[:,0],fyl(k,f_),f_[:,1]]) for f_ in u['F']] for k,u in UNITS.items() if u['F']};hd['edges']=[[a,b,round(float(p[0]),2),round(float(p[1]),2)] for a,b,p,_ in EDGES]
hd['lots']=[dict(id=l['id'],u=unitof(l),s=l['s'],t=l['t'],x=l['x'],y=l['y'],z=l['z'],a=l['a'],**({'w':1} if 'w' in l else {}),**({'dp':l['dp']} if 'dp' in l else {})) for l in lots];hd['trails']={k:dn_(np.c_[T[:,0],T[:,2],T[:,1]],3) for k,T in G_.TL.items()};hd['river']=[[round(float(v),2) for v in (*p,w)] for p,w in zip(G_.RL[::3],G_.RWD[::3])];hd['place']=PLACE;_wt=RIV.difference(box(64,-400,300,-60));_wt=max(_wt.geoms,key=lambda q:q.area) if hasattr(_wt,'geoms') else _wt;hd['sail']=dict(poly=[[round(a,2),round(b,2)] for a,b in _wt.simplify(.06).exterior.coords[:-1]],arch=[dict(id=d['id'],x=round(float(d['P'][len(d['P'])//2][0]),2),z=round(float(d['P'][len(d['P'])//2][1]),2),a=round(float(np.arctan2(*(d['P'][-1]-d['P'][0]))),4),l=round(float(np.hypot(*np.diff(d['P'],axis=0).T).sum()),2),c=round(float(d['y'].max())-.36,3),f=round(d['w']-1.,3)) for d in DECKS if d['w']<0]);hd['pro']={k:round(p['r'],2) for k,p in PRO.items()};hd['names']=G_.NAMES
fo=OUT+'h_town.bin';j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);z=zlib.compress(struct.pack('<I',len(j))+j+b''.join(blob),9);open(fo,'wb').write(z);print(fo,'groups',len(hd['groups']),'faces',sum(g['i'] for g in hd['groups'])//3,'header',len(j),'size',len(z));import far;far.run(fo)
json.dump(dict(units=[dict(id=u['id'],k=u['k'],st=u['st'],L=[[[p[0],p[2]] for p in L[::2]+[L[-1]]] for L in u['L']]) for u in hd['units']],edges=[e[:2] for e in hd['edges']],lots=hd['lots'],trails={k:[[p[0],p[2]] for p in T[::3]] for k,T in hd['trails'].items()},river=[[p[0],p[1],p[3]] for p in hd['river']],pool=[[round(a,1),round(b,1)] for a,b in RIV.simplify(.35).exterior.coords[:-1]],names=hd['names'],show=[hs[0],hs[1]],pier=hd['pier'],ground=hd['ground']),open('web/town.json' if OUT=='site/' else OUT+'town.json','w'),separators=(',',':'))
