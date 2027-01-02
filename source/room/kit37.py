"""Scale models of the houses themselves (runs in kit2's namespace, after kit36): cut down from each house's own outside, in plain painted colors like an architect's model, on a wooden base with a lawn. The big ones stand in the showroom."""
import pickle,json as _j,os,cv2
from meshoptimizer import simplify as _sm,SIMPLIFY_ERROR_ABSOLUTE as _ABS
_S='/tmp/claude-0/s/865137171667/scratchpad/';_R=os.path.dirname(os.path.abspath(__file__))+'/site/'
TC7=dict(sailw=(.80,.78,.72),saild=(.26,.34,.28),sailr=(.62,.22,.16),turf=(.24,.33,.12),pcop=(.36,.56,.48),sgra=(.44,.39,.34),pblu=(.42,.55,.66),ppin=(.80,.57,.50),white=(.80,.79,.76),black=(.05,.05,.055),oak=(.50,.33,.18),walnut=(.25,.14,.08),stonef=(.52,.49,.44),brass=(.72,.52,.22),pine=(.56,.40,.24),cactus=(.22,.33,.14),brickt=(.38,.17,.12),clear=(.10,.13,.16),copper=(.6,.35,.2),steel=(.55,.56,.58),cedar=(.45,.28,.16),carglass=(.045,.055,.065),mirror=(.72,.74,.77),alu=(.60,.61,.63),cream=(.80,.76,.68),lampg=(.85,.70,.45),mblue=(.12,.20,.32),slate=(.20,.22,.26),pgre=(.30,.42,.29),pflo=(.80,.16,.15),poch=(.79,.62,.33),pred=(.58,.27,.18),terra=(.58,.25,.15),stonec=(.66,.62,.54))
def tc7(m):   # a color for the outside of a model; a name may carry a tint: oak#ffefdc
    a,_,b=m.partition('#');c=TC7.get(a,(.9,.9,.9) if b else (.5,.45,.4));return tuple(v*(int(b[i:i+2],16)/255)**1.6 for v,i in zip(c,(0,2,4))) if b else c
_M7=_j.load(open(_R+'mats.json'))
def fin7(id,hx):   # the middle color of a finish as it is painted on that house
    m=_M7.get(id,{});c=np.array(m.get('c',(1,1,1)),float);t=m.get('t');f=next((_R+f'mats/{t}{e}' for e in('_d.jpg','.jpg','_d.webp','.webp','.png') if t and os.path.exists(_R+f'mats/{t}{e}')),None)
    if f:c=c*(cv2.imread(f)[:,:,2::-1][:,:,::1].reshape(-1,3).astype(float)/255).__pow__(2.2).mean(0)
    if hx:c=c*(np.array([int(hx[i:i+2],16)/255 for i in(1,3,5)])**2.2)
    return np.clip(c,.015,.85)
def cut7(P,N,F,e):   # fewer triangles, nothing moved further than e metres: a column stays a column
    if len(F)<9:return P,N,F
    q,v=np.unique((P*500).round(),axis=0,return_inverse=True);q=q/500;G=v.ravel()[F];G=G[(G[:,0]!=G[:,1])&(G[:,1]!=G[:,2])&(G[:,0]!=G[:,2])]
    ix=G.astype(np.uint32).ravel();d=np.zeros_like(ix);k=_sm(d,ix,q.astype('f4').copy(order='C'),target_index_count=0,target_error=float(e),options=_ABS);f=d[:k].reshape(-1,3).astype(int)
    if not len(f):return P[:0],N[:0],f
    fn=np.cross(q[f[:,1]]-q[f[:,0]],q[f[:,2]]-q[f[:,0]]);l=np.linalg.norm(fn,axis=1);f,fn,l=f[l>1e-9],fn[l>1e-9],l[l>1e-9];u=fn/l[:,None]   # soft over round things, sharp at edges over 40 degrees
    c=f.ravel();o=np.argsort(c,kind='stable');t=np.repeat(np.arange(len(f)),3);n=np.zeros((len(c),3));b=np.r_[0,np.flatnonzero(np.diff(c[o]))+1,len(c)]
    for x,y in zip(b[:-1],b[1:]):r=o[x:y];w=t[r];n[r]=((u[w]@u[w].T)>.766).astype(float)@fn[w]
    n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12);_,a,r=np.unique(np.c_[c,(n*50).round()],axis=0,return_index=True,return_inverse=True);return q[c[a]],n[a],r.reshape(-1,3)
def big7(P,F,s):   # only the pieces that still show at this size
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    q,inv=np.unique((P*500).round(),axis=0,return_inverse=True);inv=inv.ravel();G=inv[F];n=len(q);g=coo_matrix((np.ones(len(F)*2),(np.r_[G[:,0],G[:,1]],np.r_[G[:,1],G[:,2]])),(n,n));_,lb=connected_components(g,False);lo=np.full((lb.max()+1,3),1e9);hi=-lo;np.minimum.at(lo,lb[inv],P);np.maximum.at(hi,lb[inv],P);e=np.sort(hi-lo,1);ok=(e[:,2]>s)&(e[:,1]>s*.28);return F[ok[lb[inv[F[:,0]]]]]
def beach7():   # the beach house has no shell file of its own: taken from the street, turned back to its own front
    import zlib,struct
    z=zlib.decompress(open(_R+'h_street.bin','rb').read());n=struct.unpack('<I',z[:4])[0];j=_j.loads(z[4:4+n]);h=next(q for q in j['houses'] if q['id']=='beach');b0=4+n;c,s=np.cos(-h['a']),np.sin(-h['a']);R=np.array([[c,0,s],[0,1,0],[-s,0,c]]);O=[]
    g_=lambda g,k,t,w:np.frombuffer(z,t,g['n']*w if k!='I' else g['i'],b0+g[k])
    for g in j['groups']:
        if g['h']!='beach':continue
        P=g_(g,'P','<u2',3).reshape(-1,3)/65535*np.array(g['sp'])+np.array(g['lo']);N=g_(g,'N','i1',3).reshape(-1,3)/127;F=g_(g,'I','<u4',1).reshape(-1,3)[:,::-1];O.append((g['k'],g['m'],(P-[h['x'],h['y'],h['z']])@R.T,N@R.T,F))
    return O
LAST7={}
def model7(h,L_=.50,n=9000):
    d=pickle.load(open(_S+f'ext_{h}.pkl','rb'));s=_j.load(open(_R+f'start_{h}.json'))['s'];gy=d['gy'];fc=lambda k:fin7(*(s.get(k) or ['paint','#e9e4da']));m=M();W=[]
    def add(P,N,F,c):
        if len(F):W.append((np.asarray(P,float),np.asarray(N,float),np.asarray(F),np.asarray(c,float)))
    for p in d['planes']:
        P=np.asarray(p[1],float);nn=np.asarray(p[8] if len(p)>8 else p[7],float);nn=nn/np.linalg.norm(nn);F=np.asarray(p[2]);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])@nn;crv=len(p)>9 and p[9];F=F if crv else np.where(f[:,None]<0,F[:,::-1],F);add(P,__import__('ringw').along(P,F,*crv)[0] if crv else np.tile(nn,(len(P),1)),F,fc(p[0]))
    if h=='beach':
        W.clear();d['trim']=[]
        for k_,m_,P,N,F in beach7():
            c=(.055,.075,.095) if m_=='pane' else fc(k_) if k_ else {'stonec':(.52,.50,.46),'cedarc':(.42,.22,.115),'doorw':(.23,.105,.05)}.get(m_,tc7(m_))
            if m_!='pane' and not k_:F=big7(P,F,.32)
            if len(F):add(P,N,F,c)
    for t in d['trim']:
        mt,P,N,F=t[:4];C=t[4] if len(t)>4 else None;P,N,F=np.asarray(P,float),np.asarray(N,float),np.asarray(F);c=fc({'ext':'ext.4','skin':'ext.0','trenc':'ext.1'}[mt]) if mt in('ext','skin','trenc') else tc7(mt);F=big7(P,F,.32)
        if not len(F):continue
        if C is not None:c=np.asarray(C,float)[:,:3].mean(0)
        add(P,N,F,c)
    boat=h in('yach','hbot','sailb')
    if boat:W=[(P,N,F[(P[F][:,:,1]>gy-.30).any(1)],c) for P,N,F,c in W];W=[(np.maximum(P,[-1e9,gy-.02,-1e9]),N,F,c) for P,N,F,c in W if len(F)]
    lo=np.min([w[0].min(0) for w in W],0);hi=np.max([w[0].max(0) for w in W],0);k=L_/max(hi[0]-lo[0],hi[2]-lo[2]);o=np.array([(lo[0]+hi[0])/2,gy,(lo[2]+hi[2])/2]);y0=.022
    e_=max(hi[0]-lo[0],hi[2]-lo[2],(hi[1]-lo[1])*.6)*.0013   # how much a thing may move: about four millimetres on the big models in the showroom
    for _ in range(4):
        V=[(P,N,F,c) if np.ndim(c)>1 else (*cut7(P,N,F,e_),c) for P,N,F,c in W];LAST7[h]=(sum(len(w[2]) for w in V),e_)
        if LAST7[h][0]<=n:break
        e_*=1.35
    for P,N,F,c in V:
        if not len(F):continue
        Q=(P-o)*k+[0,y0,0];m.add('matte',Q,F,Q[:,:2],c,N) if np.ndim(c)==1 else m.add('matte',Q,F,Q[:,:2],tuple(np.asarray(c).mean(0)),N)
    def box(mt,a,b,c):   # from corner a to corner b, in the house's own metres
        a,b=(np.asarray(v,float) for v in(a,b));w=(b-a)*k;q=((a+b)/2-o)*k+[0,y0,0];pbx(m,mt,max(.0012,w[0]),max(.0012,w[1]),max(.0012,w[2]),tuple(q),c)
    fr=fc('ext.4');PN=[]   # panes with slanting edges are taken as they are: under a steep gable a plain rectangle would stick out through the roof
    for g in d.get('glass',()):
        if g[0]!='q':continue
        P=np.array(g[1],float)
        if min(np.ptp(P[:,0]),np.ptp(P[:,2]))>.06:   # panes in round and slanting walls: as they are, seen from both sides
            for t in [(0,i,i+1) for i in range(1,len(P)-1)]:
                f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);l=np.linalg.norm(f)
                if l<1e-6:continue
                for q in(-1,1):Q=(P[list(t)]+q*f/l*.012-o)*k+[0,y0,0];m.add('gloss',Q,np.array([[0,1,2] if q>0 else [0,2,1]]),Q[:,:2],(.055,.075,.095),np.tile(q*f/l,(3,1)))
            continue
        ax=int(np.argmin(np.ptp(P,0)));c=P[:,[2 if ax==0 else 0,1]];A=abs(np.dot(c[:,0],np.roll(c[:,1],-1))-np.dot(c[:,1],np.roll(c[:,0],-1)))/2;PN.append(((0,2) if ax==2 else(1,3),c.min(0),c.max(0),P[:,ax].mean(),A,P))
    if h=='pent':d['xw']=list(d['xw'])+[tuple(g) for g in d['glass'] if g[0]!='q' and (g[2]-g[1])*(g[4]-g[3])>.5 and not any(v[0]==g[0] and abs(v[5]-g[5])<.4 and v[1]<(g[1]+g[2])/2<v[2] and v[3]<(g[3]+g[4])/2<v[4] for v in d['xw'])]   # the flats of the tower have files of their own; their windows are only panes here
    for p in PN:   # a flat pane that belongs to no window of the list: in the front of a bay, in a tower
        if any(v[0] in p[0] and abs(p[3]-v[5])<.35 and v[1]<(p[1][0]+p[2][0])/2<v[2] and v[3]<(p[1][1]+p[2][1])/2<v[4] for v in d['xw']):continue
        P=p[5]
        for t in [(0,i,i+1) for i in range(1,len(P)-1)]:
            f=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]);l=np.linalg.norm(f)
            if l<1e-6:continue
            for q in(-1,1):Q=(P[list(t)]+q*f/l*.012-o)*k+[0,y0,0];m.add('gloss',Q,np.array([[0,1,2] if q>0 else [0,2,1]]),Q[:,:2],(.055,.075,.095),np.tile(q*f/l,(3,1)))
    cutw=[]
    for v in d['xw']:
        w,a,b,l,u,z=v;I=[p for p in PN if w in p[0] and abs(p[3]-z)<.35 and p[1][0]>a-.08 and p[2][0]<b+.08 and p[1][1]>l-.1 and p[2][1]<u+.1];A=sum(p[4] for p in I)
        if A and A<.80*(b-a)*(u-l):
            cutw.append(v)
    for w,z in {(v[0],round(v[5],2)) for v in cutw}:
        q=1 if w in(2,3) else -1;ax=2 if w in(0,2) else 0
        for p in PN:
            if w not in p[0] or abs(p[3]-z)>.35:continue
            P=p[5].copy();P[:,ax]=z+q*.12;nn=np.zeros(3);nn[ax]=q;F=np.array([(0,1,2),(0,2,3)]);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])@nn;F=np.where(f[:,None]<0,F[:,::-1],F)[abs(f)>1e-4];Q=(P-o)*k+[0,y0,0];U=[m.add('gloss',Q[t],np.array([[0,1,2]]),Q[t][:,:2],(.055,.075,.095),np.tile(nn,(3,1))) for t in F]
    for w,a,b,l,u,z in [v for v in d['xw'] if v not in cutw]:   # frame, glass and one bar, each a little prouder than the last
        q=1 if w in(2,3) else -1;bars=[((a+b)/2-.035,(a+b)/2+.035,l,u)] if b-a>1.5 else []
        for t_,mt,c,A,B_,L0,U0 in[(.10,'matte',fr,a-.09,b+.09,l-.11,u+.11),(.15,'gloss',(.055,.075,.095),a+.03,b-.03,l+.02,u-.02),(.20,'matte',fr,a,b,(l+u)/2-.035,(l+u)/2+.035)]+[(.20,'matte',fr,*v) for v in bars]:
            z0,z1=sorted((z-q*.05,z+q*t_));box(mt,(A,L0,z0) if w in(0,2) else (z0,L0,A),(B_,U0,z1) if w in(0,2) else (z1,U0,B_),c)
    for w,a,b,lo_,hi_,z in d['xd']:box('matte',(a,lo_,z-.09) if w in(0,2) else (z-.09,lo_,a),(b,hi_,z+.09) if w in(0,2) else (z+.09,hi_,b),(.20,.11,.06))
    X,Z=(hi[0]-lo[0])*k+.10,(hi[2]-lo[2])*k+.10;B(m,'oak',X+.02,.018,Z+.02,(0,.009,0),(.55,.38,.24),r=.003);pbx(m,'matte',X,.004,Z,(0,.020,0),(.055,.20,.26) if boat else (.17,.27,.085))
    for sx,sz,r_ in(() if boat else ((-1,1,.030),(1,-1,.036))):x,z=sx*(X/2-.028),sz*(Z/2-.026);cy(m,'matte',.0035,.05,(x,.021,z),(.16,.10,.06),n=6);S(m,'matte',r_,(x,.075,z),(.13,.24,.07),sy=1.15,n=9)
    return m
HM7=dict(vic='Victorian house',craft='Craftsman bungalow',villa='Mediterranean villa',beach='Modern beach house',ranch='Desert ranch',tiny='Tiny house',lodge='Mountain lodge',school='Old schoolhouse',factory='Factory lofts',barca='Barcelona apartment house',deco='Streamline house',greek='Greek Revival house',glas='Glasgow house',pomo='Postmodern house',shot='New Orleans cottage',prair='Prairie house',kyoto='Kyoto townhouse',vien='Vienna apartment house',brown='Brooklyn brownstone',riad='Moroccan courtyard house',cargo='Berlin container house',tudor='Tudor cottage',treeh='Treehouse',seven='Cedar house of 1974',castle='Storybook castle',paris='Paris apartment house',lhouse='Lighthouse keeper’s house',singa='Shophouse, Singapore',baire='Long patio house, Buenos Aires',auck='New Zealand villa',sanaa="Tower house, Sana'a",haiti='Haitian gingerbread house',gonda='Ethiopian highland castle',haban='Town house, Havana',beij='Beijing courtyard house',hanok='Seoul courtyard hanok',lagos='Town house, Lagos',telav='Apartment house, Tel Aviv',scot='Scottish tower house',thai='Thai teak house',sydn='Terrace house, Sydney',pueb='Mexican courtyard house',djen='Earthen town house, Niger delta',hanoi='Tube house, Hanoi',nasr='Palace round a long pool',andal='Andalusian patio house',gyre='Turning garden tower',oasis='Earthen oasis house',cairo="Old Cairo merchant's house",levan='Triple-arch house',jord='Stone farmhouse, Jordan',stak='Balancing house',tokyo='Tokyo apartment building',marin='Marina and beach club',queen='Queenslander on stumps',persi='Persian courtyard house',tashk='Tashkent courtyard house',hoop='Ring apartment building',havel='Rajasthan courtyard house',himal='Himalayan farmhouse',colon='Brick colonial',cape='Cape Cod house',onda='Wave house',recre='Recreation center',libr='Public library',svalb='Arctic row houses on stilts',torf='Icelandic turf farmhouse',dacha='Dacha',pent='Apartment tower',cotta='Thatched cottage',mill='Windmill home',octa='Eight-sided house',sheph='Shepherd’s hut on wheels',cabo='Railway caboose',afram='A-frame cabin',sanfr='San Francisco painted house',earth='Grass-roofed hillside house',dome='Geodesic dome home',dutch='Dutch canal house',cresc='London crescent',chato='French château',bavar='Bavarian farmhouse',bohem='Bohemian castle',calco='Glass and concrete house',neco='New England coastal house',farmh='Farmhouse',neocl='Neoclassical mansion',venez='Venetian canal house',montr='Montreal duplex',wald='Cabin in the woods',club='Pool and tennis club with a club house',sailb='Ocean sailboat',jer='Small model of a Jerusalem stone house',grdn='Community garden with a greenhouse',prk='Park with a picnic pavilion',splt='Split-level',van='Camper van with a deck',camper='Motorhome with slide-outs',tent='Tent house on a platform',yach='Motor yacht',hbot='Houseboat of 1975',bunkr='Underground luxury bunker',sovi='Soviet panel apartment house',mobil='Mobile home of 1972',eigh='House of 1986',bauh='Bauhaus house',swah='Swahili coral-stone house',palaf='Stilt house from Chile',finca='Colombian coffee farmhouse',spanish='Spanish Revival house',chalet='Swiss chalet')
for h_,n_ in HM7.items():KIT2.append(('mod_'+h_,'Scale model, '+n_[0].lower()+n_[1:] if n_.split()[0] in('Modern','Ocean','Old','Tiny','Desert','Factory','Mountain','Coffee','Stilt') else 'Scale model, '+n_,'miniature architecture little house shelf desk architect showroom','f','Little things',(lambda h=h_:model7(h)),None))
KM37={'mod_'+h_:'oak' for h_ in HM7}
