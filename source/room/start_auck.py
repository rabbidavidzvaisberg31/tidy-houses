"""Furnishes the New Zealand villa -> site/start_auck.json"""
from startlib import *
H=House('auck');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};M=H.M;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(rows):
    k=top();[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def lamp(k,y,x=0,z=0,yaw=0):on(k,x,y,z,'nz_lmp',yaw);lit()
def L(r,x,z,i,t=None):c(I[r],x,z,i,t=t);lit()
def WL(r,s,u,y,i='nz_sco',t=None):w(I[r],s,u,y,i,t);lit()
CR,SG,BL,RD,GN='#f2ead6','#b7cfba','#8fb0bd','#7a3b3a','#4f6b58'
for k,t in dict(hall=['wregal','#b9c2a6'],parlor=['wdamask','#a9b79a'],bay=['wdamask','#a9b79a'],dining=['smooth','#7f9184'],main=['wdamask','#a9bcc4'],two=['wvine',None],kitchen=['beadb','#efe8d4'],bath=['beadb','#dfe9e6'],sun=['beadb','#f0ecdf'],wc=['beadb','#dce6dc'],three=['beadb','#b9d0d8'],wash=['beadb','#e4e0d4']).items():H.paint(k,t)
W0=['widep','#9a7f66'];TL=['square','#d9d2c2']
FL={k:W0 for k in 'hall parlor bay dining kitchen main two sun three'.split()};FL.update(bath=['encau',None],wc=TL,wash=['concr',None])
for k in('ver','deck'):FL[k]=['widep','#a9a196'];H.S[k+'.4']=['paint','#eef0ea']
for k,v in FL.items():H.S[k+'.5']=v
H.ceil('hall parlor bay dining main two kitchen bath sun wc three wash',['paint','#f4f1e8'])
H.S.update({'ext.0':['clap','#e9e3cf'],'ext.1':['clap','#e9e3cf'],'ext.2':['corrug','#8f4a3d'],'ext.3':['brick',None],'ext.4':['paint','#f8f5ec'],'ext.6':['concr',None]})
# ---- hall
L('hall',0,3.3,'nz_pen');L('hall',0,-.75,'nz_pen');L('hall',0,-4.3,'nz_pen');a('nz_hal',.72,.90,yaw=E);a('umbst',.70,4.55);a('booklow',-.71,-2.20,yaw=W,t='#6a3c28');K=top();on(K,-.42,.76,0,'globew');lamp(K,.76,.45,-.02);w(I['hall'],1,-2.20,1.85,'nz_prt');w(I['hall'],1,.75,1.8,'a_shore');w(I['hall'],3,-2.1,1.8,'a_bridge');w(I['hall'],1,4.3,1.8,'mirr');[a('rugw5',0,z,yaw=90,t='#8a4a42') for z in(3.1,-2.2)]
# ---- front parlor and the bay window
L('parlor',-3.47,4.35,'nz_chd');k=a('nz_fir',-3.47,2.325);on(k,0,1.20,.08,'gr_shc');on(k,-.55,1.20,.06,'hn_vas') if 0 else None;a('nz_set',-5.50,4.40,yaw=W,t=GN);a('nz_arm',-5.10,2.80,yaw=55,t='#b08a4a');a('nz_arm',-1.62,4.25,yaw=E,t='#b08a4a');a('piano',-1.38,5.78,yaw=E);a('nz_stl',-2.05,5.78,yaw=90);w(I['parlor'],3,5.78,2.0,'a_violin');k=a('nz_occ',-4.40,4.40);on(k,-.02,.70,0,'nz_tea',40);a('rugw',-3.45,4.25,t='#b9a27a');a('nz_flo',-5.50,5.75);lit();w(I['parlor'],1,2.95,1.95,'a_peony');WL('parlor',0,-5.05,2.0);WL('parlor',0,-1.90,2.0);w(I['parlor'],3,4.05,1.95,'a_winter')
L('bay',-3.47,7.36,'nz_cei');a('nz_arm',-2.72,7.28,yaw=D,t=GN);k=a('nz_occ',-3.55,7.35);on(k,0,.70,0,'mherb');a('ferns',-4.35,7.32)
# ---- dining room and library
L('dining',-3.60,-.05,'nz_chd');k=a('nz_fir',-3.47,1.735,yaw=D,t='#e9c79a' if 0 else None);on(k,-.05,1.20,.08,'hourg');on(k,.30,1.20,.08,'jarl') if 0 else None
k=a('nz_tab',-3.60,-.05);on(k,0,.75,0,'nz_cak');on(k,.58,.75,.05,'nz_scn',20);on(k,-.60,.75,0,'hn_vas');[a('nz_cha',-3.60+x,-.05+s*.72,yaw=0 if s<0 else D) for s in(-1,1) for x in(-.62,0,.62)];a('nz_cha',-4.92,-.05,yaw=W)
DK='#6a3c28';k=a('nz_sid',-3.35,-1.62);on(k,-.55,.94,.05,'nz_tin');lamp(k,.94,.52,.0);a('gr_bkc',-5.18,-1.70,t=DK);a('gr_bkc',-5.20,1.765,yaw=D,t=DK);a('gr_bkc',-2.06,1.765,yaw=D,t=DK);a('gr_bkc',-1.235,.93,yaw=E,t=DK);WL('dining',0,-4.35,2.05);WL('dining',2,-4.44,2.35) if 0 else None;WL('dining',3,-1.45,2.0);w(I['dining'],1,.05,1.9,'a_strawb')
# ---- kitchen
r=I['kitchen'];[L('kitchen',x,z,'nz_cei') for x,z in((-4.55,-4.2),(-2.2,-4.2))];a('nz_rng',-4.0,-2.40,yaw=D,t=CR);k=top();on(k,-.45,1.46,-.02,'caniset') ;on(k,.50,1.46,0,'hn_vas')
a('nz_snk',-5.60,-4.85,yaw=W,t=SG);a('nz_kit',-5.60,-3.95,yaw=W,t=SG);on(top(),0,.90,0,'nz_jar',90);a('nz_kit',-5.60,-3.05,yaw=W,t=SG);on(top(),.0,.90,0,'mherb');a('nz_kit',-5.45,-5.70,t=SG);on(top(),.08,.90,.02,'nz_tin');a('tb_stv',-4.69,-5.67,t='#ece4d0');w(r,0,-4.69,2.05,'hd_can');a('nz_kit',-3.92,-5.70,t=SG);on(top(),0,.90,.02,'nz_scn',90);a('fridge',-3.00,-5.60)
k=a('nz_ktb',-3.45,-4.12,t=SG);on(k,-.25,.76,0,'nz_tea',20);on(k,.45,.76,.05,'booken',15);a('nz_cha',-4.38,-4.12,yaw=W);a('nz_cha',-2.52,-4.12,yaw=E);a('nz_cha',-3.45,-3.58,yaw=D)
a('nz_drs',-1.31,-5.20,yaw=E,t=SG);fill([(-.42,.90,0,'nz_jar'),(.35,.90,.02,'nz_tin'),(-.5,1.25,-.12,'jarl'),(-.34,1.25,-.12,'jarl'),(-.1,1.25,-.12,'jarp'),(.05,1.25,-.12,'jarc'),(.2,1.25,-.12,'jarr'),(.45,1.25,-.12,'jarl'),(-.45,1.57,-.12,'jarr'),(-.3,1.57,-.12,'jarp'),(.1,1.57,-.12,'jarl'),(.3,1.57,-.12,'jarl'),(.5,1.57,-.12,'jarc')]);a('nz_saf',-1.30,-3.05,yaw=E,t=SG);on(top(),0,1.12,0,'basket');w(r,3,-3.05,2.0,'clock')
# ---- bedrooms
L('main',3.45,2.95,'nz_chd');a('nz_fi2',3.40,1.125,t=CR);on(top(),-.25,1.08,.05,'photof');on(top()-1,.22,1.08,.05,'hn_vas');a('nz_bed',4.78,2.95,yaw=E);[lamp(a('nz_nst',5.68,2.95+s*1.13,yaw=E),.68) for s in(-1,1)];a('nz_war',1.395,1.69,yaw=W);a('nz_dch',1.315,4.22,yaw=W);on(top(),.0,.80,.08,'photof');a('nz_box',3.36,2.95,yaw=W);a('nz_arm',4.10,4.46,yaw=195,t='#3f5870');a('rugw',4.2,2.95,t='#a9b7b4');w(I['main'],0,1.75,1.9,'a_roses') ;w(I['main'],0,4.75,1.9,'a_moon');WL('main',1,3.64,2.05);WL('main',1,4.90,2.05) if 0 else None;a('nz_cha',2.05,4.25,yaw=E)
L('bath',3.3,-.27,'nz_cei');a('ps_tub',5.42,-.27,yaw=90);a('toilet',4.35,-.95);a('ct_shwr',1.50,-.86) if 0 else a('ct_shwr',2.62,-.87);a('ps_van',2.55,.45,yaw=D);w(I['bath'],2,2.55,1.75,'mirr');a('bmat',4.55,-.15,yaw=90) if 0 else a('bmat',4.62,.10,yaw=90);w(I['bath'],2,3.75,1.3,'towbar');WL('bath',2,1.95,2.0);WL('bath',2,3.15,2.0);a('nz_stl',4.45,.56,yaw=D);a('ferns',1.72,.1) if 0 else None;w(I['bath'],0,3.55,1.7,'a_lilies')
L('two',3.45,-3.9,'nz_pen');a('nz_bed',3.72,-2.56,yaw=D,t=BL);[lamp(a('nz_nst',3.72+s*1.13,-1.66,yaw=D),.68) for s in(-1,1)];a('nz_war',1.395,-2.30,yaw=W);k=a('nz_dsk',2.45,-5.66);lamp(k,.76,.45,.05);on(k,-.15,.76,.05,'booken',10);on(k,.2,.97,-.2,'hourg') if 0 else None;a('nz_cha',2.45,-5.02,yaw=D);a('booklow',1.25,-5.15,yaw=W,t=DK);on(top(),.4,.76,0,'photof');on(top()-1,-.4,.76,0,'nz_fox');a('nz_arm',5.42,-4.62,yaw=E,t=RD);a('rugrm',3.6,-4.05);w(I['two'],0,2.45,1.95,'a_ferry');w(I['two'],1,-5.15,1.8,'a_starsx' if 0 else 'a_stars')
L('three',4.45,-7.3,'nz_cei',BL);a('bunk',3.62,-8.01,t='#c79a66');k=a('nz_dsk',5.56,-7.62,yaw=E);lamp(k,.76,-.42,.05);on(k,.15,.76,.05,'booken',10);a('nz_cha',5.16,-7.62,yaw=W);a('nz_nst',5.62,-8.75,yaw=E);on(top(),0,.68,0,'globew');a('toych',4.76,-8.85);on(top(),0,.46,0,'bear');a('booktall',3.47,-6.31,yaw=D,t='#8fb0bd' if 0 else DK);a('rugr2',4.45,-7.4,t='#d9a25a');w(I['three'],0,5.0,1.75,'a_lion');w(I['three'],1,-6.55,1.55,'a_bubble')
# ---- sunroom
[L('sun',x,-7.62,'nz_cei') for x in(-4.3,-.9)];a('nz_set',-4.35,-6.53,yaw=D,t='#cfc6b4');a('nz_arm',-5.42,-8.05,yaw=70,t='#b08a4a');k=a('nz_occ',-4.35,-7.50);on(k,0,.70,0,'nz_fox');a('rugrg',-4.3,-7.5) ;a('treadl',-3.10,-8.80);a('nz_cha',-3.10,-8.12,yaw=D);a('dr_frm',-4.10,-8.78);a('ferns',-5.28,-6.72) if 0 else None;a('nz_gum',-.72,-8.88,t='#3a3d3c');a('nz_gum',-.36,-8.9,t='#d9a62e');w(I['sun'],2,-1.05,1.55,'hooks');a('nz_cri',-1.05,-6.34) if 0 else None;w(I['sun'],2,-3.22,1.62,'nz_shl',CR);K=top();on(K,-.32,.112,.10,'jarc');on(K,-.14,.112,.10,'photof');on(K,.12,.112,.10,'jarl');on(K,.34,.112,.10,'jarr');a('spinw',-5.35,-6.75 if 0 else -6.72,yaw=120) if 0 else None;a('nz_flo',-5.60,-6.62);lit()
L('wc',1.95,-7.6,'nz_cei');a('toilet',1.62,-8.74);a('psink',2.60,-7.62,yaw=E);w(I['wc'],3,-7.62,1.6,'mirr');a('ct_shwr',2.42,-6.57,yaw=D);a('bmat',2.0,-7.62,yaw=90);w(I['wc'],1,-8.55,1.3,'towbar');a('basket',1.28,-6.4)
# ---- washhouse
r=I['wash'];a('nz_cei',4.42,-10.35,y=2.158);lit();a('nz_cop',5.40,-9.74,yaw=E);a('nz_tub',4.38,-11.57);a('washer',3.38,-11.57);on(top(),0,.85,0,'deterg');a('wheat2',5.58,-11.60);a('steelsh',3.62,-9.51,yaw=D);fill([(-.28,.13,0,'pcrate'),(.27,.13,0,'pcrate2'),(-.28,.64,0,'nz_jar',90),(.22,.64,0,'nz_jar',90),(-.2,1.15,0,'toolb'),(.3,1.15,0,'cansv'),(0,1.65,0,'pcrate2')]);w(I['sun'],3,-8.72,1.5,'epanl');w(r,0,3.45,1.55,'towbar') if 0 else None
# ---- verandah and back porch
[WL('ver',0,x,2.05,'nz_owl',CR) for x in(1.02,5.45)];a('nz_ver',3.52,5.52,t=GN);a('potcl',1.35,5.42);a('mherb',5.5,5.45) if 0 else a('nz_stl',5.05,5.45);on(top(),0,.28,0,'mherb');a('bmat',0,5.5)
WL('deck',2,-.72,1.95,'nz_owl',CR);WL('deck',3,-9.65,1.90,'nz_owl',CR) ;a('nz_ver',-4.35,-9.66,yaw=D,t=CR);a('firwd',1.55,-9.55,yaw=D);a('nz_gum',-.55,-9.45,yaw=D,t=GN);a('potcl',-5.5,-11.0);a('potcl',2.5,-11.05)
H.doors(('drfou' if 0 else 'drwfou','#c79a66'),('drwsta' if 0 else 'drpgl','#f4f1e8'),('drwfou','#efe9da'),extra={})
H.save()
