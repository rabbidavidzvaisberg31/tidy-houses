"""Furnishes the Tokyo apartment building -> site/start_tokyo.json"""
from startlib import *
import random
H=House('tokyo');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);Y=H.M.Y
def fill(rows):
    k=top();[on(k,x,y,z,i_,q,t) for x,y,z,i_,q,t in [(*r,0,None)[:6] if len(r)==4 else (*r,None)[:6] for r in rows]]
def lights(r,P,id='flush',t=None):[c(I[r],x,z,id,t) for x,z in P]
SG,IN,TC,SN,CH,WH_='#8fa38a','#2f3f5c','#c9724f','#e6dcc8','#3a3b3d','#f4f3ef';OL='#e6cfae'
def kitchen(r,x,y,rice=True,up=True):   # the kitchen along a side wall, refrigerator at its end
    i=I[r];q=W if x<0 else E;s=1 if x<0 else -1;a('tk_kit',x,1.13,yaw=q);k=top();on(k,.02*s,.85,-.10,'kc_ric') if rice else None;on(k,-.22,.85,-.02,'cutb') if 0 else None
    if up:w(i,1 if x<0 else 3,1.13,1.83,'tk_upk')
    a('tk_frg',x+.03*s,2.53,yaw=q)
def wet(n):   # washstand, washing machine, bathing room, toilet, way in
    g=I[f'g{n}'];b=I[f'b{n}'];a('tk_van',1.475,-1.92);a('tk_dru',1.08,-.50,yaw=D);lights(f'w{n}',[(1.5,-1.0)]);a('bmat',1.55,-1.32)
    a('tk_tub',3.62,-1.49,yaw=90);w(b,2,2.84,1.155,'tk_wsh');a('tk_stl',2.84,-.62,yaw=D);lights(f'b{n}',[(3.1,-1.2)])
    a('tk_toi',.18,-3.94,yaw=E);lights(f't{n}',[(-.5,-3.94)]);a('ko_sho',-1.17,-2.32,yaw=W);a('dmat',-.80,-.62,yaw=90,t=(SG,CH,TC,IN)[n-2]);w(g,3,-2.05,1.5,'hooks');lights(f'g{n}',[(-.4,-.9),(-.4,-2.5)]);a('ko_sli',.30,-.38,yaw=E) if n!=4 else None
    w(I[f'w{n}'],3,-.45,1.55,'epanl');w(I[f'w{n}'],1,-1.92,1.35,'towr') if 0 else None
# ---- entrance hall
r=I['lobby'];H.y=0;w(r,3,1.55,1.35,'tk_mbx');a('ko_par',-3.72,1.35,yaw=W);a('tk_cap',-3.76,-.32,yaw=W);a('tk_cap',-3.76,-.80,yaw=W,t=None);a('umbst',-1.72,2.75);a('dmat',-2.75,2.75,t=CH);a('ky_bmb' if 0 else 'on_plt',-1.95,-1.55) if 0 else a('pfiddle',-1.85,-1.35)
lights('lobby',[(-2.2,-5.5),(-2.2,-3.0),(-2.75,-.2)]);c(r,-2.75,1.9,'flush');a('exting',-1.62,-3.95,yaw=E);w(r,3,.80,1.55,'cork')
r=I['pass'];a('ko_ven',-.80,-4.05);a('exting',.42,-2.55,yaw=E);lights('pass',[(-.4,-3.3)])
r=I['trash'];a('ko_rec',.98,-5.15,yaw=W);a('ko_foo',1.93,-6.15);a('broom',2.16,-4.55,yaw=E);a('hamper',1.98,-2.70);lights('trash',[(1.6,-5.4),(1.5,-3.2)])
r=I['mech'];a('ko_swi',3.70,-5.30,yaw=E);a('ko_pum',3.55,-3.30,yaw=E);lights('mech',[(3.0,-5.4),(3.0,-3.3)]);a('toolb',2.65,-2.62)
r=I['bikes']
for i,x in enumerate((.10,1.55,3.0)):
    a('tk_bik',x,-1.38);k=top()
    for x_,y_,t in(((-.42,.045,(TC,IN,SG)[i]),(.42,.045,(WH_,'#d9a441',CH)[i]),(0,1.33,('#d9a441',SG,TC)[i]))):on(k,x_,y_,.10,'bikea',0,t)
a('rc_bks',.75,1.55,yaw=D);a('bikek',3.55,1.05,yaw=200,t='#d9a441');w(I['bikes'],2,-.70,1.45,'hooks');a('steelsh',1.62,1.62,yaw=D) if 0 else None;lights('bikes',[(.2,.4),(2.6,.4)])
# ---- landings: every home leaves something of itself outside the door
for n in(2,3,4,5):
    H.y=Y[n-1];lights(f'h{n}',[(-2.2,-5.9),(-2.2,-3.2),(-2.3,-.7)]);a('exting',-1.62,-4.25,yaw=E)
H.y=Y[1];a('bikek',-1.95,-3.10,yaw=8,t=TC);w(I['h2'],3,-3.1,1.55,'a_greatw' if 0 else 'cork')
H.y=Y[2];a('ko_ben',-1.70,-2.75,yaw=E);a('recds',-1.70,-3.55,yaw=E)
H.y=Y[3];a('ky_bnc',-1.70,-2.75,yaw=E);a('je_cat',-1.72,-3.75,yaw=-60)
H.y=Y[4];a('psnake',-1.78,-2.2);a('pfiddle',-1.80,-3.1);a('pmonst',-2.05,-4.05,yaw=40) if 0 else a('psnake',-1.78,-3.75)
H.y=Y[5];lights('head',[(-2.2,-.7),(-2.2,-5.7)]);a('broom',-1.62,-3.2,yaw=E);a('steelsh',-1.78,-5.2,yaw=E);fill(((-.3,.64,0,'pcrate'),(.25,.64,0,'pcrate2'),(0,1.15,0,'towelr'),(.2,1.65,0,'pcrate')))
for n in(2,3,4,5):H.y=Y[n-1];wet(n)
# ---- second floor: a family of four
H.y=Y[1];r=I['l2'];kitchen('l2',-3.69,0);a('ko_din',-1.75,1.75,yaw=90,t=OL);fill(((0,.75,0,'bowl'),))
for s in(-1,1):
    for z in(1.35,2.15):a('ko_chr',-1.75+s*.66,z,yaw=E if s>0 else W,t=(SN if (z>2)==(s>0) else SG))
a('ky_sof',-.10,4.55,yaw=D,t=SG);a('rugj2',-.15,3.35);a('ko_tvc',.80,1.20,yaw=E) if 0 else None;w(r,3,.78,1.40,'tvw1');a('booklow',-3.80,3.75,yaw=W);fill(((-.42,.16,0,'books'),(.05,.16,0,'booken'),(.45,.46,0,'blocks'),(-.3,.46,0,'booken'),(0,.76,0,'ws_rob')))
c(r,-1.75,1.75,'ky_rnd');lights('l2',[(-2.6,.75),(-2.8,3.9),(-.1,3.4)])
r=I['wa2'];a('ky_fut',3.10,1.14);a('ky_tan',1.78,.27);fill(((.25,1.06,0,'ky_ket'),));a('ky_dsk',3.72,3.75,yaw=E);a('ky_zab',3.15,3.75,yaw=E,t=IN);a('ky_and',3.70,2.72);lit();c(r,2.55,2.6,'ky_pen');w(r,0,1.78,1.75,'ky_scr') if 0 else None
r=I['s2'];a('tk_lof',3.32,-5.42,yaw=D,t=None);a('ko_bdc',1.27,-5.42,t=SG);a('ko_dsk',2.75,-2.66,yaw=D);a('ko_sto',2.7,-3.25,t=TC);a('tk_bag',3.62,-2.62,yaw=D);a('tk_bag',3.62,-3.02,yaw=200,t='#7f8fb8');a('rugrb',2.15,-3.75) if 0 else a('ws_rob',2.2,-4.1,yaw=40);w(r:=I['s2'],1,-4.05,1.5,'ko_clk' if 0 else 'cork');lights('s2',[(2.3,-3.9),(2.3,-5.6)])
# ---- third floor: somebody who loves records, and a student in one room
H.y=Y[2];r=I['l3'];kitchen('l3',3.69,0);a('tk_hif',-.36,3.10,yaw=W);a('sofa',2.62,3.35,yaw=E,t=IN);a('rugar4',1.05,3.3,yaw=90) if 0 else a('rugj2',1.10,3.3,yaw=90);a('on_sid',2.35,2.05,t=OL);on(top(),0,.51,0,'mug') ;a('ky_flo',-.38,1.55);lit();a('bistro',1.75,1.15,t=None);a('ko_chr',1.15,1.15,yaw=W,t=SN);a('ko_chr',2.35,1.15,yaw=E,t=SN);c(r,1.75,1.15,'ko_rin') if 0 else c(r,1.75,1.15,'ky_rnd');lights('l3',[(2.8,.8),(.9,3.3),(2.9,4.2)])
r=I['s3'];a('tk_bed',2.35,-5.42,t='#bfc9d6');a('on_sid',1.10,-6.15,t=OL);on(top(),0,.51,0,'ky_tbl');lit();a('wardr',3.25,-2.70,yaw=D);a('digpi',.98,-4.35,yaw=W);a('ko_sto',1.36,-4.35,t=SN);w(r,1,-4.35,1.65,'ps_ptr' if 0 else 'a_moonli' if 0 else 'cork') if 0 else None;lights('s3',[(2.3,-3.9)]);a('or_cel' if 0 else 'el_syn',3.55,-4.35,yaw=E) if 0 else None
r=I['sk3'];a('tk_kit',-3.69,1.14,yaw=W);w(r,1,1.14,1.83,'tk_upk');lights('sk3',[(-2.9,1.1)]);a('kc_ric',-3.72,1.12,.85,W)
r=I['ub3'];a('tk_tub',-1.46,.40);a('tk_toi',-1.06,1.83,yaw=D);a('ct_basn',-1.88,1.95,yaw=D);w(r,2,-1.86,1.62,'mirr');lights('ub3',[(-1.5,1.3)])
r=I['sa3'];a('tk_lof',-1.36,3.90,yaw=D,t='#6d7478');a('tk_frg',-3.66,2.68,yaw=W,t='#6d7478');a('ky_cha',-2.95,4.30);on(top(),0,.28,0,'lap');a('ky_zab',-3.55,3.62,yaw=W,t=TC);a('ky_zab',-2.30,4.35,yaw=E,t=SG);lights('sa3',[(-2.7,3.4)])
# ---- fourth floor: trains, cats, comics
H.y=Y[3];r=I['l4'];kitchen('l4',-3.69,0);a('ko_din',-1.75,1.85,yaw=90,t=OL);on(top(),0,.75,0,'ky_tea')
for s in(-1,1):
    for z in(1.45,2.25):a('ko_chr',-1.75+s*.66,z,yaw=E if s>0 else W,t=SN)
a('tk_trn',1.75,1.72);a('ko_com',2.55,.27);a('ko_cat',3.55,4.55,yaw=D);w(r,3,2.60,1.55,'tk_cat');a('je_cat',.55,4.45,yaw=150);a('sofa',1.75,3.60,yaw=D,t='#c9b89c');a('ky_flo',.35,3.6);lit();c(r,-1.75,1.85,'ky_pen');lights('l4',[(-2.6,.75),(1.7,1.7),(-2.2,4.1),(1.8,4.2)])
r=I['s4'];a('tk_bed',2.35,-5.42,t='#cfd8d2');a('ko_com',2.95,-2.55,yaw=D);a('ky_zai',2.0,-3.35,yaw=30,t=IN);a('on_sid',1.10,-6.15,t=OL);on(top(),0,.51,0,'ky_tbl');lit();lights('s4',[(2.3,-3.9)]);w(r,1,-4.5,1.45,'ps_pct')
a('wardr',.98+.05,-4.55,yaw=W) if 0 else None
# ---- fifth floor: more leaves than furniture
H.y=Y[4];r=I['l5'];kitchen('l5',-3.69,0);a('ky_tal',-1.55,1.95,yaw=90);on(top(),0,.74,.35,'ky_bon');a('ky_arm',-.80,1.55,yaw=E,t=SG);a('ky_arm',-.80,2.35,yaw=E,t=SG);a('ky_arm',-2.30,1.95,yaw=W,t=SG)
a('sofa',1.35,1.35,yaw=0,t=SG);a('rugr',1.45,2.75);a('ky_cha',1.45,2.60);on(top(),0,.28,0,'ky_tea');[a(i,x,z,yaw=q) for i,x,z,q in(('on_plt',3.2,.80,0),('pmonst',3.30,2.25,60),('pfiddle',3.65,4.55,0),('ferns',2.55,4.30,0),('psnake',3.72,3.45,0),('pfiddle',-3.68,4.60,0),('psnake',-3.05,4.65,0),('ferns',-2.35,4.30,20),('pmonst',-.2 if 0 else 2.75 if 0 else .1,.62,0))[:8]]
c(r,-1.55,1.95,'ky_rnd');lights('l5',[(-2.6,.75),(1.5,2.6),(0,4.3)])
r=I['s5'];a('tk_bed',2.35,-5.42,t='#d9c4b4');a('wardr',3.25,-2.70,yaw=D);a('ky_dsk' if 0 else 'on_sid',1.10,-6.15,t=OL);on(top(),0,.51,0,'ky_tbl');lit();a('psnake',.98,-4.4);lights('s5',[(2.3,-3.7)])
# ---- balconies
for n in(2,4,5):H.y=Y[n-1];c(I[f'k{n}'],1.9 if n!=4 else -1.6,5.62,'tk_lay') if n!=5 else None;a('spout',-3.55 if n!=4 else 3.55,5.30,yaw=0)
H.y=Y[1];a('tk_hrb',-.55,5.34);H.y=Y[2];a('spout',3.55,5.30);a('ky_bnc',1.6 if 0 else 2.95,5.95,yaw=D) if 0 else None;c(I['ka3'],-2.3,5.62,'tk_lay') if 0 else None;a('spout',-1.10,5.30);a('psnake',-3.72,5.40);c(I['k3'],1.5,5.62,'tk_lay')
H.y=Y[3];a('ky_bnc',1.6,5.40);a('je_cat',2.6,5.40);H.y=Y[4];[a('tk_hrb',x,5.34) for x in(-2.35 if 0 else 2.65,)];a('ps_ort',3.4 if 0 else -2.5,5.75) if 0 else None;a('pfiddle',3.60,5.95);a('gd_tom',-2.4,5.62) if 0 else a('tk_hrb',-2.4,5.34)
# ---- the roof everybody shares
H.y=Y[5];a('gd_tom',2.95,-1.10,yaw=90);a('gd_tom',2.95,-3.25,yaw=90);a('tk_hrb',1.15,-6.20);a('tk_hrb',-.60 if 0 else 2.55,-6.20);a('spout',.05,-3.30,yaw=W) if 0 else None;a('gd_wcn' if 0 else 'pcrate',.10,-3.6)
a('ko_din',.35,3.30,yaw=90,t=OL)
for s in(-1,1):
    for z in(2.90,3.70):a('mr_chr',.35+s*.75,z,yaw=E if s>0 else W,t=(TC,SG)[s>0])
a('umbp',.35,3.30) if 0 else None;a('ky_bmb',-3.0,5.80,yaw=D);a('tk_hrb',2.6,5.95,yaw=D);a('ps_ort',3.35,.85);a('ky_bnc',3.72,3.2,yaw=E);a('osofa',-3.35,2.6,yaw=W,t=IN);a('lh_tel',2.55,4.55,yaw=-30);a('je_cat',-3.35,4.05,yaw=70);a('mr_day' if 0 else 'slounge',1.0,-1.55,yaw=20,t=SN)
H.y=0;a('dmat',-2.75,3.72,t=CH);a('psnake',-1.78,4.0);a('pfiddle',-3.68,3.85)
# ---- doors
FD=('drfla','#4a4f52');WD=('drfla','#ece9e2');GL=('drgla','#2b2b2b');ex={}
for d in H.P['doors']:
    p,q=d[:2];A,B=H.R[p][0],H.R[q][0];ids={A,B}
    if ids&{'k2','k3','k4','k5','ka3','porch'}:ex[(p,q)]=GL
    elif ids=={'l2','wa2'}:ex[(p,q)]=('drsho',None)
    elif A[0]=='h' and A!='head' or 'head' in ids or ids&{'trash','mech','bikes','pass'}:ex[(p,q)]=FD
    elif A[0]=='g' and B[0]=='l' or A=='sk3' and B=='sa3':ex[(p,q)]=('drgla','#b98f62')
    else:ex[(p,q)]=WD
H.doors(GL,GL,WD,extra=ex)
for q in H.L:
    if q[1].startswith('drfla'):
        while len(q)<10:q.append(0)
        q[9]={'oak':['front',q[2]]}
# ---- finishes
CO=['polconc','#c9c8c4'];OK=['widep','#ead9bd'];OD=['widep','#c9a67c'];TA=['tatam',None];HX=['stack','#8d9698'];RAW=['polconc','#d2d1cc'];F={}
for n in(2,3,4,5):F.update({f'h{n}':CO,f'g{n}':OK if n!=3 else OD,f'l{n}':OK if n!=3 else OD,f's{n}':OK if n!=3 else OD,f't{n}':OK,f'w{n}':['vinyl' if 0 else 'greypl',None],f'b{n}':HX})
F.update(lobby=CO,**{'pass':CO},trash=CO,mech=CO,bikes=CO,head=CO,wa2=TA,sa3=OK,sk3=OK,ub3=HX,porch=['slate','#8c8d8c'],park=['concr','#b9b8b4'],roof=['silverd','#d2c2a6'],roofb=['silverd','#d2c2a6'],ka3=['concr','#a9a8a4'],**{f'k{n}':['concr','#a9a8a4'] for n in(2,3,4,5)});H.floor(**F)
H.paint('lobby pass trash mech bikes h2 h3 h4 h5 head',RAW);PL='#f5f3ee';H.paint(' '.join(f'{k}{n}' for n in(2,3,4,5) for k in 'gtwsl')+' wa2 sa3 sk3',PL);H.paint('b2 b3 b4 b5 ub3',['stack','#eef0ee'])
for k,t in(('s2.3','#c9d8c4'),('s3.0','#5f6f84'),('s4.0','#d9b9a4'),('s5.0','#8fa38a'),('t2.3','#e0b04a'),('t3.3','#2f3f5c'),('t4.3','#c9724f'),('t5.3','#5f7a62'),('wa2.0','#d9cdb0'),('wa2.3','#d9cdb0')):H.S[k]=['paint',t]
H.S['l3.1']=RAW;H.S['l5.0']=['paint','#dfe6da'];H.S['l4.3']=['paint','#dcd0be'];H.S['l3.0']=RAW
for n in(3,5):H.S[f'l{n}.4']=RAW
H.ceil('lobby pass trash mech bikes h2 h3 h4 h5 head',RAW);H.S['wa2.4']=['shiplap','#e2c9a0']
H.S.update({'ext.0':['concr','#c9c7c2'],'ext.1':['concr','#55585a'],'ext.2':['concr','#a3a29e'],'ext.3':['concr','#a9a7a1'],'ext.4':['paint','#c4c2bd']})
H.save()
