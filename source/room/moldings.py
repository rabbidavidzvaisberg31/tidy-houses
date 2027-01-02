"""Interior trim in the manner of each house: what a casing round a door or window and a baseboard look like in section.
A casing is a list of (how far out from the opening, how far off the wall); a baseboard of (how high, how far off the wall), from the top down."""
import numpy as np
from math import pi
def _flat(t=.018,e=.003):return [(0,0),(0,t-e),(e,t),(1-e*12,t),(1,t-e),(1,0)]
C=dict(
 flat=_flat(),thin=_flat(.010,.002),
 rust=[(0,0),(0,.012),(.16,.030),(.84,.030),(1,.012),(1,0)],                                                     # a hewn board, its edges cut back
 clam=[(0,0),(0,.006),(.10,.010),(.34,.0145),(.62,.017),(.88,.0175),(1,.014),(1,0)],                             # the clamshell of the 1950s to the 1970s
 strip=[(0,0),(0,.005),(.06,.008),(.94,.008),(1,.005),(1,0)],                                                    # a vinyl strip
 ogee=[(0,0),(0,.007),(.08,.011),(.14,.009),(.36,.010),(.52,.013),(.66,.017),(.78,.018),(.84,.022),(.95,.022),(1,.018),(1,0)],   # a builder's molding
 vict=[(0,0),(0,.013),(.05,.019),(.12,.019),(.16,.013),(.24,.012),(.32,.020),(.41,.026),(.5,.028),(.59,.026),(.68,.020),(.76,.012),(.84,.013),(.88,.019),(.95,.019),(1,.013),(1,0)],
 flute=[(0,0),(0,.022),(.12,.022),(.16,.013),(.24,.013),(.28,.022),(.36,.022),(.40,.013),(.60,.013),(.64,.022),(.72,.022),(.76,.013),(.84,.013),(.88,.022),(1,.022),(1,0)],
 french=[(0,0),(0,.010),(.05,.015),(.12,.015),(.17,.009),(.42,.009),(.50,.014),(.60,.022),(.74,.028),(.82,.028),(.86,.034),(.97,.034),(1,.030),(1,0)],
 deco=[(0,0),(0,.010),(.22,.010),(.22,.018),(.44,.018),(.44,.026),(.72,.026),(.72,.018),(1,.018),(1,0)],
 groove=[(0,0),(0,.020),(.26,.020),(.28,.013),(.34,.013),(.36,.020),(.64,.020),(.66,.013),(.72,.013),(.74,.020),(1,.020),(1,0)],
 band=[(0,0),(0,.014),(.72,.014),(.72,.027),(1,.027),(1,0)],                                                    # a flat board with a raised outer band
 wave=[(0,0),(0,.010),(.10,.018),(.28,.027),(.48,.030),(.66,.025),(.80,.015),(.92,.007),(1,.004),(1,0)],          # a soft swell, nothing straight
 torus=[(0,0),(0,.012),(.20,.012),(.24,.022),(.34,.029),(.50,.032),(.66,.029),(.76,.022),(.80,.012),(1,.012),(1,0)],
 stucco=[(0,0),(0,.004),(.10,.009),(.30,.012),(.72,.012),(.92,.007),(1,.002),(1,0)],                              # a raised plaster band
 stone=[(0,0),(0,.008),(.14,.020),(1,.020),(1,0)],
 boat=[(0,0),(0,.007),(.10,.013),(.22,.016),(.78,.016),(.90,.013),(1,.007),(1,0)],
 angle=[(0,0),(0,.022),(.10,.022),(.10,.006),(1,.006),(1,0)],                                                    # a steel angle
 bead=[(0,0),(0,.012),(.05,.018),(.13,.018),(.18,.012),(.80,.012),(.84,.018),(.95,.022),(1,.018),(1,0)])
_shoe=[(.020,'+.0'),(.016,'+.008'),(.009,'+.012'),(0,'+.013')]
def base(k,h):
    s=lambda t:[(.020,t),(.017,t+.007),(.009,t+.012),(0,t+.013)]   # the little quarter round against the floor
    return dict(flat=[(h,0),(h,.010),(h-.003,.013),(0,.013)],thin=[(h,0),(h,.006),(h-.002,.008),(0,.008)],
     clam=[(h,0),(h,.006),(h*.86,.010),(h*.55,.013),(h*.2,.0145),(0,.0145)],
     ogee=[(h,0),(h,.005),(h-.008,.009),(h-.016,.008),(h-.030,.012),(0,.0135)],
     tall=[(h+.022,0),(h+.022,.006),(h+.012,.010),(h+.004,.018),(h-.006,.018),(h-.012,.013),(h-.030,.012),(h-.036,.018)]+s(.018),   # an old profiled base with its shoe
     cap=[(h+.018,0),(h+.018,.024),(h+.012,.028),(h+.004,.028),(h,.022),(h-.004,.018)]+s(.018),                                      # a square board, a small cap, a shoe
     fascia=[(h+.022,0),(h+.022,.024),(h+.010,.024),(h-.004,.012),(h*.52,.012),(h*.52,.018)]+s(.018),
     deco=[(h,0),(h,.008),(h*.72,.008),(h*.72,.015),(h*.40,.015),(h*.40,.022),(0,.022)],
     groove=[(h,0),(h,.018),(h-.016,.018),(h-.020,.012),(h-.028,.012),(h-.032,.018),(0,.018)],
     round=[(h,0),(h,.008),(h-.006,.016),(h-.016,.019),(h-.026,.016),(h-.032,.012),(0,.012)],
     rust=[(h,0),(h,.006),(h-.022,.022),(0,.022)],tile=[(h,0),(h,.006),(h-.005,.010),(0,.010)],
     plint=[(h,0),(h,.010),(h*.90,.013),(h*.42,.027),(h*.10,.031),(0,.031)],   # the slanted wooden skirting of the panel houses
     cove=[(h,0),(h,.003),(h*.45,.004),(h*.18,.008),(h*.05,.017),(0,.026)])[k]
# house: casing, how it is put together (mitred, corner blocks, a head board), baseboard
S=dict(beach=('flat','m','flat'),vic=('vict','b','tall'),craft=('flat','h','cap'),villa=('stucco','m','tile'),ranch=('clam','m','clam'),tiny=('flat','h','flat'),lodge=('rust','h','rust'),school=('band','m','cap'),
 factory=('angle','m','flat'),barca=('wave','m','round'),deco=('deco','m','deco'),greek=('flute','b','fascia'),glas=('bead','m','cap'),pomo=('torus','b','round'),shot=('vict','b','tall'),prair=('band','h','cap'),
 kyoto=('flat','p','thin'),vien=('groove','b','groove'),brown=('vict','b','tall'),riad=('stone','m','tile'),cargo=('angle','m','thin'),tudor=('rust','m','cap'),earth=('flat','p','thin'),sanfr=('vict','b','tall'),octa=('vict','b','tall'),pent=('deco','m','groove'),penta=('deco','m','groove'),pentb=('deco','m','groove'),pentc=('deco','m','groove'),pentd=('deco','m','groove'),mill=('rust','m','cap'),cotta=('rust','m','cap'),dacha=('groove','h','cap'),svalb=('flat','p','cap'),torf=('flat','h','flat'),afram=('flat','p','thin'),sheph=('flat','m','thin'),cabo=('flat','m','thin'),treeh=('rust','h','flat'),seven=('clam','m','clam'),dome=('clam','m','clam'),
 sanaa=('rust','m','tile'),auck=('vict','b','tall'),djen=('stone','m','tile'),pueb=('rust','m','tile'),oasis=('stone','m','tile'),andal=('rust','m','tile'),singa=('ogee','m','tall'),baire=('vict','m','tall'),haban=('ogee','m','tall'),haiti=('vict','b','tall'),nasr=('rust','m','tile'),cairo=('rust','p','rust'),tashk=('rust','p','rust'),persi=('rust','p','rust'),havel=('rust','p','rust'),marin=('angle','m','thin'),tokyo=('angle','m','thin'),stak=('angle','m','thin'),himal=('rust','h','rust'),cape=('bead','p','cap'),queen=('bead','p','tall'),colon=('french','p','tall'),onda=('angle','m','thin'),castle=('rust','m','rust'),libr=('ogee','p','tall'),recre=('angle','m','thin'),paris=('french','m','tall'),lhouse=('bead','h','tall'),chalet=('rust','h','rust'),spanish=('rust','m','tile'),finca=('rust','h','rust'),palaf=('flat','h','flat'),swah=('bead','m','tile'),
 beij=('flat','p','thin'),hanok=('flat','p','thin'),lagos=('ogee','m','ogee'),telav=('strip','m','cove'),hanoi=('groove','m','tile'),dutch=('groove','m','tile'),bauh=('angle','m','cove'),eigh=('ogee','m','ogee'),mobil=('strip','m','thin'),sovi=('boat','p','plint'),jord=('stone','m','tile'),levan=('stone','m','tile'),jer=('stone','m','tile'),grdn=('flat','h','flat'),club=('ogee','m','cove'),montr=('vict','m','cove'),neocl=('ogee','p','tall'),cresc=('ogee','m','tall'),farmh=('flat','p','cap'),neco=('bead','p','cap'),calco=('angle','m','thin'),chato=('stone','m','plint'),gonda=('stone','m','plint'),scot=('stone','m','plint'),bohem=('ogee','p','tall'),bavar=('rust','m','rust'),venez=('stone','m','tall'),wald=('flat','p','flat'),prk=('flat','h','flat'),splt=('clam','m','clam'),
 sailb=('boat','m','thin'),yach=('thin','m','thin'),hbot=('boat','m','flat'),van=('boat','m','thin'),camper=('boat','m','thin'),bunkr=('angle','m','cove'))
def _add(m,mt,P,n):   # flat strips of four corners each, facing n
    P=np.array(P,float).reshape(-1,3);n=np.repeat(np.array(n,float),4,0);k=np.arange(0,len(P),4);F=np.stack([k,k+1,k+2,k,k+2,k+3],1).reshape(-1,3)
    c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);f=(c*n[F[:,0]]).sum(1)<0;F[f]=F[f][:,::-1];m.add(mt,P,F,np.zeros((len(P),2)),N=n)
def _n(a,b):d=np.hypot(b[0]-a[0],b[1]-a[1]);return (-(b[1]-a[1])/d,(b[0]-a[0])/d)
def _cap(m,mt,Q,n):   # the end of a run, closed
    Q=np.array(Q,float);k=len(Q);F=np.array([[0,i,i+1] for i in range(1,k-1)]);c=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]).sum(0)
    if c@np.array(n)<0:F=F[:,::-1]
    m.add(mt,Q,F,np.zeros((k,2)),N=np.repeat([n],k,0).astype(float))
class Wall:
    def __init__(s,m,mt,al,b,sg,y,bx):s.m,s.mt,s.al,s.b,s.s,s.y,s.bx=m,mt,al,b,sg,y,bx
    def p(s,u,y,o):return (u,s.y+y,s.b+s.s*o) if s.al else (s.b+s.s*o,s.y+y,u)
    def v(s,u,y,o):return (u,y,s.s*o) if s.al else (s.s*o,y,u)
    def box(s,w,h,d,c,y,o,r=.002):s.bx(s.m,s.mt,w,h,d,s.p(c,y,o),r=r,seg=.35,ry=0 if s.al else pi/2)
    def disc(s,u,y,o,r):   # a turned rosette
        Q=[(r,0),(r,.004),(r*.80,.009),(r*.62,.009),(r*.52,.003),(r*.34,.003),(r*.22,.010),(0,.013)];P=[];N=[];n=16
        for i in range(len(Q)-1):
            e=_n((-Q[i][0],Q[i][1]),(-Q[i+1][0],Q[i+1][1]))
            for k in range(n):
                a,b=2*pi*k/n,2*pi*(k+1)/n;g=(a+b)/2;P+=[s.p(u+q[0]*np.cos(t),y+q[0]*np.sin(t),o+q[1]) for q,t in((Q[i],a),(Q[i],b),(Q[i+1],b),(Q[i+1],a))];N.append(s.v(-e[0]*np.cos(g),-e[0]*np.sin(g),e[1]))
        _add(s.m,s.mt,P,N)
def casing(W,h,L,R,yb,yt,cs,cap=False,floor=True):
    k,how,_=S[h];pr=[(a*cs,o) for a,o in C[k]];th=max(o for _,o in pr);P=[];N=[];mit=how in'mp';he=how=='h'
    for i in range(len(pr)-1):
        (a,o),(b,q)=pr[i],pr[i+1];x,z=_n(pr[i],pr[i+1]);ta,tb=(yt+a,yt+b) if mit else (yt,yt)
        P+=[W.p(L-a,yb,o),W.p(L-a,ta,o),W.p(L-b,tb,q),W.p(L-b,yb,q)];N.append(W.v(-x,0,z));P+=[W.p(R+a,yb,o),W.p(R+a,ta,o),W.p(R+b,tb,q),W.p(R+b,yb,q)];N.append(W.v(x,0,z))
        if not he:u=(a,b) if mit else (0,0);P+=[W.p(L-u[0],yt+a,o),W.p(R+u[0],yt+a,o),W.p(R+u[1],yt+b,q),W.p(L-u[1],yt+b,q)];N.append(W.v(0,x,z))
    _add(W.m,W.mt,P,N);w=R-L;c=(L+R)/2
    if he:   # a wider board lies across the top, with a bead under it and a cap over it
        W.box(w+2*cs+.03,cs+.018,th+.004,c,yt+.010+(cs+.018)/2,(th+.004)/2,.003);W.box(w+2*cs+.044,.012,th+.012,c,yt+.006,(th+.012)/2,.003);W.box(w+2*cs+.07,.018,th+.024,c,yt+cs+.028+.009,(th+.024)/2,.003)
    if how=='b':
        for u in(L-cs/2,R+cs/2):
            W.box(cs+.012,cs+.012,th+.006,u,yt+cs/2,(th+.006)/2,.003)
            W.box(cs*.62,cs*.62,.007,u,yt+cs/2,th+.0085,.002) if h=='vien' else W.disc(u,yt+cs/2,th+.006,cs*.40)
        if cap:W.box(w+2*cs+.03,.014,.036,c,yt+cs+.013,.018,.003);W.box(w+2*cs+.06,.016,.050,c,yt+cs+.028,.025,.003)
    if floor and h in('vic','brown','greek','shot','paris'):
        for u in(L-cs/2,R+cs/2):W.box(cs+.010,.235,th+.007,u,.1175,(th+.007)/2,.003)
def run(W,h,a,b,ht,enda=True,endb=True):   # a baseboard along the wall
    pr=base(S[h][2],ht);P=[];N=[]
    for i in range(len(pr)-1):
        (y0,o0),(y1,o1)=pr[i],pr[i+1];d=np.hypot(y1-y0,o1-o0)
        if d<1e-6:continue
        P+=[W.p(a,y0,o0),W.p(b,y0,o0),W.p(b,y1,o1),W.p(a,y1,o1)];N.append(W.v(0,(o1-o0)/d,(y0-y1)/d))
    _add(W.m,W.mt,P,N);Q=[(0,0)]+pr
    for e,u,s in((enda,a,-1),(endb,b,1)):
        if e:_cap(W.m,W.mt,[W.p(u,y,o) for y,o in Q],W.v(s,0,0))

# a crown where the house would have one and its own module draws none: (how high under the ceiling, how far off the wall), and in which wood
COVE=[(0,-.042),(.006,-.042),(.010,-.036),(.018,-.022),(.032,-.010),(.040,-.006),(.040,0)]
OGEE=[(0,-.085),(.010,-.085),(.013,-.076),(.022,-.060),(.040,-.044),(.054,-.028),(.062,-.014),(.070,-.012),(.070,0)]
BATT=[(0,-.026),(.006,-.026),(.009,-.020),(.022,-.007),(.026,-.005),(.026,0)]
CR=dict(ranch=(COVE,'white'),splt=(COVE,'white'),eigh=(OGEE,'white'),sovi=(COVE,'white'),mobil=(BATT,'oak'),hbot=(BATT,'oak'))
def crown(h,g,RMS,OUT,Y0,HH,H,stairs,mold):
    c=CR.get(h)
    if not c:return
    low={q['a'] for q in stairs if 'a' in q}
    for r,q in enumerate(RMS):
        if r in OUT or r in low or q[0] in('garage','mech','base','cellar','shop','stairs') or HH[r]>H+.02:continue
        x0,x1,z0,z1=q[2:6];y=Y0[r]+HH[r]
        for w in range(4):
            al=w in(0,2);b=(z0,x0,z1,x1)[w];s=1 if w<2 else -1;lo,hi=(x0,x1) if al else (z0,z1);mold(g((r,w),c[1]),c[1],c[0],lo,hi,(lambda u,v,o:(u,y+v,b+s*o)) if al else (lambda u,v,o:(b+s*o,y+v,u)))

# rooms whose woodwork differs from the rest of the house: the good rooms dark, the back rooms painted, or the other way round
_FS='white#48554f'   # the enclosed stairs of the tower: painted steel frames, no wood
WOODS=dict(pent=(('back','st1','cst','mech','emach','trash','plant','stor','gpass'),_FS,None),**{'pent'+p:(tuple(f'sw{n}' for n in range(1,9))+('sst',)+tuple(f'tr{n}' for n in range(2,9)),_FS,None) for p in 'abcd'},sanfr=(('hall','parlor','bay','lib','dining','landu'),'oak#8a5a34',None),glas=(('hall','landing','dining','library'),'walnut',None),brown=(('hall','parlor','dining','hallu','lib','main','den','hallg'),None,'white'),**{'gyre'+p:(tuple(f'{k}{n}' for k in('st','s','tc') for n in range(12))+('mech','stor','hall0','tnk','work'),_FS,None) for p in('','a','b','c')},libr=((),None,'oak#a48a68'))
def wood(h,room,usual):
    q=WOODS.get(h)
    return usual if not q else (q[1] or usual) if room in q[0] else (q[2] or usual)
