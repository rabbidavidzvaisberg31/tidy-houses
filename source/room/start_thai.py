"""Furnishes the Thai teak house -> site/start_thai.json"""
from startlib import *
H=House('thai');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
GY=-2.75;V,T=-.17,-.34;BL,RD,GD,GN,PL='#5f8fa0','#c96a55','#d9b04a','#7f9f6a','#a87a9a'
TEAK=['panel','#a8683c'];IN_=('main','living','kitchen','three','two')
for q in IN_:H.paint(q,['w_oak','#a98a70']);H.S[q+'.5']=['widep','#a17a5c']
for q in('bath','bathb'):H.paint(q,['zellige','#a9c4b4']);H.S[q+'.5']=['hexa','#dfe3da']
H.ceil(' '.join(IN_+('bath','bathb')),['shiplap','#b39577'])
H.paint('mech',['cement','#cfc9bd']);H.ceil('mech',['shiplap','#8a5a38']);H.S['mech.5']=['polconc','#b3afa6']
for q in('ver','verb','sala'):H.S[q+'.5']=['widep','#8c684e']
for q in('chan','jar'):H.S[q+'.5']=['silverd','#a99884']
for q in('under','undw'):H.S[q+'.5']=['polconc','#b0aba0']
H.S.update({'ext.0':['smooth','#9a6d4f'],'ext.1':['concr','#b9b5aa'],'ext.2':['rtile','#b5573a'],'ext.3':['concr',None],'ext.4':['smooth','#9a6d4f'],'ext.6':['concr',None]})
def beam(r,x,z,id='ta_lmp',y=2.965):a(id,x,z,y,ab=True);lit()   # a lamp hung from a tie beam
def side(x,z,yaw=N):k=a('ta_sid',x,z,yaw=yaw);on(k,0,.46,0,'ta_tab');lit();return k
# ---- main bedroom
r=I['main'];a('ta_bed',-2.40,-6.28);side(-3.50,-7.13);k=side(-1.30,-7.13);a('ta_war',-.43,-5.45,yaw=E);a('ta_vty',-4.66,-5.05,yaw=W);a('ta_tri',-4.02,-5.05,yaw=90,t=RD);a('ta_chs',-.98,-4.08,yaw=D);on(top(),0,.45,0,'ta_bsk');a('ta_ree',-2.40,-4.62)
w(r,3,-4.40,1.55,'a_wave') if 0 else w(r,2,-3.50,1.6,'photof') if 0 else None;beam(r,-3.287,-5.05);beam(r,-1.673,-5.05)
# ---- books and music
r=I['living'];[a('booktall',.27,z,yaw=W,t='#7a4a2c') for z in(-6.85,-5.925,-5.0)];a('ta_sof',2.42,-6.93,t=GN);a('ta_ree',2.42,-5.55);k=a('ta_low',2.42,-5.60);on(k,-.28,.345,.02,'ta_mak');on(k,.28,.345,0,'ta_cel')
a('ta_arm',4.44,-5.15,yaw=E,t=GD);a('ta_tri',1.10,-5.45,yaw=-90,t=BL);a('ta_khi',4.20,-4.16,yaw=D);a('ta_flo',.52,-4.16);lit();w(r,3,-4.85,1.45,'ta_sil') if 0 else None;k=side(4.60,-5.88);beam(r,1.673,-5.05);beam(r,3.287,-5.05)
# ---- kitchen
r=I['kitchen'];a('ta_snk',-8.15,-4.32,yaw=W);on(top(),0,.90,.50,'soap') if 0 else None;a('ta_stv',-8.15,-3.30,yaw=W);w(r,1,-3.30,2.36,'hd_can',t='#c9a070');a('ta_kit',-8.15,-2.43,yaw=W);on(top(),0,.90,0,'ta_mor',90);a('ta_kit',-7.36,-4.66);on(top(),-.18,.90,0,'ta_ste');on(top(),.24,.90,.02,'ta_pin');a('ta_kit',-6.45,-4.66);on(top(),0,.90,0,'ta_fru')
a('fridge',-5.52,-4.53);a('ta_cup',-5.35,-3.68,yaw=E);a('ta_rab',-5.62,-1.98,yaw=D);w(r,0,-6.9,1.62,'ta_hat') if 0 else None
for x in(-7.5,-6.05):beam(r,x,-3.35,'ta_sml',2.665)
for x in(-7.45,-6.25):w(r,0,x,1.80,'ta_wal');lit()
# ---- bathrooms
r=I['bath'];a('ct_shwr',-8.05,-6.95);a('toilet',-7.25,-7.03);a('tub',-7.60,-5.63);k=a('psink',-5.95,-5.41,yaw=D);w(r,2,-5.95,1.60,'th_mir');a('bmat',-6.15,-5.95);w(r,0,-5.95,1.35,'towbar');a('ta_bsk',-5.60,-7.18);beam(r,-6.1,-6.26,'ta_sml',2.665);beam(r,-7.5,-6.26,'ta_sml',2.665)
r=I['bathb'];a('toilet',6.20,-7.03);a('psink',7.12,-7.12);w(r,0,7.12,1.60,'th_mir') if 0 else None;a('ct_shwr',8.05,-6.95);w(r,2,6.1,1.35,'towbar');a('bmat',7.1,-6.55);beam(r,6.77,-6.45,'ta_sml',2.665)
# ---- the kites bedroom
r=I['three'];a('ta_be1',5.66,-4.26);a('ta_be1',7.90,-2.82,yaw=D);side(6.47,-5.13);side(7.08,-1.98,D) if 0 else None;k=a('ta_dsk',6.55,-2.03,yaw=D);on(k,-.12,.75,.02,'ta_kmk',180);on(k,.45,.75,-.10,'ta_tab');lit();a('ta_chr',6.55,-2.62,t=BL);w(r,1,-4.30,1.95,'ta_kt1');w(r,3,-3.55,1.55,'ta_kt2',t='#8fc0a0');a('ta_chs',8.20,-4.55,yaw=E) if 0 else a('toych',8.18,-4.45,yaw=E)
beam(r,6.1,-4.153,'ta_sml',2.665);beam(r,7.4,-2.927,'ta_sml',2.665)
# ---- the orchid bedroom
r=I['two'];a('ta_bed',6.77,1.32);side(5.68,.47);side(7.86,.47);a('ta_war',5.41,3.80,yaw=W);k=a('ta_bnc',7.10,4.30,yaw=D);on(k,.35,.45,0,'porch');on(k,-.38,.45,0,'ta_bsk');a('ta_vty',8.26,2.45,yaw=E);a('ta_tri',7.70,2.70,yaw=-90,t=PL);a('ta_ree',6.75,3.20) if 0 else None
beam(r,6.1,3.133,'ta_sml',2.665);beam(r,7.4,1.667,'ta_sml',2.665)
# ---- veranda, terrace, pavilion
H.y=V;r=I['ver'];k=a('ta_day',-.20,-3.02);on(k,-.55,.385,-.05,'ta_tri',t=BL);on(k,.55,.385,-.05,'ta_tri',t=GD);on(k,0,.385,.05,'ta_cel');a('hn_rck',-3.55,-3.50);w(r,0,-3.55,1.62,'ta_hat') if 0 else None;[c(r,x,-2.55,'ta_sml') for x in(-3.3,-.2,3.0)];a('ta_orc',-4.25,-1.98,y=2.00) if 0 else None
r=I['verb'];a('ta_arm',4.42,-.62,yaw=E,t=RD);a('ta_arm',4.42,.98,yaw=E,t=RD);k=a('ta_sid',4.60,.18,yaw=E);on(k,0,.46,0,'kettle') if 0 else None;a('ta_mat',4.45,3.80) if 0 else None;a('ta_khr',4.1,3.75) if 0 else a('wr_orc',4.20,4.05);[w(r,3,z,1.95,'ta_wal') or lit() for z in(1.55,3.30)]
r=I['sala'];k=a('ta_din',-6.57,2.5,yaw=90);on(k,-.25,.75,0,'ta_cur',0);on(k,.50,.75,0,'ta_fru');[a('ta_bnc',-6.57+s*.72,2.5,yaw=90) for s in(-1,1)];[a('ta_chr',-6.57,2.5+s*1.22,yaw=N if s<0 else D,t=GN) for s in(-1,1)];a('ta_orc',-8.05,1.15,2.14,ab=True);a('ta_mat',-5.25,1.55,yaw=0,t=BL) if 0 else None;a('ta_sml',-6.57,2.5,2.16,ab=True);lit()
H.y=T;r=I['jar'];a('ta_jar',-8.10,-1.14);a('ta_jar',-8.10,-.42);a('ta_her',-5.62,-1.28);w(r,0,-5.95,1.72,'ta_wal');lit();w(r,0,-7.95,1.72,'ta_wal');lit()
r=I['chan'];a('wr_lot',-3.80,3.90);a('ppalm',2.15,3.90);a('pmonst',-3.75,-.90) if 0 else None
# ---- the shady floor below
H.y=GY;r=I['under'];a('ta_boa',1.35,-6.48);a('ta_trp',4.05,-6.55);a('ta_khr',-1.20,-4.70);on(top(),.55,.47,0,'ta_tri',90,t=RD);a('on_ham',3.65,-3.9,yaw=90);a('bikea',-4.25,-2.75,yaw=0);a('bikek',-3.60,-2.85,yaw=8);a('ta_bnc',-1.25,-2.20);a('ta_bsk',-1.25,-2.20,y=.45) if 0 else None;a('ta_ja3',-3.3,-6.90);a('steelsh',7.9,-7.05);k=top();[on(k,x,y,0,i) for x,y,i in((-.28,.13,'toolb'),(.22,.13,'pcrate2'),(-.25,.64,'gbox'),(.2,.64,'wbasket'),(-.2,1.15,'cardb'))]
for x,z in((-1.2,-4.7),(3.65,-4.7),(6.7,-4.7),(-2.4+1.2,-.8),(3.65,-.8),(-1.2,3.2),(3.65,2.2)):a('flush',x,z,-.645,ab=True);lit()
r=I['undw'];a('dryrk',-6.1,2.8,yaw=90);a('ta_jar',-7.95,-3.0);a('wr_tkb',-7.9,1.2);a('flush',-6.8,-.8,-.645,ab=True);lit();a('flush',-6.8,2.3,-.645,ab=True);lit()
r=I['mech'];a('washer',-7.90,-6.85);on(top(),0,.85,0,'deterg');a('dryer',-7.25,-6.85);a('ptank',-6.55,-6.85);a('boilr',-5.68,-6.80);a('usink',-7.95,-5.5,yaw=W);w(r,3,-5.6,1.4,'epanl');[a('flush',-6.7,z,-.69,ab=True) or lit() for z in(-5.0,)];lit()
J=lambda p,q:tuple(sorted((I[p],I[q])))
H.doors(('drwbrd','#a5876b'),('drwbrd','#a5876b'),('drwbrd','#a5876b'))
H.save()
