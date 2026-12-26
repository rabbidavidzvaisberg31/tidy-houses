"""Furnishes the 1927 Tudor cottage -> site/start_tudor.json (things then settle onto whatever is under them)"""
import json,math,tudor
L=[];S={};FL=[0]
N,W,D,E=0,90,180,-90;U,H1,H2=tudor.U,tudor.H1,tudor.U+tudor.H2
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,ab=False):
    y+=0 if ab else FL[0];r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t,ab=True)
def c(id,x,z,y,yaw=0,t=None):return a(id,x,z,y,yaw,t,ab=True)
RED,GRN,GLD,BLU,CRM,PLM='#7a2b2b','#2f4a37','#a9803f','#33476a','#efe6cf','#5a3550'
# ---- front entry and stair hall
a('tu_umb',1.10,4.66);a('tu_hal',1.34,4.18,1.62,E,wl=3);c('tu_cei',.02,4.2,2.25)
a('tu_clk',-1.12,-.45,yaw=W);a('tu_stl',-1.01,-2.15,yaw=W,t=RED);h=a('tu_che',-1.02,2.58,yaw=W);on(h,-.36,.60,-.02,'tu_can');on(h,.30,.60,0,'tu_dog',yaw=-90);a('tu_plt',-1.30,2.58,2.12,W,wl=1);c('tu_cei',-.42,-2.9,H1);c('tu_cei',-.42,2.45,H1);a('rugtp5',-.38,.90,yaw=W);c('tu_lan',.97,-.55,H2)
# ---- living room: around the hearth, and a corner for books and chess
f=a('tu_fir',-2.78,3.04,yaw=D);on(f,-.62,1.28,-.10,'tu_can');on(f,.60,1.28,-.10,'tu_pew');on(f,.70,.06,.22,'tu_bel');a('tu_too',-1.62,3.12);a('tu_bsk',-4.00,2.95,yaw=D)
a('rugtu',-3.35,.95);s=a('tu_sof',-3.55,-.38,t=RED);t=a('tu_cof',-3.30,.98);on(t,.02,.455,.0,'tu_tea');on(t,-.42,.455,.02,'books2');a('tu_wng',-4.98,1.92,yaw=62,t='#6e3b22');a('tu_flo',-5.55,2.62);n=a('tu_sid',-2.02,-.42);on(n,0,.65,0,'tu_tbl')
a('tu_grm',-6.62,3.02,yaw=W);a('tu_trk',-6.70,-.55,yaw=W,t='#6e3b22');a('tu_tap',-7.0,-.55,1.62,W,wl=1);b=a('tu_che',-2.75,-3.70);on(b,.0,.60,0,'tu_bok')
a('tu_bks',-1.65,-3.36,yaw=E);a('tu_bks',-1.65,-2.17,yaw=E);t=a('tu_sid',-3.35,-2.35);on(t,0,.65,0,'tu_chs');a('tu_arm',-4.02,-2.35,yaw=W,t='#33473a');a('tu_arm',-2.68,-2.35,yaw=E,t='#33473a');a('tu_sco',-3.85,-4.0,1.62,N,wl=0);c('tu_chd',-3.30,.95,H1-.10);c('tu_cei',-3.35,-2.35,H1-.10);a('pfern',-6.62,-3.62);a('tu_sco',-7.0,.72,1.55,W,wl=1) if 0 else None
# ---- dining room
T=4.35;t=a('tu_ref',T,3.12);[a('tu_cha',T+q*.62,2.40,yaw=N,t='#7d2f2a') for q in(-1,1)];a('tu_bnc',T,3.86);a('tu_arm',2.88,3.12,yaw=W,t='#7d2f2a');a('tu_arm',5.82,3.12,yaw=E,t='#7d2f2a');on(t,0,.78,0,'tu_rst');on(t,-.55,.78,.05,'tu_can');on(t,.62,.78,-.05,'tu_pew');b=a('tu_crt',5.72,1.18);on(b,0,1.51,0,'tu_can');s_=a('tu_sid',2.10,1.25);on(s_,0,.65,0,'tu_rad',yaw=25);a('tu_plt',2.45,.90,1.95,N,wl=0);a('tu_tp2',1.62,4.22,1.86,W,wl=1);a('pfern',2.06,4.78);a('rugtp',T,3.10);c('tu_chd',4.31,3.12,H1-.18);a('tu_sco',7.0,4.55,1.65,E,wl=3);a('tu_sco',7.0,1.55,1.65,E,wl=3)
# ---- kitchen
K=CRM;b=a('tu_bas',3.60,-3.68,t=K);on(b,-.1,.91,0,'toast');a('tu_eng',4.62,-3.69,t=K);a('tu_hod',4.46,-4.0,2.02,N,wl=0);a('tu_upr',3.58,-4.0,1.82,N,wl=0,t=K)
b=a('tu_bs2',6.68,-3.06,yaw=E,t=K);on(b,-.05,.91,0,'tu_scn');a('tu_snk',6.71,-2.00,yaw=E,t=K);b=a('tu_bas',6.68,-.93,yaw=E,t=K);on(b,.1,.91,0,'bread');a('tu_frg',6.55,.42,yaw=D,t=K);a('tu_wel',5.08,.50,yaw=D)
t=a('tu_isl',4.65,-1.70);on(t,-.38,.91,0,'tu_pie');on(t,.30,.91,.05,'basket') if 0 else None;c('tu_ch2',4.65,-1.70,H1);t=a('tu_gat',2.52,-.75);on(t,0,.75,0,'tu_tea');a('tu_cha',2.52,-1.42,yaw=N,t='#33473a');a('tu_cha',2.52,-.08,yaw=D,t='#33473a');c('tu_cei',2.52,-.75,H1)
# ---- laundry and washroom, furnace room
a('washer',3.76,-4.75,yaw=E);a('dryer',3.76,-5.40,yaw=E);a('hamper',3.70,-6.20,yaw=E);a('tu_toi',1.91,-6.05,yaw=W);a('tu_van',1.90,-5.10,yaw=W);a('tu_mdc',1.62,-5.10,1.62,W,wl=1);c('tu_cei',2.75,-5.35,2.6)
a('furn',4.72,-6.18);a('wheat2',6.60,-6.25);a('epanl',4.20,-4.75,1.45,W,wl=1);a('firwd',6.55,-4.55,yaw=E) if 0 else a('tu_bsk',6.60,-4.55,yaw=E);c('tu_cei',5.75,-5.30,2.6)
# ---- upstairs hall
FL[0]=U
a('tu_bks',-1.07,-1.10,yaw=W);h=a('tu_che',.12,-3.70);on(h,.25,.60,0,'books2');d=a('tu_dsk',-.52,3.00,yaw=D);a('tu_cha',-.52,2.38,yaw=N,t='#a5733f');a('rugtp5',-.45,.10,yaw=W);c('tu_cei',-.42,-2.9,H2);c('tu_cei',-.42,2.0,H2);a('tu_sco',1.50,-1.9,1.60,E,wl=3) if 0 else None
# ---- main bedroom, bath and dressing room
a('tu_bed',-4.98,.50,t=GRN);[on(a('tu_nst',x,-.36),0,.67,0,k,t=None) for x,k in((-6.18,'tu_tbl'),(-3.78,'tu_tbl'))];a('tu_trk',-4.98,1.90,t='#6e3b22');a('rugtu',-4.70,1.30);a('tu_drs',-2.62,3.10,yaw=D);a('tu_mir',-2.62,3.40,1.62,D,wl=2);on(len(L)-1,.32,.97,0,'tu_can');a('tu_wng',-6.45,2.82,yaw=140,t='#33473a');c('tu_cei',-3.55,1.40,H2-.16)
a('tu_tub',-5.60,-3.59);a('tu_van',-4.95,-1.00,yaw=D);a('tu_mdc',-4.95,-.72,1.62,D,wl=2);a('tu_toi',-6.71,-1.30,yaw=W);a('bmat',-5.40,-2.85);c('tu_cei',-5.5,-2.3,H2);a('ferns',-6.6,-3.6) if 0 else None
a('tu_war',-1.75,-1.52,yaw=E);a('tu_drs',-3.69,-1.38,yaw=W);a('tu_mir',-3.98,-1.38,1.62,W,wl=1);b=a('tu_che',-2.70,-3.70);on(b,.2,.60,0,'books2') if 0 else None;c('tu_cei',-2.7,-2.4,H2);a('hamper',-3.70,-3.65,yaw=W)
# ---- the bedroom under the front gable, its closet, the shared bath
[a('tu_bd2',x,2.25,t=BLU) for x in(3.42,4.98)];n=a('tu_nst',4.20,1.43);on(n,0,.67,0,'tu_tbl');a('rugtp',4.20,3.72);b=a('tu_che',4.30,4.96,yaw=D);on(b,.30,.60,0,'bear');on(b,-.22,.60,0,'tu_dog');a('tu_bks',1.86,4.36,yaw=W);a('tu_wng',6.42,4.62,yaw=218,t='#a5733f');a('tu_stu',6.66,3.20,yaw=E);on(len(L),0,.47,0,'books2');c('tu_cei',4.2,3.35,H2);a('tu_hrn',4.20,1.20,1.75,N,wl=0)
a('tu_war',2.31,-.45);a('hamper',1.92,.72 if 0 else .30,yaw=W) if 0 else None;c('tu_cei',2.31,.35,H2)
a('tu_tub',3.53,.15,yaw=W);a('tu_toi',4.55,-.49);a('tu_van',4.80,.80,yaw=D);a('tu_mdc',4.80,1.08,1.62,D,wl=2);a('bmat',4.20 if 0 else 5.75,.15,yaw=W);c('tu_cei',5.1,.15,H2)
# ---- back bedroom
a('tu_bd2',2.45,-1.95,yaw=D,t=PLM);n=a('tu_nst',3.28,-1.13,yaw=D);on(n,0,.67,0,'tu_tbl');a('tu_drs',4.45,-1.19,yaw=D);a('tu_mir',4.45,-.90,1.62,D,wl=2);on(len(L)-1,-.30,.97,0,'tu_can');a('tu_wng',6.38,-3.38,yaw=-48,t='#7d2f2a');n=a('tu_sid',5.55,-3.62);on(n,0,.65,0,'tu_tbl');a('rugtu2',4.45,-2.60);a('tu_che',3.95,-3.70);c('tu_cei',4.3,-2.45,H2)
# ---- front step and terrace
FL[0]=0
a('tu_urn',-1.02,5.98);a('tu_urn',1.06,5.98)
t=a('tu_gat',-4.95,-5.90);on(t,0,.75,0,'tu_tea');a('tu_arm',-5.95,-5.90,yaw=W,t='#6e3b22');a('tu_arm',-3.95,-5.90,yaw=E,t='#6e3b22');a('tu_gbn',-2.72,-4.45,yaw=D);a('tu_urn',.95,-4.55);a('pfern',-6.62,-4.60)
H9={0:0,1:90,2:180,3:-90};Rm=[q[2:6] for q in tudor.PLAN['rooms']]
KD={(1,4):'drtud_o',(3,4):'drtug',(4,5):'drtud',(4,6):'drtud',(2,16):'drtugw_o',(1,16):'drtug',(0,15):'drtud',(7,8):'drtud_o',(7,10):'drtud',(8,10):'drtud',(9,10):'drtud',(7,11):'drtud_o',(7,14):'drtud_o',(11,12):'drtud',(11,13):'drtud',(13,14):'drtud'}
SW={(1,4),(4,5),(4,6),(2,16),(7,8),(7,10),(7,11),(7,14),(13,14)}   # these swing into the second room
for A,B,lo,hi,h in tudor.PLAN['doors']:
    if (A,B) not in KD:continue
    k_=KD[A,B]
    if (A,B) in SW:A,B=B,A
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=tudor.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];q=(lo+hi)/2;a(k_,*((q,at) if w in(0,2) else (at,q)),y,H9[w],wl=w,ab=True)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
PLA='#efe6d2'
for r in('hall','living','dining','landing','main','dress','two','three','closet2'):S[r+'.5']=['w_floor3',None]
S['entry.5']=['flagt',None];S['kitchen.5']=['terra',None];S['wash.5']=S['mbath.5']=S['bathu.5']=['bwpenny',None];S['mech.5']=['concr',None]
S['porch.5']=S['terrace.5']=['flagt',None]
P('entry',PLA);P('hall',PLA);P('landing',PLA);P('living',['linfo',None]);P('dining',['briar',None]);P('kitchen',['subway',None]);P('wash',['subway',None]);P('mech','#e9e6df');P('main',['wdamask',None]);P('dress',PLA);P('mbath',['subway',None]);P('two',['briar','#c6d2dc']);P('closet2',PLA);P('bathu',['subway',None]);P('three',['wvine',None])
for r in('entry','hall','living','dining','kitchen','wash','mech','landing','main','mbath','dress','two','closet2','bathu','three'):S[r+'.4']=['paint','#f6f1e6']
S['ext.0']=['clink',None];S['ext.1']=['stucco','#efe6d2'];S['ext.2']=['slatv',None];S['ext.3']=['fstone',None];S['ext.4']=['paint','#3b2a20']
[r.append(1) for r in L if r[1] in('tu_cei','tu_lan','tu_fir','tu_chd')]   # lit where little daylight comes, and the hearth
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_tudor.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
