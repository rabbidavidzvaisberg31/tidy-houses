"""Furnishes the geodesic dome home of 1973 -> site/start_dome.json"""
from startlib import *
H=House('dome');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)};U=M.U
SH=lambda q:['shag',q]
H.floor(great='qoak',main=SH('#c08a3c'),loft=SH('#a5532e'),two=SH('#7d7a3a'),lnke='cork',lnkw='cork',dress='cork',closet='cork',study='cork',hall='terra',mud='terra',bath='goldt',mbath='goldt',green='flagt',porch='cedar',terr='cedar',cst='concr',mech='concr',laun='goldt',base=SH('#8a6a3a')) if 0 else None
F=dict(great=['qoak',None],main=SH('#c08a3c'),loft=SH('#a5532e'),two=SH('#7d7a3a'),lnke=['cork',None],lnkw=['cork',None],dress=['cork',None],closet=['cork',None],study=['cork',None],hall=['terra',None],mud=['terra',None],bath=['goldt',None],mbath=['goldt','#c9d6a0'],green=['flagt',None],porch=['cedar',None],terr=['cedar',None],bporch=['cedar',None],sporch=['cedar',None],cst=['concr',None],mech=['concr',None],laun=['goldt',None],base=SH('#8a6a3a'))
for k,v in F.items():H.S[k+'.5']=v
CR='#f3ead6'
H.paint('great main loft two',['paint',CR]);H.paint('lnke lnkw hall mud dress closet',['cedar',None]);H.paint('study',['cork',None]);H.paint('mbath',['ovals','#dfe3c4']);H.paint('bath',['ovals','#f0e2c8']);H.paint('base',['pan70',None]);H.paint('green',['paint','#f4f1e8']);H.paint('cst mech laun',['paint','#ece6d8'])
for q in H.R:H.S.setdefault(q[0]+'.4',['paint','#f6efdf'])
H.S['great.4']=['paint','#f7f0e0'];H.S['base.4']=['paint','#efe6d2']
H.S['ext.0']=['diagc',None];H.S['ext.1']=['tinc' if 0 else 'concr',None];H.S['ext.2']=['shakes','#a08a74'];H.S['ext.3']=['concr',None];H.S['ext.4']=['paint','#5a3d2a']
MUS,ORG,OLV,BRN,CRM,RUS,TEA='#c98a2c','#b5542a','#7a7a35','#5b3a26','#e6d8b8','#8c3f2a','#3f6a66';GLD,AVO,OR_,CR_='#d2902f','#7f8440','#c25a2c','#efe4c8'
SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))};top=lambda:len(H.L);sin,cos,rad=math.sin,math.cos,math.radians
RD={'great':(0,0,M.RC),'main':(M.EX,0,M.ER),'loft':(M.EX,0,M.ER),'two':(M.WX,0,M.WR),'green':(0,M.GZ,M.GR)}
def r(q,id,ang,y=None,t=None,gap=0):   # against a round wall, facing the middle; ang: from +x towards +z; y: hung on it at that height
    cx,cz,R=RD[q];w_,_,d=SZ[id];g=rad(ang);k=math.sqrt(R*R-w_*w_/4)-(d/2+.03 if y is None else .004)-gap;return a(id,cx+k*cos(g),cz+k*sin(g),y or 0,math.degrees(math.atan2(-cos(g),-sin(g))),t,wl=-1 if y is None else (0 if sin(g)<-.71 else 2 if sin(g)>.71 else 1 if cos(g)<0 else 3))
def at(q,rr,ang,id,face=None,t=None):   # out on the floor, rr from the middle; face: the spot it looks at
    cx,cz,_=RD[q];g=rad(ang);x,z=cx+rr*cos(g),cz+rr*sin(g);fx,fz=face or (cx,cz);return a(id,x,z,yaw=math.degrees(math.atan2(fx-x,fz-z)),t=t)
lit=lambda:H.L[-1].append(1)
# ---- the great dome: a sofa that bends round the fire
FX,FZ=-2.50,2.60;fa=math.degrees(math.atan2(FZ,FX));a('sv_fir',FX,FZ,yaw=180-(fa+180-90)-90 if 0 else math.degrees(math.atan2(-FX,-FZ))+180,t=OR_);lit()
k=SZ['dm_sof'][2];d_=1.62+.92-k/2;a('dm_sof',FX+d_*cos(rad(fa)),FZ+d_*sin(rad(fa)),yaw=math.degrees(math.atan2(-cos(rad(fa)),-sin(rad(fa)))),t=MUS)
for g,t in((292,ORG),(345,OLV)):x,z=FX+1.85*cos(rad(g)),FZ+1.85*sin(rad(g));a('dm_pap',x,z,yaw=math.degrees(math.atan2(FX-x,FZ-z)),t=t)
c(0,-1.05,1.0,'dm_pn3');r('great','dm_shl',166,1.62);r('great','pfiddle',112)
# music and plants, right of the door
r('great','sv_str',21);on(top(),.0,.70,0,'sv_lav') if 0 else None;r('great','sv_spk',10.5);r('great','sv_spk',31.5);r('great','sv_crt',47);r('great','pmonst',62,gap=.05);at('great',4.35,38,'rugsh2',t='#b5542a');at('great',4.6,40,'sv_bag',face=(3.2,.6));at('great',3.35,58,'sv_lou',face=(2.6,.9),t=BRN);r('great','sv_pol',52,gap=.12);lit();r('great','sv_clk',62,1.72) if 0 else None
# kitchen along the bend of the wall
K='great';r(K,'sv_frg',-16.6,t=GLD);b=r(K,'sv_bas',-24.4);on(b,0,.91,.02,'sv_per');b=r(K,'sv_bs2',-30.6);on(b,0,.91,-.03,'sv_can');r(K,'sv_snk',-38.4);b=r(K,'sv_bas',-46.2);on(b,0,.91,0,'toast');r(K,'sv_rng',-53.3,t=GLD);b=r(K,'sv_bs2',-60.5);on(b,0,.91,0,'bread');b=r(K,'sv_bas',-66.7);on(b,0,.91,0,'sv_ter')
r(K,'sv_hud',-53.3,2.02,t=GLD);r(K,'sv_upr',-62.0,1.86);r(K,'sv_upr',-27.0,1.86)
tx,tz=2.25,-2.10;t=a('sv_tab',tx,tz);[a('sv_chr',tx+.80*sin(q),tz+.80*cos(q),yaw=math.degrees(q)+180,t=ORG) for q in(.55,2.12,3.69,5.26)];on(t,-.02,.74,.05,'sv_fnd',t=OR_);on(t,-.12,.74,-.38,'sv_dsh');c(0,tx,tz,'dm_pnd')
# books behind, left of the back door
r('great','sv_wal',198.6);b=top();on(b,-.62,.68,.02,'books');on(b,.62,.68,.02,'books2');on(b,0,.74,.02,'dm_mod');on(b,-.62,1.04,.02,'sv_rok');on(b,.62,1.04,.02,'books');on(b,0,1.40,.02,'books');on(b,-.62,1.40,.02,'sv_tap');r('great','lb_crl',220);on(top(),-.5,.92,.02,'sv_grp');on(top()-1,.45,.92,.02,'sv_ter');r('great','sv_wal',241);b=top();on(b,-.62,.68,.02,'books2');on(b,.62,.68,.02,'books');on(b,0,.74,.02,'globe') if 0 else on(b,0,.74,.02,'sv_opt');on(b,.62,1.40,.02,'books');on(b,-.62,1.04,.02,'sv_tel',t=OR_);on(b,0,1.40,.02,'books2')
at('great',3.75,219,'dm_spl');b=top();on(b,.05,.49,-.02,'sv_cnd');on(b,-.2,.49,.16,'books2');at('great',4.35,232 if 0 else 236,'dm_pap',face=(-2.2,-1.6),t=TEA);at('great',4.45,203,'sv_lou',face=(-2.4,-1.6),t=OLV) if 0 else at('great',4.0,201,'sv_otm',t=RUS)
a('dmat',0,5.72,yaw=D);r('great','regis',12);r('great','regis',118);r('great','regis',192);r('main','regis',18);r('main','regis',-75);r('loft','regis',-38);r('two','regis',120);r('two','regis',-90);r('green','regis',60);r('green','regis',-65);r('great','dm_sun',71.0,1.55)
# ---- links
c(1,7.77,0,'sv_cei');w(1,2,6.85,1.6,'sv_btf');c(6,-7.77,0,'sv_cei');w(6,2,-6.85,1.6,'sv_scn',t=OR_);lit()
# ---- main bedroom
r('main','sv_rnd',-2,t=RUS);b=r('main','sv_cub',33);on(b,0,.42,0,'sv_msh',t=OR_);lit();r('main','sv_drs',-50,gap=.02);on(top(),-.42,.77,.02,'sv_opt');lit();on(top()-1,.38,.77,.02,'sv_ter');at('main',2.42,128,'dm_pap',t=MUS);r('main','sv_frn' if 0 else 'prubber',52);c(2,M.EX+.35,.35,'sv_glb');at('main',1.1,5,'rugsh2',t='#a5532e')
# ---- the loft
H.y=U
at('loft',1.35,20,'th_tel',face=(M.EX+3,1));at('loft',1.0,20,'rugsh4' if 0 else 'rugsh2',t='#c08a3c');at('loft',2.30,60,'sv_bag');at('loft',2.35,-25,'sv_fls',t=MUS);at('loft',2.45,5,'sv_fls',t=ORG);b=at('loft',2.45,100,'sv_cub');on(b,0,.42,0,'sv_lav');lit();at('loft',2.55,-52,'sv_crt');at('loft',2.6,130,'sv_ter' if 0 else 'sv_cub');on(top(),0,.42,0,'books')
H.y=0
# ---- dressing room, main bathroom
a('sv_war',6.72,-2.25,yaw=W);a('sv_war',8.82,-2.25,yaw=E);a('shoer',7.77,-3.10);c(4,7.77,-2.0,'sv_cei')
a('sv_tub',8.55,2.36,yaw=E,t=AVO);a('sv_van',6.68,1.72,yaw=W);w(5,1,1.72,1.50,'sv_mir');a('sv_toi',6.98,2.94,yaw=D,t=AVO);a('bmat',7.68,2.1,yaw=90);w(5,3,1.27,1.30,'towbar');c(5,7.77,2.1,'sv_cei')
# ---- round guest bedroom
r('two','sv_wbd',180,t=TEA);r('two','sv_nst',217,gap=.05);on(top(),0,.52,0,'sv_msh',t=GLD);lit();r('two','sv_nst',143,gap=.05);on(top(),0,.52,0,'sv_tel',t=CR_);b=r('two','sv_dsk',57,gap=.02);on(b,-.38,.74,.0,'sv_lav');lit();on(b,.25,.74,.05,'noteb');at('two',1.95,57,'sv_chr',face=(M.WX+2.6*cos(rad(57)),2.6*sin(rad(57))),t=ORG);r('two','sv_lou',-52,t=BRN);r('two','sv_mac',-35,1.62) if 0 else r('two','sv_owl',28,1.50);at('two',.9,20,'rugsh1');c(7,M.WX+.15,.1,'sv_swg')
# ---- closet, study
a('sv_war',-8.83,-1.95,yaw=W);a('shoer',-7.75,-2.70);a('hamper',-6.68,-2.6,yaw=E);c(8,-7.77,-1.9,'sv_cei')
b=a('sv_dsk',-7.95,2.55,yaw=D);on(b,-.42,.74,.02,'sv_lav');lit();on(b,.10,.74,.05,'noteb');on(b,.45,.74,.0,'dm_mod') if 0 else None;a('sv_chr',-7.95,1.92,yaw=N,t=TEA);a('steelsh' if 0 else 'booktall',-8.98,1.75,yaw=W);w(9,3,1.95,1.55,'dm_pln');a('sv_crt',-6.62,2.62,yaw=E);c(9,-7.77,1.9,'sv_cei')
# ---- back hall, bathroom, mudroom
w(10,3,-9.6,1.62,'sv_stp') if 0 else w(10,3,-9.55,1.62,'sv_stg');w(10,1,-9.65,1.55,'sv_mac');a('sv_pln' if 0 else 'ferns' if 0 else 'prubber',-.72,-6.78);c(10,0,-8.9,'sv_cei');c(10,.68,-10.6,'sv_frn')
a('shower',3.55,-10.45,t=None);a('sv_toi',2.10,-10.66,t=GLD);a('sv_van',3.82,-7.35,yaw=E);w(11,3,-7.35,1.50,'sv_mir');a('bmat',2.8,-9.5);w(11,2,2.0,1.30,'towbar');c(11,2.6,-8.7,'sv_cei')
w(12,3,-9.7,1.60,'coat');a('shoer',-1.30,-9.7,yaw=E);a('dmat',-2.6,-10.55);w(12,3,-7.0,1.5,'broom') if 0 else None;c(12,-2.1,-8.7,'sv_cei')
# ---- greenhouse
G='green';r(G,'gd_pot',2);r(G,'bk_gtm',180);r(G,'gd_hib',140);r(G,'gd_hib',52);r(G,'mlemt',-52,gap=.05);r(G,'ps_ort',-128,gap=.05) if 0 else r(G,'moliv',-128,gap=.05);at(G,1.1,-28,'dm_pap',t=OLV);r(G,'ppalm',-24 if 0 else 215,gap=.05) if 0 else None;at(G,1.35,205,'gd_str')
# ---- decks
a('sv_pln',-1.42,8.32,yaw=D);a('sv_pln',1.42,8.32,yaw=D);a('sv_lwn',-1.45,7.35,yaw=35,t=ORG);w(14,0,1.0,1.7,'sv_scn') if 0 else None
a('sv_lwn',M.EX-1.55,4.7,yaw=30,t=OLV);a('sv_lwn',M.EX+1.5,4.7,yaw=-25,t=ORG);a('sv_cub',M.EX+1.75,5.55);a('sv_pln',M.EX-1.5,5.70,yaw=D)
# ---- the cellar
H.y=-2.7;i=I['cst'];a('sv_skt',-1.75,-8.0,yaw=E);c(i,-2.3,-7.2,'sv_cei');w(i,3,-10.2,1.5,'a_moon')
i=I['base'];a('gm_pool',1.55,-1.6);b=a('sv_tv',-3.90,1.55,yaw=W);on(b,-.32,.77,.05,'sv_pad');a('dm_so2',-1.35,1.55,yaw=E,t=ORG);a('sv_bag',-2.9,3.35,yaw=150);a('sv_org',2.9,3.55,yaw=D);w(i,3,-1.6,1.5,'sv_stp');w(i,1,-1.2,1.5,'sv_clk');a('rugar7',-2.6,1.6,yaw=E);c(i,1.55,-1.6,'sv_spt');c(i,-2.0,1.5,'sv_cei');c(i,.4,2.2,'sv_bal');a('sv_crt',-3.95,2.75,yaw=W);a('sv_fls',.35,3.6,t=MUS)
i=I['mech'];a('furn',.1,-10.4);a('wheat2',1.35,-10.6);w(i,3,-9.4,1.5,'epanl');a('ws_brl',2.95,-8.15,yaw=D);w(i,2,1.0,1.4,'broom') if 0 else None;c(i,1.6,-9.2,'sv_cei')
i=I['laun'];a('washer',3.72,-6.9,yaw=E);a('dryer',3.72,-6.22,yaw=E);on(top(),0,.86,0,'deterg');a('sv_snk',1.6,-7.28);a('gm_jars',.2,-7.45);a('gm_jars',2.0,-4.55,yaw=D);a('ironb',.35,-4.75,yaw=D);c(i,1.5,-6.0,'sv_cei')
H.y=0
cd=[I[n] for n in('cst','base','mech','laun')];DB='#8a5a38'
fd={(0,1):None};fd=dict([((p,q),('drfla',DB)) for p in cd for q in cd]);fd.update({(12,16):('drwtwo' if 0 else 'drced',OR_),(2,15):('drpgl' if 0 else 'drgla',DB),(10,13):('drgla','#f4f1e8'),(13,17):('drgla','#f4f1e8'),(1,2):('drced',DB),(6,7):('drced',DB)})
H.doors(('drwsun','=#9c3d17'),('drgla',DB),('drfla',DB),extra=fd)
for x in H.L:
    if x[1].startswith('dr') and x[2] and x[2][0]=='=':x+=[0]*(9-len(x))+[{k:['card',x[2][1:]] for k in('oak','walnut','front')}];x[2]=None
H.save()
