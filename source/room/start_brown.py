"""Furnishes the 1888 Brooklyn brownstone -> site/start_brown.json (things then settle onto whatever is under them)"""
import json,math,brown
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;GL,U,V=brown.GL,brown.U,brown.V;CG,C0,C1,C2=GL+brown.HG,brown.HA,U+brown.HB,V+brown.HC
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y):return a(id,x,z,y,ab=True)
RD,GN,NA,GO,PU,CR,BK='#7a2f3a','#2f4a3f','#2f3d5a','#a9803e','#5d3f5e','#c9bda4','#2c2b2d'
# ---- garden floor
FL[0]=GL
a('bs_hal',2.84,1.35,yaw=E,t=GN);a('bs_spk',3.1,2.3,1.3,E,wl=3);a('bs_ete',2.88,-5.75,yaw=E) if 0 else a('bs_stb',2.75,-6.15);on(len(L),0,.70,0,'pfern');a('rugbf5',1.70,1.2,yaw=W);c('bs_cei',1.65,1.5,CG);c('bs_cei',1.62,-3.2,CG)
a('bs_sof',-2.72,-2.35,yaw=W,t=GN);a('rugbf',-1.35,-2.75,yaw=W);t=a('bs_stb',-2.82,-3.70);on(t,0,.70,0,'bs_tbl');a('bs_rok',-1.15,-4.25,yaw=-20,t=RD);a('piano',-1.75,.16,yaw=D);a('pstool',-1.75,-.45);on(len(L)-1,.45,1.195,0,'bs_tea') if 0 else on(len(L)-1,.40,1.195,0,'bs_ste');on(len(L)-2,-.40,1.195,0,'bs_alb')
e=a('bs_ete',.88,-1.75,yaw=E);on(e,0,.84,0,'bs_blk');on(e,.0,1.18,0,'bear');on(e,-.15,.48,0,'booken');a('bs_dol',.68,-3.35,yaw=E);a('bs_trn',-.75,-2.55,.014,60);a('bs_mus',-2.86,-5.75,yaw=W);on(len(L),0,1.03,0,'globew');a('bs_arm',-1.95,-5.85,yaw=20,t=GO);a('bs_sam',1.08,-4.9,1.2,E,wl=3);c('bs_gs3',-1.0,-2.9,CG) if 0 else c('bs_cei',-1.0,-3.0,CG);c('bs_cei',-1.0,-5.2,CG);a('bs_brg',-1.0,.5,1.32,D,wl=2) if 0 else None
a('bs_tub',-2.12,1.06);a('bs_toi',-.55,.95);a('tp',-.05,.80);a('bs_wst',-.75,2.30,yaw=D);a('bs_mdc',-.75,2.6,1.30,D,wl=2);a('towbar',-2.1,2.6,1.25,D,wl=2);a('bmat',-1.9,1.80);c('bs_cei',-1.0,1.6,CG)
a('furn',-2.55,3.20);a('wheat2',-1.55,3.05);a('epanl',-3.1,4.55,.95,W,wl=1);a('dryer',-.98,6.12,yaw=D);a('washer',-.32,6.12,yaw=D);on(len(L),0,.85,0,'deterg');a('hamper',.45,6.20,yaw=D);a('bs_sin',2.78,4.85,yaw=E);a('bs_bs2',2.76,5.95,yaw=E);a('bs_upr',3.1,5.95,1.28,E,wl=3) if 0 else None;a('broom',2.98,3.3,yaw=E);s=a('bs_isl',.1,4.55);on(s,.4,.80,0,'bs_ket') if 0 else on(s,.35,.80,0,'basket');c('bs_cei',-1.6,4.6,CG);c('bs_cei',1.6,4.6,CG);a('bs_lin',0,3.0) if 0 else None
# ---- parlor floor
FL[0]=0
a('bs_tre',2.90,5.72,yaw=E);a('dmat',1.95,6.05);a('rugbs5',1.68,3.1,yaw=W);a('bs_pie',3.1,-.72,1.48,E,wl=3);a('bs_stb',2.30,-6.2);on(len(L),0,.70,0,'bs_pea');c('bs_hlg',1.65,5.72,C0);c('bs_gs3',1.65,-.80,C0);c('bs_cei',1.65,-5.6,C0);a('bs_clk',1.2,2.1,1.35,W,wl=1);a('s_garf',3.0,-5.9) if 0 else None
m=a('bs_man',-2.91,4.20,yaw=W);on(m,0,1.135,.05,'bs_clm');[on(m,s*.55,1.135,.05,'bs_vas') for s in(-1,1)]
a('rugbs',-1.05,4.20,yaw=W);t=a('bs_ctr',-1.0,4.15,yaw=W);on(t,.05,.74,.0,'bs_tea');on(t,-.33,.74,.10,'bs_crd') if 0 else None
a('bs_sof',.70,5.42,yaw=E,t=RD);a('bs_arm',-2.05,5.72,yaw=142,t=RD);a('bs_arm',-2.45,2.52,yaw=48,t=RD);a('bs_chr',.20,2.55 if 0 else 2.75,yaw=-60,t=GN) if 0 else None;k=a('bs_mus',.86,2.62,yaw=E);on(k,0,1.04,0,'bs_dom');a('bs_flo',-2.80,6.20) if 0 else a('bs_flo',-2.78,3.10) if 0 else a('bs_flo',-2.82,6.20)
[a('swagc',(p+q)/2,6.5,1.89,D,t='#7a2f3a',wl=2) for p,q in brown.FW];c('bs_gas',-1.01,4.20,C0);a('bs_brg',1.08,2.62,1.75,E,wl=3) if 0 else a('bs_brg',1.08,5.42,1.55,E,wl=3)
t=a('bs_dtb',-1.0,-.35);a('rugbf4',-1.0,-.35);[a('bs_din',-1.0+x,-.35+q*.82,yaw=N if q<0 else D) for x in(-.62,0,.62) for q in(-1,1)];[a('bs_din',-1.0+q*1.28,-.35,yaw=W if q<0 else E) for q in(-1,1)];on(t,0,.76,0,'bs_chs');on(t,.60,.76,.05,'candle');on(t,-.60,.76,.05,'candle')
b=a('bs_buf',.77,.84,yaw=E);on(b,-.45,.91,.05,'bs_tea');on(b,.45,.91,.05,'bs_prz') if 0 else on(b,.50,.91,.08,'bs_vas');a('bs_ete',-2.35,-2.20);on(len(L),0,.84,0,'teas1') if 0 else None;c('bs_gas',-1.01,-.35,C0);a('bs_ovm',.42,-2.40,1.95,N,wl=0);a('bs_mus',.42,-2.17);on(len(L),0,1.03,0,'pfern')
a('bs_rng',.69,-3.86,yaw=E);on(len(L),-.38,.82,.10,'bs_ket');a('bs_ice',-.02,-2.82,yaw=D);a('bs_sin',-2.79,-5.10,yaw=W);b=a('bs_bs1',-2.79,-4.05,yaw=W);on(b,0,.88,.05,'standm');b=a('bs_bs2',-2.79,-3.10,yaw=W);on(b,-.1,.88,.0,'toast');[a('bs_upr',-3.1,z,1.88,W,wl=1) for z in(-4.05,-3.10)];b=a('bs_bs1',-2.38,-6.18);on(b,.2,.88,0,'bs_prz')
i=a('bs_isl',-1.05,-4.45,yaw=W);on(i,.45,.80,0,'bs_grd');[on(i,-.35,.80,q*.12,'bs_egg') for q in(-1,1)];on(i,.05,.80,0,'bowl') if 0 else None;a('bs_bel',.42,-6.5,2.05,N,wl=0);c('bs_cei',-1.0,-4.5,C0);a('bs_din',.35,-6.05,yaw=-30)
# ---- second floor
FL[0]=U
a('bs_rok',2.45,5.75,yaw=-140,t=GO);a('bs_stb',2.86,6.25) if 0 else None;a('rugbs5',1.62,1.4,yaw=W);c('bs_cei',1.65,5.5,C1);c('bs_cei',1.65,-.6,C1);c('bs_cei',1.62,-5.8,C1);a('bs_stb',2.75,-6.15);on(len(L),0,.70,0,'globew');a('bs_sco',1.2,2.6,1.55,W,wl=1);a('bs_sam',3.1,-.45,1.35,E,wl=3)
a('bs_bed',-1.96,4.40,yaw=W,t=PU);[a('bs_nst',-2.88,4.40+q*1.16,yaw=W) for q in(-1,1)];[on(len(L)-j,0,.74,0,'bs_tbl') for j in(0,2)];a('rugbs',-.75,4.40,yaw=W);a('bs_drs',.79,3.62,yaw=E);a('bs_arm',-.45,5.98,yaw=190,t=PU);[a('swagc',(p+q)/2,6.5,.12,D,t='#5d3f5e',wl=2) for p,q in brown.FW] if 0 else [a('curtv',(p+q)/2+e*.42,6.5,.12,D,t='#5d3f5e',wl=2) for p,q in brown.FW for e in(-1,1)] if 0 else [a('swagc',(p+q)/2,6.5,1.28,D,wl=2) for p,q in brown.FW];c('bs_gs3',-.9,4.40,C1)
a('bs_wdr',-2.76,1.44,yaw=W);a('rackd',-1.35,.97);[a('hatbx',x,.98,.0) for x in(-1.7,-1.1)] if 0 else None;a('bs_ovm',-1.25,2.18,1.45,D,wl=2);a('bs_chr',-1.95,1.78 if 0 else 1.80,yaw=D,t=PU) if 0 else None;a('hatbx',.78,1.96) if 0 else a('hatbx',.80,.98);c('bs_cei',-.9,1.44,C1)
a('bs_tub',-2.67,-.55,yaw=W);a('bs_toi',-1.55,-1.27);a('tp',-1.10,-1.42);a('bs_wst',-.35,-1.30);a('bs_mdc',-.35,-1.6,1.30,N,wl=0);a('bs_wst',-1.05,.28,yaw=D);a('bs_mdc',-1.05,.58,1.30,D,wl=2);a('towbar',1.08,.35,1.3,E,wl=3);a('bmat',-1.9,-.45,yaw=W);c('bs_cei',-1.0,-.5,C1)
m=a('bs_man',.88,-5.05,yaw=E);on(m,0,1.135,.05,'bs_vas');on(m,.52,1.135,.05,'candle');on(m,-.52,1.135,.05,'candle')
for x in(-2.36,-.94):b=a('bs_bks',x,-1.99,yaw=D);[on(b,u,y,0,'booken' if (j+(x>-2))%2 else 'books2') for j,(u,y) in enumerate(((-.3,.42),(.28,.42),(.0,.82),(.32,.82),(-.3,1.20),(.25,1.20),(-.2,1.58),(.3,1.58)))]
a('rugbs',-1.05,-4.35);t=a('bs_lib',-1.05,-4.30,t=GN);on(t,-.45,.775,.05,'bs_stu');on(t,.40,.775,.05,'bs_ste');on(t,.0,.775,-.1,'books2');a('bs_din',-1.05,-4.98);a('bs_din',-1.05,-3.62,yaw=D);d=a('bs_dsk',-2.72,-5.62,yaw=W);a('bs_din',-2.00,-5.62,yaw=E);a('bs_rok',-.25,-5.80,yaw=48,t=RD);a('bs_ete',.50,-1.91,yaw=D);on(len(L),0,.84,0,'bs_dom') if 0 else on(len(L),0,1.18,0,'bs_ste') if 0 else None;c('bs_gas',-1.01,-4.30,C1);a('bs_clk',-3.1,-3.0,1.2,W,wl=1);a('bs_brg',-.0+.0,-6.5,1.5,N,wl=0) if 0 else None
# ---- top floor
FL[0]=V
a('bs_hal',2.84,1.15,yaw=E,t=GN);a('a_moon',3.1,1.15,1.55,E,wl=3) if 0 else a('a_harvest',3.1,-.45,1.30,E,wl=3) if 0 else a('bs_ovm',3.1,-.55,1.45,E,wl=3);c('bs_cei',1.65,1.2,C2);c('bs_cei',1.62,-3.2,C2);a('bs_stb',2.75,-6.15);on(len(L),0,.70,0,'pfern');a('rugbf5',1.62,-3.4,yaw=W)
[a('bs_bd2',-1.98,z,yaw=W,t=tt) for z,tt in((3.42,NA),(5.72,RD))];a('bs_nst',-2.88,4.57,yaw=W);on(len(L),0,.74,0,'bs_tbl');a('rugbf',.15,4.7);a('bs_wdr',2.76,4.75,yaw=E);a('bs_drs',.25,3.02);a('bs_dol',.95,6.02 if 0 else 6.05,yaw=D);a('bs_trn',.35,4.5,.014,20);a('bs_blk',.9,5.0,.014,-20);a('bear',-1.7,5.72,.62,100);a('bs_rok',2.45,6.0 if 0 else 5.95,yaw=-140,t=GO) if 0 else None;a('hoopw',-.55,6.35) if 0 else None;c('bs_gs3',.1,4.6,C2) if 0 else c('bs_cei',-1.0,4.6,C2);c('bs_cei',1.3,4.6,C2)
a('bs_tub',-2.12,1.04);a('bs_toi',-.55,.93);a('tp',-.05,.78);a('bs_wst',-.75,2.30,yaw=D);a('bs_mdc',-.75,2.6,1.30,D,wl=2);a('towbar',-2.1,2.6,1.25,D,wl=2);a('bmat',-1.9,1.80);c('bs_cei',-1.0,1.6,C2)
a('bs_bed',-1.96,-4.75,yaw=W,t=GN);a('bs_nst',-2.88,-5.92,yaw=W);on(len(L),0,.74,0,'bs_stu');a('rugbf',-.75,-4.4,yaw=W);a('bs_wdr',-2.30,.13,yaw=D);a('bs_drs',-.90,.20,yaw=D);d=a('bs_dsk',.69,-3.10,yaw=E);a('bs_din',-.02,-3.10,yaw=W);a('bs_cra',.35,-5.85,yaw=W) if 0 else a('bs_arm',.40,-5.85,yaw=-45,t=GO);c('bs_cei',-1.0,-3.0,C2);a('bs_sam',1.08,-1.75,1.3,E,wl=3) if 0 else a('bs_brg',1.08,-1.75,1.35,E,wl=3)
# ---- outside
FL[0]=0
a('dmat',1.95,7.15);a('bs_boo',2.62,7.45,yaw=0) if 0 else None
a('bs_din',-2.70,-7.95,yaw=W) if 0 else a('bs_gbn',-2.85,-7.75,yaw=W);a('bs_urn',-.62,-8.18)
FL[0]=GL
a('bs_gbn',2.15,-7.02,yaw=D);a('bs_urn',.45,-9.25);a('bs_urn',2.72,-9.20)
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in brown.PLAN['rooms']]
KD={(0,1):'drbst_o',(0,2):'drbst',(0,3):'drbst',(1,19):'drbst',(4,5):'drbst_o',(4,7):'drbst_o',(5,6):'drbstw_o',(6,7):'drbst_o',(4,17):'drbstw',(7,18):'drbst',(8,9):'drbst_o',(8,10):'drbst',(9,10):'drbst_o',(10,11):'drbst_o',(8,11):'drbst',(8,12):'drbst_o',(13,14):'drbst_o',(13,15):'drbst',(13,16):'drbst_o'}
for A,B,lo,hi,h in brown.PLAN['doors']:
    if (A,B) not in KD:continue
    k_=KD[A,B]
    if A in(0,4,8,13) and B<17:A,B=B,A   # hall doors swing into the rooms
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=brown.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r in('parlor','dining','main','lib'):S[r+'.5']=['bandp',None]
for r in('den','hallu','hallt','three','two','dress'):S[r+'.5']=['w_floor1',None]
for r in('hallg','hall'):S[r+'.5']=['estar',None]
for r in('gbath','mbath','tbath'):S[r+'.5']=['hexa',None]
S['kitchen.5']=['check',None] if 0 else ['estar',None];S['mech.5']=['concr',None];S['porch.5']=['brstn',None];S['patio.5']=['bluest',None];S['deck.5']=['cedar',None]
P('hallg','#d9c9a0');P('den','#8d9a78');P('gbath',['majol','#f3efe2']);P('mech','#e4e0d4');P('hall',['lincr','#b08a4a']);P('parlor',['wsunf',None]);P('dining','#7d3a38');P('kitchen',['subway','#f4efe2' if 0 else None]);P('hallu','#d3bf8f');P('main','#8a7a94');P('dress','#d9cdb4');P('mbath',['majol','#dfe8dc']);P('lib','#4f6350');P('hallt','#d3bf8f');P('three','#a9bcc4');P('tbath',['majol','#c9d6e2']);P('two','#c4a878')
for r in('kitchen','dining','den','hall'):S[r+'.4']=['tinp','#f4f1e8']
S['ext.0']=['brstn',None];S['ext.1']=['brick',None];S['ext.2']=['concr','#6d6a66'];S['ext.3']=['brstn','#c9b4a6'];S['ext.4']=['paint','#2f4a3f']
RM=[(q[2:6],q[8]) for q in brown.PLAN['rooms']]
for i,r in enumerate(L):   # ferns stand clear of the walls, stand and all
    if r[1]!='pfern':continue
    p=r[3];(x0,x1,z0,z1),_=min((q for q in RM if q[0][0]-.05<p[0]<q[0][1]+.05 and q[0][2]-.05<p[2]<q[0][3]+.05),key=lambda q:abs(p[1]-1-q[1]));p[0]=min(max(p[0],x0+.37),x1-.37);p[2]=min(max(p[2],z0+.34),z1-.34)
    if L[i-1][1]=='bs_stb':L[i-1][3][0],L[i-1][3][2]=p[0],p[2]
[r.append(1) for r in L if r[1]=='bs_cei']   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_brown.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
