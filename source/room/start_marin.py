"""Furnishes the marina and its beach club -> site/start_marin.json"""
from startlib import *
import random
H=House('marin');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);U=H.M.U;GY=H.M.GY
NV,TQ,CO,SN,WO='#24405c','#3f8f92','#d9694a','#e9dcc3','#ffffff';OK=['#c79a63','#b98f62']
def lights(r,P,id='flush'):[c(I[r],x,z,id) for x,z in P]
def round_(x,z,n=3,q0=30,t=None,r=.80):   # a little table with chairs round it
    a('mr_tab',x,z)
    for i in range(n):q=q0+360*i/n;a('mr_chr',x+r*math.sin(math.radians(q)),z+r*math.cos(math.radians(q)),yaw=q+180,t=t)
def fill(rows):   # things on the shelves of what was placed last
    k=top();[on(k,x,y,0,i_) for x,y,i_ in rows]
H.y=0
# ---- entrance
r=I['hall'];a('dmat',.15,11.55,t='#4a4038');c(r,.9,8.3,'mr_lmp');lights('hall',[(-1.9,5.3),(1.9,5.6),(-1.9,11.2),(2.4,11.0)]);a('ubench',-1.95,11.62,yaw=D,t=NV);a('pfiddle',3.12,11.5);a('ptree',3.08,5.05)
w(r,3,5.5,1.5,'cork');a('cd_stk',2.95,10.05,yaw=E)
# ---- harbor office
r=I['office'];a('mr_dsk',-6.9,8.3,yaw=W);a('officec',-7.95,8.3,yaw=W);a('steelsh',-9.17,5.55,yaw=W);fill(((-.25,.64,'booken'),(.2,.64,'books'),(0,1.15,'pcrate2'),(-.2,1.65,'books'),(.25,.13,'pcrate')));a('oc_nav',-7.3,11.62,yaw=D);a('pfiddle',-9.15,11.6);w(r,3,6.6,1.55,'mr_wnd');w(r,3,8.2,1.6,'lh_map');w(r,3,9.35,1.55,'lh_bar')
a('ubench',-5.33,10.6,yaw=E,t=TQ);w(r,3,10.6,1.6,'lh_knt');lights('office',[(-8.2,6.3),(-6.2,6.3),(-8.2,10.2),(-6.2,10.2)])
# ---- the café
r=I['cafe'];a('mr_cou',-1.25,-1.45,yaw=W);w(r,1,-1.95,1.75,'lf_wsh');w(r,1,-.75,1.75,'lf_wsh');a('kbase2',-2.50,-2.25,yaw=W);on(top(),0,.90,0,'kc_esp');a('kbase2',-2.50,-1.32,yaw=W);a('kbase2',-2.50,-.39,yaw=W)
a('mr_ice',-2.46,2.55,yaw=W);w(r,1,2.6,1.75,'cd_hul');a('pmonst',-2.2,3.85);round_(1.15,-2.75,3,60,TQ);round_(2.45,.15,3,90,SN);round_(.55,2.35,3,50,CO)
[c(r,x,z,'on_pnd') for x,z in((1.15,-2.75),(2.45,.15),(.55,2.35))];lights('cafe',[(-2.1,-1.4),(-.6,-1.5),(-1.7,1.9),(2.6,2.9),(2.7,-1.6)])
# ---- its kitchen
r=I['kitchen'];z=-3.66;a('fridge',-9.03,-3.58);a('kbase2',-8.10,z);a('kbase2',-7.20,z);a('krange',-6.33,z);a('kbase2',-5.46,z);a('kdish',-4.70,z);a('ksink',-3.94,z)
w(r,0,-6.33,2.02,'khood');[w(r,0,x,1.75,'lf_wsh') for x in(-8.1,-7.15,-5.2,-4.2)];a('steelsh',-5.2,-.90,yaw=D);fill(((-.25,.64,'pcrate'),(.28,1.15,'pcrate2'),(.25,.64,'cansv'),(-.28,1.65,'pcrate')));a('steelsh',-6.4,-.90,yaw=D);fill(((0,.64,'pcrate'),(0,1.15,'pcrate2')));a('ap_slm',-7.35,-.80,yaw=D);lights('kitchen',[(-8.0,-2.2),(-6.0,-2.2),(-4.2,-2.2)])
# ---- towels and washing
r=I['store'];a('washer',-9.14,.15,yaw=W);a('dryer',-9.14,.78,yaw=W);a('usink',-9.17,1.55,yaw=W);[(a('steelsh',-5.30,z_,yaw=E),fill([(x,y,'towelr') for y in(.64,1.15,1.65) for x in(-.30,.05,.38)])) for z_ in(.35,1.50)];a('tc_tow',-7.6,2.6,yaw=W);a('hamper',-9.2,2.35,yaw=W);a('hamper',-9.2,2.95,yaw=W);a('steelsh',-8.6,4.17,yaw=D);lights('store',[(-8.0,1.0),(-6.4,1.0),(-7.2,3.3)])
# ---- a bathroom with room for a wheelchair
r=I['bath'];a('rc_toi',-4.42,-.12);a('ct_basn',-4.68,1.55,yaw=W);w(r,1,1.55,1.55,'mirr');w(r,0,-3.55,.95,'rc_chg');w(r,1,.75,1.25,'bt_ptow');w(r,2,-3.6,1.6,'hooks');lights('bath',[(-3.9,.2),(-3.9,1.6)])
# ---- back hall, changing rooms
r=I['back'];lights('back',[(-2.0,-5.4),(-2.0,-8.0),(-2.0,-10.6)]);w(r,3,-6.2,1.6,'lh_oar');w(r,3,-7.95,1.45,'rc_aed')
for r,z0 in(('cha',-6.82),('chb',-9.64)):   # showers and stalls along the outside, lockers and a bench
    k=I[r];zb=z0+2.70
    a('rc_shw',-9.0,z0+.50);a('rc_shw',-8.05,z0+.50);a('rc_stl',-7.03,z0+.82);a('rc_toi',-7.03,z0+.33);a('rc_stl',-6.03,z0+.82);a('rc_toi',-6.03,z0+.33)
    a('rc_snk',-5.0 if r=='x' else -4.35,z0+.29);w(k,0,-4.35,1.62,'mirw');a('tc_lok',-8.45,zb-.29,yaw=D);a('tc_lok',-6.85,zb-.29,yaw=D);a('rc_lbn',-5.0,zb-.20,yaw=D);w(k,2,-5.0,1.62,'hooks');lights(r,[(-8.3,z0+1.6),(-6.3,z0+1.7),(-4.2,z0+1.5)])
# ---- machines
r=I['mech'];a('wheat2',-9.17,-11.65,yaw=0) ;a('wsoft',-8.45,-11.75);a('ap_pmp',-7.2,-11.45);a('ws_com',-5.6,-11.65);w(r,2,-8.6,1.45,'epanl');a('steelsh',-5.0,-10.0,yaw=D);fill(((0,.64,'toolb'),(0,1.15,'pcrate')));lights('mech',[(-7.6,-10.8),(-4.6,-10.8)])
# ---- boards, paddles, life jackets
r=I['gear'];[a('surfb',x,-11.70,t=t) for x,t in((-.65,None),(-.05,TQ))];w(r,1,-8.6,1.55,'mr_pad');w(r,1,-6.7,1.5,'bo_vst');w(r,1,-5.1,1.5,'bo_vst',t=TQ);a('mr_wet',.45,-7.0,yaw=90);a('tc_kck',1.0,-4.42,yaw=D);a('tc_lbn',2.4,-11.55);a('mr_bag',2.65,-4.52,yaw=D)
w(r,3,-10.6,1.5,'oc_jak');lights('gear',[(-.2,-10.6),(2.2,-10.6),(-.2,-7.4),(2.2,-7.4),(1.2,-5.4)])
# ---- upstairs
H.y=U
r=I['uhall'];lights('uhall',[(-2.0,5.6),(-2.0,8.4),(-2.0,11.2)]);w(r,3,7.4,1.65,'a_boating');a('ptree',-1.0,11.55) 
r=I['chart'];a('lh_cht',.05,8.0,yaw=W) ;a('oc_sea',.85,8.0,yaw=E);a('lh_tel',2.7,11.2,yaw=30);a('on_arm',2.5,5.35,yaw=320,t=NV);a('on_sid',1.65,5.05);a('rugj2',1.7,8.6);a('booklow',.35,4.80);fill(((-.44,.16,'books'),(.02,.16,'booken'),(.46,.46,'books'),(-.3,.46,'booken')));w(r,1,6.55,1.6,'lh_bar');a('cd_stk',.05,11.05,yaw=W);c(r,1.6,8.2,'lh_chd');lights('chart',[(.4,5.6),(2.7,6.4),(.3,10.6),(2.6,10.2)])
r=I['class'];a('mr_sim',-7.2,7.9,yaw=20);w(r,3,7.6,1.55,'wboard');w(r,3,9.3,1.55,'mr_wnd');[a('beanb',x,z,t=t,yaw=y) for x,z,t,y in((-8.8,6.2,TQ,60),(-8.9,9.6,CO,120),(-6.6,10.6,NV,170))];a('ubench',-7.9,11.62,yaw=D,t=TQ);a('ubench',-6.4,11.62,yaw=D,t=TQ);w(r,0,-7.4,1.6,'lh_knt');w(r,0,-8.7,1.6,'bo_vst',t=CO);c(r,-7.2,7.9,'mr_flg');lights('class',[(-8.6,6.4),(-5.9,6.4),(-8.6,10.2),(-5.9,10.2)])
r=I['lounge'];a('rugj4',1.0,-1.4,yaw=90);a('cg_sof',-.6,-1.35,yaw=W,t=SN);a('on_arm',2.35,-2.35,yaw=290,t=TQ);a('mr_chr',2.3,-.35,yaw=250);a('cg_cof',.95,-1.35,yaw=90);on(top(),0,.42,0,'fltuy');a('on_flo',-1.35,-3.55,yaw=60);lit();round_(1.9,3.25,4,45,SN,.82);round_(-1.75,2.35,3,30,NV);a('booklow',-2.65,1.05,yaw=W) ;fill(((-.40,.16,'ency'),(.1,.16,'books'),(.46,.46,'books'),(-.3,.46,'booken'),(.3,.76,'on_bwl')));w(r,1,1.05,1.65,'lh_rng');c(r,.6,-1.3,'mr_lmp');[c(r,x,z,'on_pnd') for x,z in((1.9,3.25),(-1.75,2.35))];lights('lounge',[(-2.0,-2.4),(2.6,-2.6),(-1.9,.4),(2.6,1.2),(0,3.9)]);a('pmonst',2.95,-3.5)
r=I['party'];a('lf_tab',-7.2,.9,yaw=90,t='#e6cfae');[a('mr_chr',-7.2+s*.82,z,yaw=E if s>0 else W,t=t) for s in(-1,1) for z,t in((.1,CO),(.9,SN),(1.7,TQ))];a('kbase2',-9.0,4.12,yaw=D);a('ksink',-8.06,4.12,yaw=D);a('kbase2',-7.12,4.12,yaw=D);on(top(),0,.90,0,'cup');a('fridge',-6.18,4.06,yaw=D);[c(r,-7.2,z,'mr_flg') for z in(-.4,2.2)];w(r,3,2.2,1.5,'tvw4');a('beanb',-8.8,-2.9,t=CO,yaw=40);lights('party',[(-8.4,-2.4),(-6.0,-2.4),(-8.6,1.0),(-5.9,1.0),(-7.2,3.3)])
r=I['pasu'];lights('pasu',[(-3.9,-2.3)]);w(r,0,-3.9,1.65,'a_ferry')
r=I['bathu'];a('rc_toi',-3.42,2.06,yaw=D);a('vanity',-4.60,.85,yaw=W);w(r,1,.85,1.62,'mirr');w(r,3,.6,1.3,'bt_ptow');lights('bathu',[(-3.9,.1),(-3.9,1.6)])
# ---- balcony and roof deck
[a('slounge',5.35,z,yaw=W,t=t) for z,t in((-9.6,None),(-8.6,None),(3.3,None),(4.3,None))];round_(5.0,8.6,2,90,TQ);a('on_plt',4.05,11.55);a('on_plt',4.05,-3.6)
a('osofa3',-7.9,-10.9,t=NV);a('osofa3',-9.0,-9.0,yaw=W,t=NV);a('coffee',-7.5,-9.0);a('mr_day',-4.4,-9.6,yaw=20);a('mr_day',-1.6,-10.2,yaw=-15);round_(-3.6,-6.2,4,45,SN);round_(-.6,-6.4,4,45,SN);a('ps_ort',-9.0,-4.9);a('ps_ort',-5.2,-4.7);a('on_plt',.95,-11.55)
# ---- porch, sea terrace, boat yard
H.y=0;a('dmat',.15,12.55,t='#4a4038');a('ubench',-2.2,12.45,t=NV);a('ps_ort',3.0,13.9);a('on_plt',-2.55,14.1)
for x,z,t in((8.0,10.2,TQ),(10.6,7.6,SN),(8.0,5.2,CO),(10.6,-3.4,TQ),(8.0,-5.6,SN)):round_(x,z,4,45,t,.82)

[a('tc_umb',x,z,yaw=E) for x,z in((12.0,1.6),)];[a('slounge',x,z,yaw=W) for x in(9.6,) for z in(.2,1.1,2.4,3.3)];a('mr_day',11.2,11.8,yaw=70);a('mr_day',11.2,-7.4,yaw=110);[a('on_plt',4.2,z) for z in(-10.9,-5.6,5.3,11.0)]
H.y=GY;a('mr_yak',-7.8,-28.8,yaw=0);a('mr_yak',-6.0,-28.8,yaw=0);a('bo_jet',-3.6,-28.4,t=CO);a('tc_sho',-4.6,-13.6);a('tc_sho',-6.4,-13.6);a('bo_fnd',-9.0,-15.0,yaw=W);a('mr_box',-8.9,-17.0,yaw=W);a('mr_box',-8.9,-18.7,yaw=W);[a('mr_crt',-8.75,z,yaw=90) for z in(-20.6,-21.7)];a('volly',5.8,-26.8);a('tc_lbn',5.6,-19.9)
WH=('drfla','#f4f2ec');GL=('drgla','#2b2b2b');ex={}
for d in H.P['doors']:
    p,q=d[:2];ids={H.R[p][0],H.R[q][0]}
    if ids&{'porch','terr','balc','roof'}:ex[(p,q)]=GL
    elif ids<={'hall','cafe','uhall','lounge','pasu','party'}:continue
    elif ids&{'office','chart','class'}:ex[(p,q)]=('drgla','#a8714a')
    else:ex[(p,q)]=('drfla','#8fc0c0') if ids&{'cha','chb','bath','bathu'} else WH
H.doors(GL,GL,WH,extra=ex)
for q in H.L:   # painted, not stained
    if q[1].startswith('drfla'):
        while len(q)<10:q.append(0)
        q[9]={'oak':['front',q[2]]}
# ---- finishes
PC=['polconc','#dcd8cf'];HX=['hexa','#e4eeec'];OKF=['widep','#e2d6c4']
H.floor(hall=PC,cafe=PC,back=PC,gear=PC,mech=PC,store=HX,bath=HX,cha=HX,chb=HX,kitchen=['check',None],office=OKF,uhall=OKF,chart=OKF,**{'class':OKF},lounge=OKF,party=OKF,pasu=OKF,bathu=HX,porch=['silverd','#d2c2a6'],terr=['silverd','#d2c2a6'],balc=['silverd','#d2c2a6'],roof=['silverd','#d2c2a6'],byard=['concr','#cfc6b4'])
WB=['beadb','#f6f4ee'];H.paint('hall uhall pasu back','#f4f1ea');H.paint('cafe lounge office chart gear',WB);H.paint('kitchen',['subway','#f7f7f4']);H.paint('store mech','#eef0ec');H.paint('bath bathu cha chb',['stack','#dcebe9']);H.paint('class party','#eaf0ee')
for k,t in(('hall.1','#3f7f86'),('class.2','#8fb8c4'),('party.0','#e8b9a8'),('uhall.1','#8fb8c4')):H.S[k]=['paint',t]
H.S['cafe.1']=['beadb','#4f8f95'];H.S['lounge.1']=['beadb','#4f8f95'];H.S['chart.1']=['beadb','#30506b']
for k in 'hall cafe uhall chart class lounge party pasu'.split():H.S[k+'.4']=['shiplap','#ead9bd'] if k in('cafe','lounge') else ['paint','#faf8f3']
H.ceil('office kitchen store bath back gear cha chb mech bathu',['paint','#faf8f3'])
H.S.update({'ext.0':['clap','#f3f2ec'],'ext.1':['shakes','#b9a68a'],'ext.2':['tinrf','#eef0ee'],'ext.3':['concr','#b9b8b3'],'ext.4':['paint','#fbfaf6']})
H.save()
