"""The furnishing of the turning garden tower, one function for each level; start_gyre.py and so on call run('')."""
import gyre as TW
from startlib import *
from hoopfit import Fit as _H
from towerfit import SZ,C
SD,GD,TL,GR,TC,VI,PL,CR=('#e6ddcf','#c9a06a','#2f6f78','#7d8f6a','#b5533a','#5a5f8a','#8a4a5c','#efe9dc')
WH='#ffffff';OK='#e9d2ac';DK='#4a5560'
class Fit(_H):
    def __init__(s,p):House.__init__(s,'gyre'+p);s.p_=p;s.I={q[0]:i for i,q in enumerate(s.R)};s.x={};s.sg=1
STEEL=(.13,.64,1.15,1.65);BK=(.082,.462,.842,1.222)
def lit(F):F.L[-1].append(1)
class Side:   # the west home as drawn; the east home is its mirror image
    def __init__(s,F,n,e):s.F=F;s.n=n;s.e=e;s.g=-1 if e else 1
    def r(s,k):return ('e' if s.e else 'w')+k+str(s.n)
    def W(s,w):return {1:3,3:1}.get(w,w) if s.e else w
    def p(s,k,w,u,id,t=None,y=0,gap=.025):return s.F.p(s.r(k),s.W(w),u*s.g if w in(0,2) else u,id,t,y,gap)
    def m(s,k,x,z,id,yaw=0,t=None,y=0):return s.F.m(s.r(k),x*s.g,z,id,yaw*s.g,t,y)
    def hw(s,k,w,u,y,id,t=None):return s.F.hw(s.r(k),s.W(w),u*s.g if w in(0,2) else u,y,id,t)
    def l(s,k,x,z,id,t=None,on=1):return s.F.l(s.r(k),x*s.g,z,id,t,on)
    def run(s,k,w,u,ids,t=None):
        o=[]
        for i in ids:
            if isinstance(i,(int,float)):u+=i;continue
            q=SZ[i][0];o.append(s.p(k,w,u+q/2,i,t));u+=q+.003
        return o
def landing(F,n,tone=None):
    r=f'lh{n}'
    for x in(-3.2,0.,3.0):F.l(r,x,0,'ko_cei')
    F.l(f'lc{n}',TW.LX,TW.LZ,'flush');F.hw(r,0,-3.87,2.36,'ap_exi');F.hw(r,2,3.87,2.36,'ap_exi');F.p(r,2,1.0,'exting')
    if 0<n<TW.NL:F.p(r,2,-1.2,'gy_con',(SD,GD,TL,GR,TC,VI,PL)[n%7]);F.top(len(F.L),('gy_vas','pdais','fltuy','fltul','ppink')[n%5]);F.hw(r,0,-1.2,1.6,('a_wave','a_lilies','a_venice','a_boating','a_seasid','a_shore','a_pines','a_iris8','a_olive','a_rouen','a_calmse')[n-1])
    q=f'tc{n}';F.l(q,-3.4,2.2,'flush')
    if n:F.p(q,3,2.70,'ap_chu');F.p(q,2,-3.95,'ap_slm') if n!=TW.NL else None
    for q,x,z in((f'st{n}',-1.0,-2.2),(f's{n}',1.0,2.2)):F.l(q,x,z,'lf_cei')
    None
def YS(F):return (.43,.79,1.13,1.46) if F.L[-1][1]=='on_shl' else BK
def books(F,k,ys=None,a=.24,ids=('bookr','bookr2','books','booken')):
    for i,y in enumerate(ys or YS(F)):
        for j,x in enumerate((-a,a)):F.on(k,x,y,0,ids[(i+j)%len(ids)],3 if i%2 else -4)
# ------------------------------------------------------------------ the two kinds of homes
def half(F,n,e,tone,kit,sofa=('ko_sof',SD),rug=('rugr4','#d8cdbb'),bed=('on_bd1',None),art=(),work=None,living=None,lamp='gy_pen',plant='pfiddle',tv=1):
    s=Side(F,n,e);ar=list(art);pic=lambda k,w,u,y=1.6:s.hw(k,w,u,y,ar.pop(0)) if ar else None
    # kitchen by the front door
    s.run('k',0,-7.95,['kbase','kdish','kbase'],kit);s.run('k',3,.62,['ksink','krange','fridge'],kit);s.hw('k',3,.62+.903+.38,2.10,'khood');s.hw('k',0,-7.62,1.80,'kup',kit);s.hw('k',0,-6.45,1.80,'kup',kit);F.L  # the hood over the range
    s.m('k',-6.95,1.55,'no_caf');k=len(F.L);F.top(k,('cg_mug','fltuy','salad','ppink')[(n+e)%4]);s.m('k',-6.95,.88,'gy_chr',0,tone);s.m('k',-6.95,2.22,'gy_chr',180,tone);s.m('k',-5.15,.0,'dmat',90);s.l('k',-6.95,1.55,lamp);s.l('k',-5.6,2.4,'ko_cei');s.l('k',-6.2,-.4,'ko_cei')
    # living room
    if living:living(F,s,n)
    else:
        s.p('l',0,-2.7,*sofa);s.m('l',-2.7,5.45,rug[0],0,rug[1]);s.m('l',-2.75,5.45,'gy_tab');s.m('l',-.95,6.35,'gy_arm',-145,tone)
        if tv:s.p('l',3,4.85,'ko_tvc',OK);F.top(len(F.L),'tv')
        s.p('l',2,-5.18,plant);s.m('l',-7.2,4.3,'gy_arm',40,SD);s.m('l',-7.3,5.4,'on_sid');F.top(len(F.L),'bookr');pic('l',0,-2.7,1.75);s.l('l',-2.7,5.5,'gy_chd');s.l('l',-6.3,5.5,'ko_cei');s.l('l',-.9,4.2,'ko_cei');s.m('l',-4.62,3.95,'flamp');lit(F)
    # hall, bathroom, bedroom
    s.l('h',-5.2,-2.2,'ko_cei');pic('h',3,-2.2,1.55)
    s.p('b',0,-7.5,'ct_shwr');s.p('b',1,-1.95,'toilet');s.p('b',2,-6.75,'psink');s.hw('b',2,-6.75,1.62,'on_mir' if n%2 else 'vn_mir');s.l('b',-6.9,-2.2,'ko_cei');s.hw('b',0,-6.45,1.25,'towbar');s.m('b',-7.2,-2.2,'bmat',0,tone)
    s.p('m',2,-6.95,*bed);s.m('m',-5.80,-3.72,'gy_nst',180,tone);F.top(len(F.L),'moonl');lit(F);s.p('m',3,-6.95,'wardr',OK);s.m('m',-6.2,-6.1,'rugj2',0);s.l('m',-6.0,-5.6,'ko_rin');s.p('m',2,-4.25,'psnake');s.m('m',-7.45,-7.1,'gy_arm',150,tone)
    work and work(F,s,n)
def whole(F,n,tone,kit,sofa=('gy_sof',SD),art=(),tab='gy_din',chairs=6,living=None,study=None,second=None,kitx=None,bed=('gy_bed',SD),plant='ptree'):
    q=lambda k:f'{k}{n}';ar=list(art);pic=lambda k,w,u,y=1.6:F.hw(q(k),w,u,y,ar.pop(0)) if ar else None
    r=q('fe');F.p(r,3,1.55,'ko_sho');F.p(r,0,-7.0,'on_bnc');F.m(r,-6.3,1.1,'rugr2',0,tone);F.l(r,-6.3,1.1,'gy_pen');F.l(r,-5.3,-.3,'ko_cei');F.m(r,-5.05,0,'dmat',90);pic('fe',0,-7.0);F.hw(r,3,2.78,1.45,'ko_doo') if C['ko_doo']['k']=='w' else None
    r=q('fu');F.run(r,1,-3.28,['washer','dryer','usink']);F.p(r,3,-2.65,'steelsh');F.fill(len(F.L),STEEL,('bin','bin'),('basket','basket'),('pbin','pbin'),('tpack',) if 'tpack' in SZ else ('bin',));F.l(r,-6.3,-2.2,'ko_cei')
    r=q('fk');F.run(r,0,-7.95,['kbase','ksink','kdish'],kit);F.run(r,1,-7.02,['kbase','kdraw','kbase','krange','kdraw'],kit);k=len(F.L);F.hw(r,1,-7.02+1.809+.38,2.10,'khood');F.top(k-1,'kc_ket',.12,.05,0,None,.90);F.top(k-2,'kc_esp',0,0,0,None,.90);F.top(k,'kc_ric',0,0,0,None,.90);F.p(r,2,-6.46,'fridge',kit);F.hw(r,1,-3.98,1.80,'kup',kit);F.p(r,2,-2.4,'gy_con',tone);F.top(len(F.L),'gy_vas');pic('fk',2,-2.4,1.8);F.p(r,2,-4.05,'pshelf')
    t=F.m(r,-3.95,-5.75,tab);F.top(t,'kc_dut' if n%2 else 'salad',-.1);F.top(t,'plates',.62,.1);F.top(t,'fltuy',-.72,0)
    for x,z,y in((-.62,-.78,0),(0,-.80,0),(.62,-.78,0),(-.62,.78,180),(0,.80,180),(.62,.78,180),(-1.42,0,90),(1.42,0,-90))[:chairs]:F.m(r,-3.95+x,-5.75+z,'gy_chr',y,tone)
    F.l(r,-3.95,-5.75,'gy_chd');F.l(r,-6.8,-5.4,'ko_cei');F.l(r,-6.8,-3.9,'ko_cei')
    r=q('fl')
    if living:living(F,r,n)
    else:
        F.m(r,-1.75,5.55,sofa[0],90,sofa[1]);F.m(r,.55,5.55,'rugr4',0,'#d8cdbb');F.m(r,.35,5.45,'gy_tab');F.p(r,3,5.55,'gy_con',GD);F.top(len(F.L),'tv');F.m(r,1.15,4.25,'gy_arm',-20,tone);F.p(r,0,-3.6,'on_shl');books(F,len(F.L));F.p(r,0,2.9,plant);pic('fl',0,-1.2,1.75);F.l(r,.4,5.5,'gy_chd');F.l(r,-3.2,4.6,'ko_cei');F.l(r,-6.5,5.6,'gy_pen');F.m(r,-7.0,6.5,'gy_arm',130,GD);F.m(r,-7.2,5.3,'on_sid');F.top(len(F.L),'bookr')
    r=q('fh');F.l(r,5.18,-2.2,'ko_cei');F.l(r,5.18,0,'ko_cei');F.l(r,5.18,2.2,'ko_cei');pic('fh',1,2.0);pic('fh',1,-2.0);pic('fh',3,1.7)
    r=q('fb');F.p(r,0,6.95,'tub');F.p(r,3,-1.95,'toilet');F.p(r,2,7.35,'psink');F.hw(r,2,7.35,1.62,'on_mir');F.l(r,6.95,-1.9,'ko_cei');F.m(r,6.75,-2.2,'bmat',0,tone);F.p(r,1,-2.05,'hamper')
    r=q('fx');F.p(r,0,7.5,'ct_shwr');F.p(r,1,1.75,'on_van');F.hw(r,1,1.75,1.62,'on_mir');F.p(r,3,1.95,'toilet');F.l(r,6.95,1.6,'ko_cei');F.m(r,7.4,1.15,'bmat',0,tone);F.hw(r,0,6.5,1.25,'towbar')
    r=q('fm');F.p(r,1,5.62,*bed)
    for z in(4.28,6.96):F.p(r,1,z,'gy_nst',tone);F.top(len(F.L),'moonl');lit(F)
    F.p(r,3,6.75,'wardr',OK);F.m(r,6.6,5.0,'rugr2',0,tone);F.m(r,7.2,4.6,'gy_arm',-60,tone);F.l(r,5.8,5.5,'gy_chd') if n%2 else F.l(r,5.8,5.5,'ko_rin');pic('fm',1,5.62,1.95)
    (study or den)(F,q('fs'),n);(second or guest)(F,q('fn'),n)
def den(F,r,n):
    F.p(r,2,.65,'ko_sof',SD);F.m(r,.65,-5.5,'rugr2',0,TL);F.m(r,.65,-5.4,'on_cof');F.p(r,3,-6.5,'on_shl');books(F,len(F.L));F.l(r,.65,-5.5,'ko_rin')
def guest(F,r,n):
    F.p(r,2,7.05,'on_bd1');F.m(r,5.92,-3.70,'gy_nst',180,GD);F.top(len(F.L),'moonl');lit(F);F.p(r,1,-6.45,'wardr',OK);F.p(r,2,3.62,'dresser',OK);F.top(len(F.L),'fltul',-.3);F.m(r,6.2,-6.2,'rugj2');F.l(r,5.4,-5.6,'ko_rin')
# ------------------------------------------------------------------ level 0: plant and storage
def f0(F):
    landing(F,0);r='mech';F.p(r,0,-6.3,'ko_tan');F.p(r,0,-3.6,'ko_tan');F.p(r,0,-1.0,'ko_pum');F.p(r,0,1.4,'ko_pum');F.p(r,0,4.2,'ko_swi');F.p(r,0,6.6,'boilr');F.p(r,2,-2.4,'ws_brl');F.hw(r,2,-2.4,1.62,'ws_pbt');F.p(r,2,.2,'lf_shl');F.hw(r,2,2.4,1.6,'lf_blu');F.p(r,2,3.8,'exting');F.p(r,1,-4.6,'sc_stl')
    for x in(-6.2,-2.2,1.8,5.8):F.l(r,x,-5.0,'ws_lgt',None)
    r='hall0';F.m(r,-7.3,-1.6,'ap_crt',90);F.p(r,1,.2,'lf_trk');F.p(r,1,2.0,'exting');F.hw(r,3,2.0,1.5,'ap_mtr');F.p(r,3,-2.1,'ap_hos');F.l(r,-6.3,-1.8,'ws_lgt',None);F.l(r,-6.3,1.6,'ws_lgt',None)
    r='stor'
    for i,x in enumerate((-7.2,-5.68,-4.16,-2.64,-1.12,.40,1.92)):F.p(r,2,x,'ap_cag');F.l(r,x,5.5,'lf_cei') if i%2 else None
    for x in(-4.35,-2.83,-1.31,.21,1.73):F.p(r,0,x,'ap_cag')
    r='tnk';F.p(r,3,1.75,'ap_wat');F.p(r,3,-1.8,'ko_tan');F.p(r,1,2.1,'ptank');F.p(r,1,-1.4,'ptank');F.p(r,1,-2.2,'exting');F.l(r,6.2,-1.8,'ws_lgt',None);F.l(r,6.2,1.8,'ws_lgt',None)
    r='work';F.p(r,2,4.6,'ws_ben');F.hw(r,2,4.6,1.72,'ws_pbt');F.p(r,2,6.2,'ws_chr');F.p(r,3,5.85,'ws_brl');F.hw(r,3,5.85,1.6,'ws_pbb');F.p(r,1,4.6,'steelsh');F.fill(len(F.L),STEEL,('pcrate','pcrate'),('bin','bin'),('pbin','pbin'),('basket','basket'));F.p(r,3,4.4,'recln',TC);F.p(r,2,7.4,'ws_vac');F.p(r,1,6.6,'on_sid');F.top(len(F.L),'tu_rad');F.l(r,4.6,5.6,'ws_lgt',None);F.l(r,6.8,5.0,'ko_cei')
    r='tc0';F.p(r,2,-3.45,'ap_crt');F.m(r,-2.85,1.60,'binre',-90)
    F.paint('mech','#d8dcd8');F.S['mech.2']=['paint','#7fa6ad'];F.paint('hall0','#dfe0db');F.S['hall0.1']=['paint','#d9b25a'];F.paint('stor','#dfe0db');F.paint('tnk','#cfd9dc');F.paint('work','#e4dfd2');F.floor(mech='concr',hall0='polconc',stor='concr',tnk='concr',work='polconc')
# ------------------------------------------------------------------ level 1: lobby, café, playroom
def f1(F):
    landing(F,1);r='lob';F.p(r,0,0,'gy_fal');F.m(r,-3.1,6.0,'gy_aqu');F.m(r,5.0,6.0,'gy_sof',180,TL);F.m(r,5.0,4.35-.0,'rugr2',0,GD);F.m(r,3.85,4.55,'gy_arm',35,GD);F.p(r,0,-3.35,'on_dsk',OK);k=len(F.L);F.top(k,'lap',-.3,0,180);F.top(k,'fltuy',.5);F.m(r,7.35,4.3,'jard') if 'jard' in SZ else None;F.p(r,1,4.9,'ppalm');F.m(r,-7.2,7.05,'gy_arm',150,GD);F.m(r,0,7.15,'dmat')
    None
    for x in(-5.4,0.,5.0):F.l(r,x,5.6,'gy_chd')
    for x in(-2.7,2.7):F.l(r,x,4.6,'ko_rin')
    r='mail';F.p(r,0,-6.90,'ko_par');F.hw(r,3,1.75,1.5,'ph_box');F.m(r,-7.35,.9,'gy_rob',70);F.m(r,-7.35,1.75,'gy_rob',80);F.l(r,-6.3,0,'ko_cei');F.l(r,-6.3,2.2,'ko_cei')
    F.l('pas',-5.2,-2.2,'ko_cei')
    r='wc1';F.p(r,1,-2.9,'toilet');F.p(r,2,-7.3,'psink');F.hw(r,2,-7.3,1.62,'on_mir');F.hw(r,0,-6.5,1.25,'towbar');F.l(r,-6.9,-2.2,'ko_cei')
    r='cafe';F.run(r,2,-4.45,['kbase','ksink','kdish','kdraw','kbase','fridge'],TL);k=len(F.L);F.top(k-1,'kc_esp',0,0,0,None,.90);F.top(k-3,'kc_esp',0,0,0,None,.90);F.top(k-2,'tierc',0,0,0,None,.90);F.hw(r,2,-3.9,1.85,'shelfo',OK);F.hw(r,2,-1.5,1.85,'shelfo',OK)
    t=F.m(r,-2.25,-5.45,'on_isl',180,OK);F.top(t,'crois',-.65);F.top(t,'ccake',-.15);F.top(t,'oa_dat',.32);F.top(t,'donut',.75)
    for x in(-2.9,-2.25,-1.6):F.m(r,x,-6.25,'on_stl',0,OK)
    for i,(x,z) in enumerate(((-6.9,-6.75),(-6.9,-4.75),(-5.05,-6.9),(.75,-6.8))):F.m(r,x,z,'no_caf');F.top(len(F.L),('cg_mug','pdais','tu_tea','cg_mug')[i]);F.m(r,x-.70,z,'gy_chr',90,(TC,GR,VI,GD)[i]);F.m(r,x+.70,z,'gy_chr',-90,(GR,VI,GD,TC)[i]);F.l(r,x,z,'gy_pen')
    F.l(r,-2.9,-4.9,'ko_cei');F.l(r,-1.4,-4.9,'ko_cei');F.l(r,-2.4,-6.8,'ko_cei')
    r='kid';F.p(r,2,3.4,'cubby');F.p(r,2,6.95,'tw_pup');F.m(r,4.9,-6.3,'ktable');F.seats(r,4.9,-6.3,'kchair',((-.55,0,90),(.55,0,-90),(0,.55,180)));F.p(r,1,-7.05,'toych');F.top(len(F.L),'bear');F.m(r,7.2,-6.8,'rhorse',-40);F.m(r,5.2,-5.2,'rugsun4');F.m(r,6.9,-5.3,'sv_bag',30);F.p(r,1,-4.02,'dollh');F.l(r,3.8,-5.6,'ko_rin');F.l(r,6.6,-5.6,'ko_rin')
    r='bik'
    for z,c in((1.0,TC),(1.75,TL),(2.5,GD)):F.m(r,7.03,z,'bikea',-90,c)
    F.m(r,6.95,-1.75,'mot_scoot',-90,'#8fb8ba');F.m(r,6.95,-2.75,'mot_ebike',-90,GD) if SZ['mot_ebike'][2]<2.1 else None;F.p(r,1,1.55,'cg_skb');F.p(r,1,-1.9,'ko_foo');F.l(r,6.2,-1.8,'ko_cei');F.l(r,6.2,1.8,'ko_cei')
    for x in(-2.6,2.6):F.m('porch',x,10.3,'moliv');F.l('porch',x,9.4,'ko_cei')
    for x in(-6.3,-.4):F.m('btr',x,-9.6,'bistro');F.m('btr',x-.72,-9.6,'gy_chr',90,GR);F.m('btr',x+.72,-9.6,'gy_chr',-90,GR)
    F.l('btr',-3.2,-9.4,'ko_cei')
    F.paint('lob','#efe6d6');F.S['lob.0']=['slats',None];F.paint('mail','#e4d3b4');F.paint('pas','#2f6f78');F.paint('wc1',['kitkat','#cfe0de']);F.paint('cafe','#f1ebdd');F.S['cafe.2']=['kitkat','#bcd6d4'];F.S['cafe.3']=['paint','#d39a78'];F.paint('kid','#f3efe4');F.S['kid.1']=['paint','#f0cf82'];F.S['kid.2']=['paint','#a9cdd0'];F.paint('bik','#e4e5e2')
    F.floor(lob='terraz',mail='terraz',pas='terraz',wc1='hexa',cafe='w_oak',kid='linol',bik='rubber')
# ------------------------------------------------------------------ level 2: gym, snow, heat
def f2(F):
    landing(F,2);r='gal';F.p(r,3,2.0,'on_bnc');F.hw(r,3,2.0,1.65,'a_delaw');F.hw(r,3,-2.0,1.65,'a_genera');F.m(r,-7.3,-1.6,'plinth');F.top(len(F.L),'ko_moo');F.m(r,-6.4,1.4,'rugr2',0,VI);F.m(r,-7.25,2.5,'gy_arm',120,VI);F.l(r,-6.3,-1.8,'ko_cei');F.l(r,-6.3,1.8,'ko_rin')
    r='gym'
    for x in(-7.2,-6.1):F.m(r,x,-6.6,'gm_tmil',180)
    F.m(r,-5.0,-6.8,'gm_bike',180);F.m(r,-4.1,-6.8,'gm_bike',180);F.m(r,-2.9,-6.5,'gym_row',0);F.p(r,2,-4.3,'gm_dumb');F.p(r,2,-2.9,'gym_kbr');F.hw(r,2,-1.3,1.25,'gym_mir');F.m(r,-1.3,-4.6,'ws_mat',0,TL);F.m(r,-1.3,-3.85,'ws_mat',0,GD);F.p(r,3,-6.9,'gym_bal',BL_)
    for x in(-6.6,-4.0,-1.4):F.l(r,x,-5.5,'ko_rin')
    r='snow';F.m(r,1.15,-6.85,'gy_snw',20);F.m(r,2.95,-6.95,'gy_snw',160);F.p(r,2,1.25,'gy_ice');F.p(r,2,3.0,'gy_ice');F.m(r,2.1,-5.95,'gy_sld',70);F.l(r,1.2,-5.2,'ko_cei');F.l(r,2.9,-5.2,'ko_cei')
    r='sau';F.p(r,0,6.0,'wl_ben');F.p(r,3,-4.9,'wl_sto');F.top(len(F.L),'wl_buc') if C['wl_buc']['k']=='f' else F.m(r,7.2,-6.2,'wl_buc',0);F.l(r,5.2,-5.0,'lf_cei');F.l(r,6.9,-4.2,'lf_cei');F.hw(r,2,7.3,1.6,'wl_tim') if 'wl_tim' in SZ else None
    r='chg';F.p(r,3,.12,'tc_lok');F.p(r,3,-2.78,'rc_shw');F.p(r,3,-1.35,'toilet');F.p(r,1,-1.75,'psink');F.hw(r,1,-1.75,1.62,'on_mir');F.p(r,1,-2.75,'hamper');F.l(r,6.2,-2.2,'ko_cei');F.l(r,6.2,.2,'ko_cei')
    r='lib';F.p(r,1,2.3,'booktall',OK);F.m(r,7.3,1.75,'beanb',-60,GD);F.m(r,7.2,2.75,'beanb',-120,TL);F.l(r,6.4,2.2,'ko_cei')
    F.paint('gal','#e7dfd2');F.paint('gym','#dfe5e4');F.S['gym.2']=['paint','#2f6f78'];F.paint('snow','#eaf3f8');F.S['snow.2']=['kitkat','#d6e8f0'];F.paint('sau',['slats',None]);F.paint('chg',['square','#d8e2dc']);F.paint('lib','#e4d3b4')
    F.floor(gal='terraz',gym='rubber',snow=['polconc','#f4f8fb'],sau='w_oak',chg='hexa',lib='w_oak')
BL_='#5d7a9c'
# ------------------------------------------------------------------ level 3: perfume and kites
def perfume(F,s,n):
    s.p('s',2,-1.75,'gy_prf');s.m('s',-1.75,-4.75,'gy_arm',0,GD);s.p('s',3,-6.6,'on_shl');k=len(F.L)
    for i,y in enumerate(YS(F)):F.on(k,-.26,y,0,('perfum','ct_jarf','perfum','basket')[i],0);F.on(k,.26,y,0,('ct_jarf','perfum','fltul','bookr')[i],0)
    s.p('s',1,-6.6,'gy_con',SD);F.top(len(F.L),'gy_vas');s.m('s',-1.9,-5.9,'rugr2',0,GD);s.l('s',-1.9,-5.6,'gy_pen');s.p('s',0,-1.9,'lemont' if 'lemont' in SZ else 'mlemt')
def kite(F,s,n):
    t=s.m('s',-1.95,-5.75,'sc_tab');s.m('s',-2.4,-5.05,'sc_stl',180);s.m('s',-1.5,-5.05,'sc_stl',180);s.p('s',2,-2.0,'gy_spl');s.hw('s',3,-5.6,1.75,'gy_kit');s.p('s',1,-6.6,'gy_spl');s.p('s',3,-7.0,'st_flt' if 'st_flt' in SZ else 'pcrate');s.l('s',-1.95,-5.75,'ko_rin')
def f3(F):
    landing(F,3);half(F,3,0,GD,SD,art=('a_lilies','a_redbou'),work=perfume);half(F,3,1,TC,GR,sofa=('ko_sof',TL),rug=('rugr4','#c9b08a'),art=('a_ferry','a_graywe'),work=kite,plant='pmonst')
    F.paint('ws3','#e6d9c4');F.paint('es3','#d8e6e6')
# ------------------------------------------------------------------ level 4: a family with a science corner
def science(F,r,n):
    F.p(r,2,-.55,'ko_dsk',OK);F.p(r,2,.9,'ko_dsk',OK);F.m(r,-.55,-4.35,'officec',0,TL);F.m(r,.9,-4.35,'officec',0,TC);F.p(r,3,-6.75,'on_shl');k=len(F.L)
    for i,y in enumerate(YS(F)):F.on(k,-.26,y,0,('books','bookr','micro2','bookr2')[i],0);F.on(k,.26,y,0,('books','bookr2','booken','bookr')[i],0)
    F.m(r,1.6,-6.7,'gy_scp',160);F.p(r,1,-7.15,'gy_nst',WH);F.top(len(F.L),'micro2');F.m(r,.6,-5.9,'rugr2',0,VI);F.p(r,2,2.15,'on_sid');F.top(len(F.L),'globew');F.l(r,.6,-5.6,'ko_rin')
def kids(F,r,n):
    F.p(r,2,7.25,'bunk');F.p(r,1,-6.55,'dresser',OK);F.top(len(F.L),'bear',-.3);F.p(r,2,3.6,'toych');F.m(r,5.3,-6.0,'rugrb');F.m(r,6.9,-6.75,'beanb',-150,GD);F.m(r,4.6,-6.7,'ktable');F.m(r,4.05,-6.7,'kchair',90);F.m(r,5.15,-6.7,'kchair',-90);F.l(r,5.4,-5.6,'th_cei')
def f4(F):
    landing(F,4);whole(F,4,TL,GR,sofa=('gy_sof',GR),art=('a_wave','a_orchrd','a_apples','a_rialto','a_bridge','a_marsei'),study=science,second=kids);F.paint('fn4','#f0dfb0');F.paint('fs4','#c9d9da')
# ------------------------------------------------------------------ level 5: the garden in the open air
def f5(F):
    landing(F,5);r='gn';F.p(r,2,0,'gy_fal');F.m(r,-2.6,-6.2,'mr_day',20);F.m(r,3.0,-6.4,'on_bnc',0)
    for x,z in((-6.9,-7.1),(6.9,-7.1),(-4.6,-4.4),(4.6,-4.4)):F.m(r,x,z,'jard')
    r='gs';F.m(r,-3.6,6.2,'cg_day',10);F.m(r,.9,6.2,'odine');[F.m(r,.9+a,6.2+b,'gy_chr',c,GR) for a,b,c in((-.5,-.72,0),(.5,-.72,0),(-.5,.72,180),(.5,.72,180))];F.m(r,5.0,6.2,'pk_chs',90);F.p(r,0,-2.4,'plntb2');F.p(r,0,2.4,'plntb2');F.p(r,0,0,'trellis')
    for x,z in((-7.0,7.3),(7.0,7.3),(-6.6,4.4),(6.6,4.4)):F.m(r,x,z,('ppalm','moliv')[z<5])
    F.m('gw5',-7.3,2.0,'moliv');F.m('ge',7.3,2.0,'moliv');F.p('gw5',3,-2.0,'plntb2');F.p('ge',1,-2.0,'plntb2')
    for r,x,z in(('gs',-4.,5.9),('gs',.9,6.2),('gs',5.,5.9),('gn',-3.6,-5.9),('gn',3.6,-5.9),('gw5',-6.3,0),('ge',6.3,0)):F.l(r,x,z,'gy_pen' if z==6.2 else 'ko_cei')
# ------------------------------------------------------------------ level 6: three generations
def long(F,r,n):
    for x in(-6.4,-3.9):
        t=F.m(r,x,5.9,'gy_din');F.top(t,('oa_dat','salad')[x>-5],-.5);F.top(t,'eg_cof' if x<-5 else 'bread',.4)
        for a in(-.62,0,.62):F.m(r,x+a,5.12,'gy_chr',0,PL);F.m(r,x+a,6.68,'gy_chr',180,PL)
        F.l(r,x,5.9,'gy_chd')
    F.p(r,0,-.2,'ko_sof',PL);F.m(r,-.2,5.4,'rugr4',0,'#c9a98a');F.m(r,-.2,5.4,'gy_tab');F.p(r,3,5.5,'gy_con',GD);F.top(len(F.L),'tv');F.m(r,-1.6,6.4,'gy_arm',150,GD);F.p(r,0,2.7,'ptree');F.l(r,0,5.4,'ko_rin');F.l(r,2.6,4.2,'ko_cei')
def grand(F,r,n):
    F.p(r,2,.2,'on_so2',GR);F.p(r,3,-6.4,'rocker');F.m(r,.4,-5.4,'rugr2',0,GR);F.m(r,.4,-5.3,'on_cof');F.top(len(F.L),'tu_chs');F.p(r,1,-7.1,'on_sid');F.top(len(F.L),'tu_rad');F.p(r,2,2.0,'pfern');F.l(r,.6,-5.5,'ko_rin')
def f6(F):
    landing(F,6);whole(F,6,PL,SD,art=('a_teapot','a_lute','a_boating','a_rouen','a_olive','a_calmse'),living=long,study=grand,tab='ko_din',chairs=4);F.paint('fs6','#dfe3cf')
# ------------------------------------------------------------------ level 7: a city on a table; all that glitters
def city(F,s,n):
    s.m('s',-1.9,-5.75,'gy_cty',180);s.p('s',2,-1.6,'st_drf' if 'st_drf' in SZ else 'desk');s.p('s',3,-6.7,'ri_bks');k=len(F.L);books(F,k);s.p('s',1,-6.7,'steelsh');F.fill(len(F.L),STEEL,('pcrate','pcrate'),('bin','bin'),('basket','basket'),('pbin','pbin'));s.l('s',-1.9,-5.75,'ko_rin')
def gold(F,s,n):
    s.p('l',0,-2.55,'gy_sof',GD);s.m('l',-2.55,5.75,'rugr4',0,'#c9a24a');s.m('l',-2.6,5.75,'gy_tab');s.p('l',3,6.3,'gy_con',GD);F.top(len(F.L),'gy_vas');s.hw('l',3,5.0,1.05,'gy_mir');s.m('l',-7.2,4.3,'gy_arm',40,GD);s.m('l',-6.9,6.7,'jard');s.l('l',-2.6,5.6,'gy_chd');s.l('l',-6.3,5.5,'gy_chd');s.m('l',-4.7,6.6,'gy_arm',160,SD)
def dress(F,s,n):
    s.p('s',2,-2.0,'closet');s.hw('s',3,-4.4,1.05,'gy_mir');s.p('s',3,-6.7,'wardr',GD);s.p('s',1,-6.5,'shoecb') ;s.m('s',-1.9,-5.9,'gy_nst',0,GD);s.m('s',-1.2,-6.6,'gy_arm',-150,GD);s.l('s',-1.9,-5.7,'gy_pen')
def f7(F):
    landing(F,7);half(F,7,0,VI,WH,sofa=('ko_sof',VI),art=('a_bridge','a_venice'),work=city);half(F,7,1,GD,GD,art=('a_lion','a_sculls'),living=gold,work=dress,bed=('on_bd1',GD));F.paint('ws7','#dfe2e6');F.paint('el7','#e8cf96');F.paint('em7','#ecdcb8')
# ------------------------------------------------------------------ level 8: the car in the living room
def car(F,r,n):
    F.m(r,1.25,5.75,'rugr4',0,'#4a5560');F.m(r,1.25,5.75,'car_micro',55,TC);F.m(r,-2.35,5.55,'gy_sof',90,SD);F.m(r,-6.6,5.6,'gm_pool' if 'gm_pool' in SZ else 'odine',90);F.p(r,0,-3.9,'ri_bks');books(F,len(F.L));F.hw(r,0,-.9,1.7,'cg_whl' if 'cg_whl' in SZ else 'a_wave');F.p(r,0,2.9,'gy_con',DK);F.top(len(F.L),'tu_rad')
    F.l(r,1.25,5.75,'gy_chd');F.l(r,-2.8,4.6,'ko_cei');F.l(r,-6.6,5.6,'gy_pen')
def shop(F,r,n):
    F.p(r,2,-.1,'ws_ben');F.hw(r,2,-.1,1.72,'ws_pbt');F.p(r,2,1.9,'ws_brl');F.p(r,3,-6.5,'steelsh');F.fill(len(F.L),STEEL,('pcrate','pcrate'),('ws_rob','bin'),('pbin','pbin'),('basket','basket'));F.m(r,.6,-6.2,'mot_scoot',60,TC);F.m(r,.4,-4.75,'sc_stl',0);F.l(r,.6,-5.6,'ws_lgt',None)
def f8(F):
    landing(F,8);whole(F,8,TC,DK,art=('a_stars','a_shore','a_harvest','a_pines','a_lgeorg','a_vethe'),living=car,study=shop);F.paint('fs8','#dcdcd6');F.floor(fs8='polconc',fl8='polconc')
# ------------------------------------------------------------------ level 9: musicians
def music(F,r,n):
    F.m(r,.9,5.75,'grandp',-50);F.m(r,-1.6,6.6,'or_cel',150);F.m(r,-2.3,4.3,'cs_hrp',20);F.m(r,-6.6,5.75,'gy_arm',90,VI);F.m(r,-5.6,6.7,'gy_arm',110,VI);F.m(r,-6.3,4.5,'gy_arm',60,GD);F.m(r,.7,5.6,'rugr4',0,PL);F.p(r,0,.4,'ri_bks');books(F,len(F.L));F.p(r,0,-3.7,'or_std') if 'or_std' in SZ else None;F.p(r,0,2.9,'ptree');F.l(r,.8,5.6,'gy_chd');F.l(r,-3.2,5.4,'ko_rin');F.l(r,-6.5,5.6,'gy_pen')
def studio(F,r,n):
    F.p(r,2,-.1,'el_con');F.m(r,-.1,-5.05,'officec',0,DK);F.p(r,3,-6.6,'el_2ti');F.m(r,.3,-6.75,'el_cnd',200);F.p(r,1,-7.15,'on_sid');F.top(len(F.L),'moonl');lit(F);F.m(r,.6,-6.0,'rugr2',0,PL);F.l(r,.6,-5.6,'ko_rin')
def drums(F,r,n):
    guest(F,r,n);F.m(r,4.75,-6.65,'el_edr',150)
def f9(F):
    landing(F,9);whole(F,9,VI,TL,art=('a_lute','a_fbat','a_hunter','a_redbou','a_mongar','a_delaw'),living=music,study=studio,second=drums);F.paint('fl9','#d9d2e2');F.paint('fs9','#46506a')
# ------------------------------------------------------------------ level 10: the club
def f10(F):
    landing(F,10);r='sky';F.m(r,-5.3,5.0,'gy_sof',0,TL);F.m(r,-5.3,6.3,'gy_tab');F.m(r,5.3,5.0,'gy_sof',0,GD);F.m(r,5.3,6.3,'gy_tab');F.m(r,-2.9,6.9,'gy_arm',-160,GD);F.m(r,2.9,6.9,'gy_arm',160,TL);t=F.p(r,0,.2,'on_isl',OK);F.top(t,'gy_vas',-.7);F.top(t,'oa_dat',.2);F.top(t,'eg_cof',.7)
    for x in(-5.3,0,5.3):F.l(r,x,5.7,'gy_chd')
    r='astr';F.m(r,-7.0,1.2,'gy_scp',-110);F.p(r,3,1.95,'on_shl');books(F,len(F.L));F.m(r,-7.2,2.7,'gy_arm',130,VI);F.p(r,0,-7.0,'on_bnc');F.hw(r,0,-7.0,1.65,'a_stars');F.l(r,-6.3,1.2,'ko_rin')
    r='pan';F.run(r,1,-3.28,['kbase','ksink','kdish'],TL);F.top(len(F.L)-2,'kc_esp',0,0,0,None,.90);F.p(r,0,-6.38,'fridge',TL);F.l(r,-6.3,-2.2,'ko_cei')
    r='din'
    for x in(-5.75,-2.75):
        t=F.m(r,x,-5.75,'gy_din');F.top(t,'plates',-.5,.1);F.top(t,('salad','oa_dat')[x>-4],.2);F.top(t,'fltuy',.7)
        for a in(-.62,0,.62):F.m(r,x+a,-6.53,'gy_chr',0,GR);F.m(r,x+a,-4.97,'gy_chr',180,GR)
        F.l(r,x,-5.75,'gy_chd')
    F.p(r,2,-2.6,'gy_con',GD);F.top(len(F.L),'eg_cof');F.p(r,2,-.4,'jard');F.hw(r,2,-2.6,1.75,'a_harvest')
    r='cin';F.hw(r,3,-5.6,1.55,'pscreen')
    for z in(-6.75,-4.55):F.m(r,4.0,z,'bk_rec',90,PL)
    F.p(r,2,1.9,'gm_popc');F.p(r,0,1.8,'pm_gam');F.p(r,0,6.6,'pm_gam');F.m(r,6.2,-5.6,'rugr2',0,PL);F.m(r,6.2,-4.1,'beanb',60,VI);F.m(r,5.7,-7.0,'beanb',110,GD);F.l(r,2.2,-5.6,'sl_cei' if 'sl_cei' in SZ else 'ko_cei');F.l(r,6.0,-5.6,'ko_cei')
    r='wc10';F.p(r,3,-2.9,'toilet');F.p(r,0,5.4,'psink');F.hw(r,0,5.4,1.62,'on_mir');F.p(r,1,-1.9,'hamper');F.l(r,6.3,-2.2,'ko_cei')
    r='mus';F.p(r,1,1.95,'piano');F.m(r,5.65,1.95,'pstool');F.m(r,7.25,.1,'el_syn',-60);F.m(r,7.3,2.7,'gy_arm',-130,GD);F.l(r,6.3,1.2,'ko_rin')
    r='bs10';F.m(r,-3.4,9.0,'mr_day',0);F.m(r,3.4,9.0,'mr_day',0);F.l(r,-3,9.0,'ko_cei');F.l(r,3,9.0,'ko_cei')
    F.paint('sky','#efe6d6');F.S['sky.0']=['slats',None];F.paint('astr','#2f3a5a');F.paint('pan',['kitkat','#cfe0de']);F.paint('din','#e4d3b4');F.S['din.3']=['paint','#7d8f6a'];F.paint('cin','#8a6a92');F.paint('wc10',['kitkat','#d9b7a6']);F.paint('mus','#e4dcd0')
    F.floor(sky='terraz',astr='w_walnut',pan='hexa',din='w_oak',cin='plush',wc10='penny',mus='w_oak')
def f11(F):
    landing(F,11);r='rn'
    for x in(-6.6,-5.6,5.6,6.6):F.m(r,x,-6.6,'slounge',180,(TL,GD)[int(x)%2])
    F.p(r,2,2.6,'on_bnc');F.p(r,2,-2.6,'on_bnc')
    r='rs';F.m(r,-4.4,6.0,'tc_cab',180);F.m(r,0,6.3,'odine');[F.m(r,a,6.3+b,'gy_chr',c,TL) for a,b,c in((-.5,-.72,0),(.5,-.72,0),(-.5,.72,180),(.5,.72,180))];F.m(r,4.4,6.0,'tc_cab',180);F.p(r,0,0,'gy_con',GD);F.top(len(F.L),'oa_dat')
    for r,x,z in(('rs',-7.2,4.3),('rs',7.2,4.3),('rn',-7.2,-4.3),('rn',7.2,-4.3)):F.m(r,x,z,'jard')
    F.m('rw',-7.2,0,'gy_scp',-90);F.m('re',7.3,1.5,'moliv')
FF={n:globals()[f'f{n}'] for n in range(12)}
def balcony(F,n):
    if n in(4,6,8,9):r=f'bs{n}';F.m(r,-1.0,9.1,'odine');[F.m(r,-1.0+a,9.1+b,'gy_chr',c,GR) for a,b,c in((-.5,-.72,0),(.5,-.72,0))];F.m(r,2.6,9.2,'slounge',25,GD);F.l(r,-1.,9.,'ko_cei');F.l(r,3.8,9.,'ko_cei')
    if n in(3,7):
        for r,s in((f'bw{n}',-1),(f'be{n}',1)):F.m(r,s*1.5,9.0,'bistro');F.m(r,s*1.5-.72,9.0,'gy_chr',90,GR);F.m(r,s*1.5+.72,9.0,'gy_chr',-90,GR);F.l(r,s*3.,9.,'ko_cei')
def run(p):
    F=Fit(p);M=F.M;L=TW.PARTS[p]
    for n in L:FF[n](F);balcony(F,n)
    I=F.I;skip=[(I[f'lh{n}'],I[f'lc{n}']) for n in L];out={};only=[]
    for a,b,p0,p1,*_ in M.PLAN['doors']:
        i,j=F.R[a][0],F.R[b][0];pr=(a,b)
        if a>=M.EXT or b>=M.EXT:out[pr]=('drgla','=#2e2a26');continue
        if i[:2]=='lh' and j[:2] in('st','tc') or i[:2]=='lh' and j[0]=='s' and j[1:].isdigit():out[pr]=('drfir','#8f979a')
        elif i=='lh0' or i in('hall0','tnk'):out[pr]=('drfir','#d9b25a')
        elif i[:2]=='lh' and j[:2] in('fe','wk','ek'):out[pr]=('drpan',(TL,GD,TC,VI,GR,PL)[(int(j[2:])*2+(j[0]=='e'))%6]);only.append(pr)
        elif j in('snow','sau') or i=='sau':out[pr]=('drgla','=#c08a58')
    F.doors(('drgla','=#2e2a26'),('drgla','=#2e2a26'),('drfla',OK),skip=skip,only=only,extra=out)
    cov=F.S;W0=dict(fe='#efe6d6',fl='#f1ebdd',fk='#f1ebdd',fh='#e9dfcf',fm='#e3dccf',fn='#dfe3da',fs='#e8e2d2',wk='#efe9dc',wl='#efe6d6',wh='#e9dfcf',wm='#e3ddd0',ws='#e8e2d2',ek='#efe9dc',el='#ece7da',eh='#e9dfcf',em='#dcd9cf',es='#e8e2d2')
    for q in F.R[:M.EXT]:
        r=q[0];k=r.rstrip('0123456789');d=r[len(k):]
        if d and k in W0 and f'{r}.0' not in cov:F.paint(r,W0[k])
        if d and k in('fb','fx','wb','eb','fu'):n=int(d);F.paint(r,[('square','kitkat','penny','zellige','subway')[(n+(k=='fx'))%5],('#e6ebe4','#c3d8d6','#e9ddd0','#cfdde0','#efe9dc')[(n+(k[1]=='x'))%5]]);F.S[r+'.5']=[('hexa','terraz','penny')[n%3],None]
        if k in('st','s','tc') and d:F.paint(r,'#e6e4dd');F.S[r+'.5']=['concr',None]
        if k=='lc':F.paint(r,'#b9a98a');F.S[r+'.5']=['nero',None]
        if k=='lh':F.paint(r,'#e9dcc3') if f'{r}.0' not in cov else None;F.S[r+'.5']=['terraz',None]
        if k=='fe' or k in('wk','ek'):F.S[r+'.5']=['terraz',None]
        if r+'.5' not in cov:F.S[r+'.5']=[('w_oak','w_oak','w_walnut')[(int(d) if d else 0)%3],None]
        F.S[r+'.4']=['paint','#e6e2d9'] if r!='astr' else ['paint','#232c52']
        for e in range(4):F.S.setdefault(f'{r}.{e}',['paint','#efe9dc'])
    for q in F.R[M.EXT:]:F.S[q[0]+'.5']=['limest','#cdbfa8']
    for k,v in F.S.items():   # big windows and pale floors: the paint is a shade deeper, so that nothing is blinding
        if isinstance(v,list) and v[0]=='paint' and v[1] and not k.startswith('ext') and k[-2:]!='.4':F.S[k]=['paint','#'+''.join('%02x'%round(int(v[1][i:i+2],16)*.87) for i in(1,3,5))]
    F.S.update({'ext.0':['stucco','#cbb999'],'ext.1':['stucco','#b89f7c'],'ext.2':['concr','#c9c0ae'],'ext.3':['limest','#a89a84'],'ext.4':['paint','#f7f4ec'],'ext.6':['concr',None]});F.save()
