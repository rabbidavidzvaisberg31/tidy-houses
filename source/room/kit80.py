"""Smoke and carbon monoxide alarms, and stove hoods whose ducts run on up to the ceiling (see up.py). Our own designs (kit2's namespace, after kit79)."""
K80=len(KIT12);W80=(.93,.93,.915);G80=(.20,.20,.21);S80=(.80,.81,.83)
def _face80(m,r,y,n,C=G80,mat='black',l=.016):   # slots round the rim that let the smoke in
    for a in np.arange(n)*2*pi/n:B(m,mat,l,.0035,.004,(r*np.cos(a),y,r*np.sin(a)),C,ry=-a+pi/2,r=0)
def smslm():   # thin sealed alarm: a disc held off the ceiling by a shadow gap
    m=M();L(m,'black',[(0,0),(.043,0),(.043,-.010),(0,-.010)][::-1],C=G80,n=36,sm=0);L(m,'white',[(0,-.008),(.052,-.008),(.056,-.012),(.056,-.020),(.050,-.026),(.018,-.0285),(0,-.0288)][::-1],C=W80,n=44);ring(m,'white',.016,.0009,(0,-.0288,0),(.72,.72,.71),n=32,q=5);S(m,'led',.0022,(.034,-.0275,0),(.2,1,.3),n=8);return m
def smcom():   # smoke and carbon monoxide in one: vents round the rim, a big test button, a speaker
    m=M();L(m,'white',[(0,0),(.072,0),(.072,-.010),(.066,-.013),(.066,-.024),(.071,-.027),(.069,-.036),(.052,-.045),(0,-.046)][::-1],C=W80,n=36,sm=0);_face80(m,.0665,-.0185,18)
    L(m,'plas',[(0,-.045),(.019,-.045),(.0185,-.0485),(.015,-.0495),(0,-.0495)][::-1],C=(.80,.80,.79),n=28);[b0(m,'black',.022-.004*abs(i),.001,.002,-.040,-.0456,.005*i,G80,r=.0003,seg=1) for i in(-2,-1,0,1,2)];S(m,'led',.0024,(.036,-.0453,.012),(.2,1,.3),n=8);S(m,'plas',.0024,(.036,-.0453,-.012),(.9,.6,.1),n=8);return m
def smwal():   # round alarm for the wall, a hand below the ceiling
    q=M();q.merge(smcom(),(0,0,0));m=M();m.merge(q,(0,0,0),rx=-pi/2);return m
def coplg():   # sits on the wall outlet: window with a number, two buttons
    m=M();b0(m,'enamel',.074,.118,.006,0,0,.003,(.90,.90,.88),r=.002);BW(m,'white',.082,.132,.036,(0,.004,.025),W80,r=.012);b0(m,'black',.050,.026,.002,0,.038,.0435,(.10,.12,.11),r=.002);seg7(m,'0',.017,(.010,.038,.045),(.35,1,.45));[cZ(m,'plas',.0085,.003,x,-.002,.0425,(.74,.75,.76),n=18) for x in(-.017,.017)]
    [b0(m,'black',.034,.0024,.002,0,-.026-.007*i,.0432,G80,r=.0005,seg=1) for i in range(5)];S(m,'led',.0022,(0,.017,.0432),(.2,1,.3),n=8);return m
def htalm():   # heat alarm for kitchens and garages, where smoke and fumes would set the others off
    m=M();L(m,'white',[(0,0),(.058,0),(.058,-.012),(.046,-.020),(.030,-.022),(0,-.022)][::-1],C=W80,n=44,sm=0)
    for a in np.arange(4)*pi/2+.4:T(m,'white',[(.022*np.cos(a),-.021,.022*np.sin(a)),(.020*np.cos(a),-.040,.020*np.sin(a)),(.010*np.cos(a),-.047,.010*np.sin(a))],.0022,6,W80)
    ring(m,'white',.011,.0018,(0,-.047,0),W80,n=24);S(m,'brass',.006,(0,-.036,0),(.85,.62,.36),n=12);S(m,'led',.0022,(.042,-.0205,0),(1,.2,.12),n=8);return m
def sphed():   # a home fire sprinkler: a small brass head in its plate. One material and few triangles: a big hall has a hundred of them
    m=M();BR=(.80,.60,.34);L(m,'steel',[(0,0),(.041,0),(.041,-.002),(.030,-.008),(.017,-.009),(0,-.009)][::-1],C=S80,n=14);L(m,'steel',[(0,-.006),(.0085,-.006),(.0085,-.018),(0,-.018)][::-1],C=BR,n=8,sm=0);[T(m,'steel',[(s*.007,-.016,0),(s*.0125,-.026,0),(s*.0105,-.038,0),(0,-.044,0)],.0017,4,BR,k=1) for s in(-1,1)];cY(m,'steel',.0022,.022,0,-.040,0,(.80,.10,.06),n=5);L(m,'steel',[(0,-.045),(.0155,-.046),(.0155,-.0475),(0,-.0475)][::-1],C=BR,n=8,sm=0);return m
def frblk():   # fire blanket in its case: two tapes to pull
    m=M();BW(m,'enamel',.19,.29,.042,(0,0,.021),(.70,.07,.05),r=.010);b0(m,'card',.13,.060,.001,0,.070,.0425,(.95,.95,.93),r=.0004,seg=1);[b0(m,'card',.10-.02*(i%2),.005,.0008,0,.085-.012*i,.0433,(.35,.05,.04),r=.0002,seg=1) for i in range(4)]
    b0(m,'cotton',.150,.012,.030,0,-.149,.021,(.90,.89,.85),r=.004);[b0(m,'cotton',.026,.075,.003,x,-.186,.021,(.92,.92,.90),r=.001) for x in(-.045,.045)];[b0(m,'plas',.028,.014,.004,x,-.224,.021,(.12,.12,.12),r=.001) for x in(-.045,.045)];return m
# ---- hoods
def _pyr(m,mat,w,d,w2,d2,y0,y1,C):   # four-sided canopy against the wall
    P=np.array([(-w/2,y0,0),(w/2,y0,0),(w/2,y0,d),(-w/2,y0,d),(-w2/2,y1,0),(w2/2,y1,0),(w2/2,y1,d2),(-w2/2,y1,d2)],float)
    for q in((3,2,6,7),(2,1,5,6),(0,3,7,4)):
        Q=P[list(q)];x=(Q[1]-Q[0])/np.linalg.norm(Q[1]-Q[0]);n=np.cross(Q[1]-Q[0],Q[3]-Q[0]);n/=np.linalg.norm(n);y=np.cross(n,x);m.add(mat,Q,np.array([[0,1,2],[0,2,3]]),np.stack([(Q-Q[0])@x,(Q-Q[0])@y],1),C,np.tile(n,(4,1)))
def hdcan(w=.92,C=(.95,.94,.90)):   # enameled canopy hood, rolled edge, seam strips
    m=M();d=.52;b0(m,'enamel',w,.085,d,0,.0425,d/2,C,r=.006);[cX(m,'steel',.0085,w+.012,0,y,d+.001,S80,n=12) for y in(.006,.082)];[cZ(m,'steel',.0085,d,s*(w/2+.001),y,0,S80,n=12) for s in(-1,1) for y in(.006,.082)]
    _pyr(m,'enamel',w-.03,d-.015,.30,.25,.084,.40,C);b0(m,'enamel',.30,.32,.25,0,.55,.125,C,r=.002);b0(m,'steel',.312,.014,.258,0,.405,.129,S80,r=.002);b0(m,'black',w-.07,.004,d-.07,0,-.001,d/2,(.12,.12,.12),r=.001);b0(m,'glow',.14,.006,.05,0,-.003,d-.13,(1,.90,.74),r=.002);return m
def hdvis(w=.60):   # small plain visor and its round pipe
    m=M();d=.46;o=M();upr(o,'white',[(0,0),(d,0),(d,.045),(.24,.115),(0,.115)],-w/2,w,W80,r=.004);m.merge(o,(0,0,0),ry=-pi/2);b0(m,'alu',w-.06,.004,d-.06,0,-.001,d/2,(.55,.56,.57),r=.001);[b0(m,'black',.022,.010,.004,.17+.04*i,.022,d,G80,r=.001) for i in range(3)];cY(m,'white',.064,.36,0,.115,.12,W80,n=28);ring(m,'white',.066,.0045,(0,.120,.12),W80,n=28,q=6);b0(m,'glow',.10,.005,.05,-.16,-.002,.33,(1,.93,.82),r=.002);return m
def hdstr(w=.92):   # streamlined hood of the 1930s: a rounded nose and three bright bands
    m=M();o=M();A=[(0,0),(.50,0)]+[(.18+.32*np.cos(t),.06+.30*np.sin(t)) for t in np.linspace(0,pi/2,10)]+[(0,.36)];upr(o,'steel',A,-w/2,w,(.72,.73,.75),r=.004);m.merge(o,(0,0,0),ry=-pi/2)
    for y in(.05,.085,.12):z=.18+.32*np.sqrt(max(0,1-((y-.06)/.30)**2)) if y>.06 else .50;b0(m,'alu',w+.006,.011,.010,0,y,z+.001,(.95,.95,.96),r=.003)
    b0(m,'steel',.36,.34,.17,0,.53,.085,(.72,.73,.75),r=.004);[b0(m,'alu',.366,.010,.176,0,y,.088,(.95,.95,.96),r=.002) for y in(.372,.392,.412)];b0(m,'black',w-.08,.004,.40,0,-.001,.24,(.12,.12,.12),r=.001);b0(m,'glow',.30,.005,.05,0,-.003,.38,(1,.92,.78),r=.002);return m
def hdcei():   # flush in the ceiling over an island: a floating panel, air goes in round its edge
    m=M();b0(m,'steel',1.10,.012,.62,0,-.006,0,(.86,.87,.88),r=.002);b0(m,'black',1.02,.006,.54,0,-.014,0,(.05,.05,.055),r=.001);b0(m,'steel',.92,.010,.44,0,-.024,0,(.80,.81,.83),r=.003);[b0(m,'glow',.80,.003,.012,0,-.0165,s*.250,(1,.96,.88),r=.001) for s in(-1,1)];return m
_a80='safety fire hall bedroom basement warning '
add12('Modern','Heating and cooling',[('sm_slm','Slim smoke alarm',_a80+'detector ceiling sealed battery',smslm,['#ffffff','#c9c5bb','#8d8f92','#3a3a3c']),('sm_com','Smoke and carbon monoxide alarm',_a80+'detector ceiling combined',smcom),('ht_alm','Heat alarm',_a80+'detector kitchen garage ceiling',htalm),('sp_hed','Home fire sprinkler',_a80+'ceiling water head',sphed)],'c')
add12('Modern','Heating and cooling',[('sm_wal','Wall smoke alarm',_a80+'detector',smwal),('co_plg','Plug-in carbon monoxide alarm',_a80+'detector outlet gas',coplg),('fr_blk','Fire blanket','safety kitchen extinguisher wall',frblk)],'w')
_h80='kitchen exhaust fan vent range stove '
EN80=['#ffffff','#efe3c4','#a9c4b4','#8fb0bf','#c9584a','#5c6b62','#3a3a3c']
add12('Classic','Heating and cooling',[('hd_can','Enameled canopy hood',_h80+'vintage',hdcan,EN80),('hd_vis','Small visor hood with a pipe',_h80+'apartment cabin',hdvis,EN80)],'w')
add12('Art Deco','Heating and cooling',[('hd_str','Streamlined steel hood',_h80+'1930s chrome',hdstr)],'w')
add12('Modern','Heating and cooling',[('hd_cei','Ceiling extractor for an island',_h80+'flush',hdcei)],'c')
LAMP.update(hd_can=(1,.6),hd_vis=(1,.5),hd_str=(1,.6),hd_cei=(1,.6))
KM80=dict(sm_slm='white',sm_com='white',ht_alm='white',sp_hed='steel',sm_wal='white',co_plg='white',fr_blk='enamel',hd_can='enamel',hd_vis='white',hd_str='steel',hd_cei='steel');KIT2+=KIT12[K80:]
