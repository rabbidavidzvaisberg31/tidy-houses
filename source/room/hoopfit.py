"""The furnishing of the ring apartment building, one function for each level; start_hoop.py and so on call run('')."""
import hoop as TW
from startlib import *
from towerfit import Fit as _Fit,SZ,C
OK,WH,SG,YL,TQ,CL,BL,PK,DK='#e9d2ac','#ffffff','#c3cdb9','#e5b84e','#8fb8ba','#c97f5e','#5d7a9c','#e2b9ae','#4a5560'
class Fit(_Fit):
    def __init__(s,p):House.__init__(s,'hoop'+p);s.p_=p;s.I={q[0]:i for i,q in enumerate(s.R)};s.x={}
    def many(s,r,id,at,t=None,yaw=0):
        for i,q in enumerate(at):s.m(r,q[0],q[1],id,q[2] if len(q)>2 else yaw,t[i%len(t)] if isinstance(t,list) else t)
    def fill(s,k,ys,*rows,z=0):   # things side by side on the boards of a shelf, from the bottom up
        W_=SZ[s.L[k-1][1]][0]-.10
        for y,q in zip(ys,rows):
            g=(W_-sum(SZ[i][0] for i in q))/len(q);x=-W_/2
            for n,i in enumerate(q):x+=g/2+SZ[i][0]/2;s.on(k,round(x,3),y,z,i,(4,-6,3)[n%3]);x+=SZ[i][0]/2+g/2
    def seats(s,r,x,z,id,at,t=None):   # chairs round a table: dx, dz, yaw
        for a,b,c in at:s.m(r,x+a,z+b,id,c,t)
STEEL=(.13,.64,1.15,1.65)
lit=lambda F:F.L[-1].append(1)
A4=((-.72,-.38,90),(-.72,.38,90),(.72,-.38,-90),(.72,.38,-90))   # two and two at a table that runs front to back
B4=((-.38,-.72,0),(.38,-.72,0),(-.38,.72,180),(.38,.72,180))
def landing(F,n,art=None,thing=None):
    r=f'lh{n}';F.l(r,-9.6,-2.94,'ko_cei');F.l(r,-6.6,-2.94,'ko_cei');F.l(r,-4.1,-2.94,'ko_cei');F.l(f'lc{n}',TW.LX,TW.LZ,'flush')
    F.hw(r,0,-6.62,2.36,'ap_exi');F.p(r,0,-5.80,'exting')
    if art:F.hw(r,0,-9.4,1.6,art)
    if thing:F.p(r,0,-10.7,*thing) if isinstance(thing,tuple) else F.p(r,0,-10.7,thing)
def stairs(F,n):
    F.l(f'st{n}',-5.6,-4.7,'lf_cei');F.l(f'st{n}',-10.6,-4.7,'lf_cei');F.p(f'st{n}',2,-8.2,'ap_hos') if n else None
def slim(F,n):
    F.l(f'sl{n}',16.7,.8,'ko_cei');F.l(f's{n}',15.0+1.9,-1.0+.35,'lf_cei');F.l(f's{n}',17.0,-5.6,'lf_cei');F.hw(f'sl{n}',0,16.24,2.36,'ap_exi')
# ------------------------------------------------------------------ the two kinds of homes
def west(F,n,c,tab='ko_din',kit=None,sofa=('ko_sof',None),bed=('ko_bed',None),rug='rugw',art=(),wd=None,ws=None,tv=1,plant='pfiddle',lamp='ko_lan'):
    q=lambda i:f'{i}{n}';ar=list(art);pic=lambda r,w,u,y=1.6:F.hw(q(r),w,u,y,ar.pop(0)) if ar else None
    r=q('we');F.p(r,3,-1.14,'ko_sho');F.p(r,2,-7.98,'ko_ben',OK);F.top(len(F.L),'ko_sli',-.3,0,0,None,.14) if 0 else F.m(r,-8.80,-.62,'ko_sli',160);F.l(r,-8.1,-1.14,'ko_cei');F.m(r,-8.08,-1.62,'dmat')
    r=q('wp');F.l(r,-10.6,-1.14,'ko_cei');F.l(r,-13.4,-1.14,'ko_cei');pic('wp',0,-10.6);F.hw(r,2,-11.5,1.45,'ko_doo')
    r=q('wk');F.run(r,0,-14.87,['kbase','ksink','kdish','kdraw'],kit);F.p(r,3,-5.69,'fridge',kit);F.p(r,3,-4.92,'kbase',kit);g=F.p(r,3,-4.23,'krange',kit);F.hw(r,3,-4.23,2.10,'khood');F.p(r,3,-3.54,'kdraw',kit);F.top(len(F.L),'kc_ric',0,0,0,None,.90);F.p(r,3,-2.69,'ko_kim')
    F.hw(r,3,-4.98,1.80,'kup',kit);F.hw(r,3,-3.50,1.80,'kup',kit);F.top(g-1,'kc_ket',-.1,.05,0,None,.90)
    t=F.m(r,-13.62,-4.30,tab,90,OK);F.top(t,'kc_dut',0,0);F.top(t,'bowls' if 'bowls' in SZ else 'plates',.45,.12);F.seats(r,-13.62,-4.30,'ko_chr',A4,c[0]);F.l(r,-13.62,-4.30,lamp);F.l(r,-12.4,-4.4,'ko_cei');F.l(r,-13.2,-2.7,'ko_cei')
    r=q('wl');F.p(r,3,3.50,*sofa);F.p(r,1,3.50,'ko_tvc',OK)
    if tv:F.top(len(F.L),'tv')
    F.m(r,-9.15,3.50,rug,90,c[1]);F.m(r,-8.95,3.50,'ky_low' if 0 else 'ko_sob',0,OK);F.top(len(F.L),'tu_tea' if 'tu_tea' in SZ else 'teapo',0,0,0,None,.268);F.p(r,1,5.55,'ko_air');F.p(r,3,5.60,plant);F.p(r,3,.65,'booklow',OK);k=len(F.L);F.top(k,'bookr',-.35);F.top(k,'ko_moo',.3);pic('wl',3,3.45,1.75);pic('wl',3,.72,1.55);F.l(r,-9.05,2.0,'ko_cei');F.l(r,-9.05,4.7,'ko_cei');F.m(r,-7.45,1.60,'flamp');lit(F)
    r=q('wb');F.p(r,1,-1.31,'tub');F.p(r,0,-15.62,'toilet');F.p(r,2,-15.62,'psink');F.hw(r,2,-15.62,1.6,'on_mir' if n%2 else 'mirw');F.l(r,-16.0,-1.3,'ko_cei');F.hw(r,0,-16.1,1.3,'towbar') if 0 else None;F.m(r,-16.0,-.62,'bmat',0,c[1])
    r=q('wt');F.p(r,1,.32,'ct_shwr' if n%2 else 'ct_shwr');F.p(r,0,-15.98,'toilet');F.p(r,0,-15.38,'psink');F.hw(r,0,-15.38,1.6,'vn_mir');F.l(r,-15.9,.7,'ko_cei')
    r=q('wm');F.p(r,3,4.60,*bed)
    for z in(3.40,5.80):F.p(r,3,z,'on_nst' if n%2 else 'sidet');F.top(len(F.L),'moonl' if z<4 else 'books2');z<4 and lit(F)
    F.p(r,0,-16.66,'wardr',WH);F.p(r,1,2.85,'mirf');F.p(r,1,5.45,'dresser',OK);F.top(len(F.L),'pc_van',-.3);F.m(r,-16.05,4.0,'rugj2',90);pic('wm',3,4.60,1.75);F.l(r,-15.6,2.6,'ko_cei');F.l(r,-15.6,4.9,'ko_cei')
    (wd or study)(F,n);(ws or guest)(F,n)
def study(F,n):
    r=f'wd{n}';F.p(r,3,3.4,'ko_dsk',OK);F.p(r,1,4.6,'booktall',OK);F.l(r,-12.45,3.0,'ko_cei')
def guest(F,n):
    r=f'ws{n}';F.p(r,3,-4.95,'ko_bdc');F.p(r,1,-3.35,'ko_dsk',OK);F.m(r,-16.3,-3.35,'officec',-90);F.l(r,-16.1,-4.3,'ko_cei')
def east(F,n,c,kit=None,sofa=('sofa2',None),bed=('ko_bed',None),rug='rugg2',art=(),es=None,el=None,ek=None,plant='pmonst'):
    q=lambda i:f'{i}{n}';ar=list(art);pic=lambda r,w,u,y=1.6:F.hw(q(r),w,u,y,ar.pop(0)) if ar else None
    r=q('ee');F.p(r,1,-1.14,'ko_sho');F.p(r,2,-6.05,'ko_ben',OK);F.l(r,-5.95,-1.14,'ko_cei');F.m(r,-6.08,-1.62,'dmat')
    r=q('ep');F.l(r,-3.9,-1.14,'ko_cei');F.l(r,-1.5,-1.14,'ko_cei');pic('ep',0,-3.75);F.hw(r,2,-3.0,1.45,'ko_doo')
    r=q('ek');F.run(r,0,-2.69,['kbase','kdish','ksink','kdraw','kbase'],kit);F.p(r,3,-5.69,'fridge',kit);F.p(r,3,-4.92,'kbase',kit);g=len(F.L);F.p(r,3,-4.23,'krange',kit);F.hw(r,3,-4.23,2.10,'khood');F.p(r,3,-3.54,'kdraw',kit);F.top(len(F.L),'kc_ric',0,0,0,None,.90);F.top(g,'kc_esp',0,0,0,None,.90);F.p(r,3,-2.69,'ko_kim');F.hw(r,3,-4.98,1.80,'kup',kit);F.hw(r,3,-3.50,1.80,'kup',kit);F.l(r,.2,-3.0,'ko_cei');F.l(r,-1.2,-5.0,'ko_cei')
    if ek:ek(F,n)
    else:t=F.m(r,-.95,-3.75,'ko_din',0,OK);F.top(t,'salad',-.1);F.top(t,'plates',.45);F.seats(r,-.95,-3.75,'ko_chr',B4,c[0]);F.l(r,-.95,-3.75,'ko_lan')
    r=q('eb');F.p(r,3,-.74,'ct_shwr');F.p(r,0,1.62,'toilet');F.p(r,0,.92,'psink');F.hw(r,0,.92,1.6,'vn_mir');F.l(r,.9,-1.14,'ko_cei');F.m(r,.75,-.62,'bmat',0,c[1])
    r=q('et');F.p(r,1,.32,'ct_shwr');F.p(r,0,.72,'toilet');F.p(r,0,1.45,'psink');F.hw(r,0,1.45,1.6,'on_mir');F.l(r,.8,.65,'ko_cei')
    r=q('em');F.p(r,2,.95,*bed);F.p(r,3,2.45,'wardr' if 0 else 'dresser',OK);F.top(len(F.L),'books',-.3);F.top(len(F.L)-1,'moonl',.35);lit(F);F.p(r,1,3.55,'mirf');F.l(r,.75,2.6,'ko_cei');F.l(r,.75,4.4,'ko_cei');pic('em',3,2.45)
    if el:el(F,n)
    else:
        r=q('el');F.p(r,1,3.5,*sofa);F.p(r,3,3.5,'ko_tvc',OK);F.top(len(F.L),'tv');F.m(r,-5.2,3.5,rug,90,c[1]);F.m(r,-5.45,3.5,'sidew');F.top(len(F.L),'gamep');F.p(r,3,5.55,'ko_air');F.p(r,1,5.6,plant);pic('el',1,3.5,1.7);F.l(r,-5.1,1.6,'ko_cei');F.l(r,-5.1,4.6,'ko_cei');F.p(r,1,.75,'booklow',OK);F.top(len(F.L),'bookr2',-.3)
    (es or small)(F,n)
def small(F,n):
    r=f'es{n}';F.p(r,1,4.9,'ko_bdc');F.p(r,1,2.0,'ko_dsk',OK);F.m(r,-2.3,2.0,'officec',-90);F.l(r,-1.95,1.6,'ko_cei');F.l(r,-1.95,4.4,'ko_cei')
# ------------------------------------------------------------------ level 0: garage, plant, storage
def f0(F):
    r='lh0';F.l(r,-9.6,-2.94,'ko_cei');F.l(r,-6.6,-2.94,'ko_cei');F.l(r,-4.1,-2.94,'ko_cei');F.l('lc0',TW.LX,TW.LZ,'flush');F.p(r,0,-5.8,'exting');F.p(r,2,-6.6,'ko_ben',DK);F.p(r,2,-5.2,'umbst');F.hw(r,0,-6.62,2.36,'ap_exi');F.hw(r,3,-3.0,2.40,'ap_exi');F.l('st0',-5.6,-4.7,'lf_cei');F.l('st0',-10.6,-4.7,'lf_cei')
    r='garage'
    for x in(-1.0,2.6,6.2,9.8,13.4,17.0):
        for z in(-3.6,1.6):F.l(r,x,z,'ws_lgt',None)
    for x in(3.95,8.95,13.95):F.p(r,0,x-1.02,'evpos')
    F.m(r,-1.0,-5.4,'rc_brk',0);[F.m(r,-1.1+.62*i,3.4,'bikea',12,t) for i,t in enumerate(('#c8453c','#3f7d8c','#e5b84e'))];F.p(r,2,-1.35,'mot_scoot','#8fb8ba') if 0 else F.m(r,1.35,4.95,'mot_scoot',180,'#8fb8ba');F.m(r,2.35-.1,4.95,'mot_scoot',176,'#e2b9ae') if 0 else F.m(r,3.4,4.95,'mot_ebike',180,'#c97f5e');F.p(r,2,4.7,'ap_hos')
    k=F.p(r,2,13.0,'steelsh');F.fill(k,STEEL,('pcrate','pcrate'),('ws_rob','bin','bin'),('pbin','pbin'),('basket','basket'));F.p(r,2,14.0+.6,'ws_brl');F.hw(r,2,16.6,1.45,'cg_bik','#5d7a9c');F.hw(r,3,3.4,1.45,'surfr');F.p(r,3,-.6,'rc_bks') if 0 else None;F.p(r,3,.6,'exting');F.p(r,2,11.9,'exting');F.p(r,2,17.9,'lf_trk')
    r='mech';F.p(r,0,-15.6,'ko_tan');F.p(r,0,-12.95,'ko_tan');F.p(r,1,-3.0,'ko_pum');F.p(r,1,.1,'ko_swi');F.p(r,1,2.75,'ko_pum');F.p(r,2,-12.3,'ws_brl');F.hw(r,2,-12.3,1.62,'ws_pbt');F.p(r,3,4.2,'lf_shl');F.hw(r,3,1.9,1.6,'lf_blu');F.p(r,3,.6,'exting');F.m(r,-14.0,-.6,'sc_stl');[F.l(r,x,z,'ws_lgt',None) for x in(-15.8,-12.8) for z in(-3.6,.2,4.2)]
    r='stor'
    for z in(-1.02,.50,2.02,3.54,5.06):F.p(r,3,z,'ap_cag')
    for z in(.50,2.02,3.54,5.06):F.p(r,1,z,'ap_cag');F.m(r,-7.62,z,'ap_cag',W) if z<4 else None;F.m(r,-6.14,z,'ap_cag',E) if z<4 else None
    F.m(r,-6.9,4.9,'lf_trk',30);F.p(r,2,-6.0,'no_trk');F.p(r,2,-7.6,'cg_tir');[F.l(r,x,z,'ws_lgt',None) for x in(-9.1,-4.9) for z in(-.5,3.6)];F.l(r,-6.9,5.4,'lf_cei')
    F.paint('garage','#b9bcb9');F.S['garage.0']=['paint','#d9b25a'];F.paint('mech','#d8dcd8');F.paint('stor','#dfe0db');F.paint('lh0','#e9dcc3');F.floor(garage='concr',mech='concr',stor='concr',lh0='terraz')
# ------------------------------------------------------------------ level 1: lobby, café, playground
def f1(F):
    n=1;landing(F,1);F.p('lh1',0,-9.4,'on_bnc');F.p('lh1',1,-2.95,'pfiddle');slim(F,1);stairs(F,1)
    r='lob';F.m(r,-8.2,3.4,'rugr4',0,'#cfc6b4');F.m(r,-8.2,3.55,'ko_pin',0);F.m(r,-9.9,3.2,'on_arm',70,SG);F.m(r,-9.6,4.9,'on_arm',130,CL);F.m(r,-6.55,4.5,'on_arm',-120,YL)
    for x,z in((-9.3,1.0),(-4.55,2.2),(.1,3.6)):F.l(r,x,z,'ko_rin')
    F.p(r,0,-5.4,'on_dsk',OK);F.top(len(F.L),'monit',-.35);F.top(len(F.L)-1,'fltuy',.45);F.m(r,-5.4,-1.80+.25,'officec',0) if 0 else None;F.hw(r,0,-5.4,1.72,'tw_pen' if 0 else 'on_rel');F.p(r,2,-1.1,'on_bnc') if 0 else F.m(r,-.55,4.6,'on_so2',180,'#b9a58a');F.m(r,-.55,3.3,'on_cof');F.p(r,3,5.1,'ppalm');F.p(r,2,-6.35+.2,'umbst');F.p(r,2,-3.05,'mlemt');F.p(r,3,.2,'ko_tvc' if 0 else 'plinth');F.top(len(F.L),'ko_moo');F.hw(r,3,.2,1.95,'on_sco') if 0 else None;F.p(r,3,-1.2,'pmonst') if 0 else None;F.m(r,-4.6,5.2,'dmat');F.hw(r,1,-1.05,1.7,'a_stars');F.p(r,1,-1.05,'pr_pst' if 0 else 'on_sid');F.top(len(F.L),'porch');F.hw(r,2,-6.10,1.45,'ko_doo') if 0 else None
    r='off';F.p(r,0,-12.9,'og_sta' if 0 else 'booktall',OK);F.m(r,-15.6,4.75,'desk',180);F.top(len(F.L),'monitw',0,-.12);F.top(len(F.L)-1,'kbm',0,.12);F.m(r,-15.6,4.0,'officec',0);F.p(r,1,4.3,'sc_map');F.p(r,0,-16.6,'kdraw',DK);F.top(len(F.L),'printr',0,0,0,None,.90);F.m(r,-12.7,5.3,'ko_din' if 0 else 'no_caf');F.m(r,-13.45,5.3,'ko_chr',90,YL);F.m(r,-11.95,5.3,'ko_chr',-90,YL);F.hw(r,0,-11.95,1.6,'cork');F.p(r,2,-14.3,'psnake');F.l(r,-15.6,4.5,'ko_cei');F.l(r,-12.8,4.4,'ko_cei');F.hw(r,0,-16.0+.3,1.75,'dclock')
    r='mail';F.p(r,0,-16.05,'ko_par');F.p(r,0,-13.65,'ko_par');F.hw(r,2,-16.1,1.45,'ph_box');F.p(r,2,-12.5,'lf_con');F.top(len(F.L),'tapes' if 0 else 'statn');F.p(r,1,1.6,'lf_trk');F.l(r,-15.6,.4,'ko_cei');F.l(r,-12.9,.4,'ko_cei');F.m(r,-14.3,.6,'rugj1')
    r='sen'
    for x,c in((-15.7,'tu_chs'),(-13.2,'tu_chs')):F.m(r,x,-3.4,'no_caf');F.top(len(F.L),c);F.m(r,x-.72,-3.4,'ko_chr',90,SG);F.m(r,x+.72,-3.4,'ko_chr',-90,SG)
    F.p(r,1,-5.55+.05,'ko_mas');F.p(r,0,-14.4,'sideb');F.top(len(F.L),'sv_can' if 0 else 'tu_tea');F.m(r,-13.2,-5.3,'ko_sob',0,OK);F.m(r,-13.85,-5.3,'ky_zab',90,CL);F.m(r,-12.55,-5.3,'ky_zab',-90,CL);F.p(r,3,-5.2,'ko_rol') if 0 else F.p(r,3,-4.6,'pr_lbk');F.top(len(F.L),'no_acc',-.4);F.top(len(F.L)-1,'bookr',.3);F.p(r,2,-16.5,'ko_air');F.p(r,2,-13.9,'ko_kar') if 0 else F.p(r,2,-14.4,'piano');F.hw(r,3,-4.6,1.65,'a_boating');F.l(r,-15.6,-4.2,'ko_lan');F.l(r,-13.0,-4.2,'ko_lan');F.p(r,2,-12.2,'pfern')
    r='gwc';F.p(r,1,-5.6,'toilet');F.p(r,1,-4.6,'toilet');F.p(r,3,-5.3,'on_van');F.hw(r,3,-5.3,1.6,'on_mir');F.p(r,3,-3.9,'psink');F.hw(r,3,-3.9,1.6,'vn_mir');F.hw(r,1,-3.3,1.15,'rc_chg');F.l(r,-1.5,-3.2,'ko_cei');F.l(r,-1.5,-5.1,'ko_cei');F.p(r,3,-2.8,'hamper')
    r='rec';F.p(r,1,-4.30,'ko_rec');F.p(r,3,-3.15,'ko_foo');F.p(r,3,-4.3,'cg_cr4') if 0 else F.p(r,3,-4.4,'ko_foo');F.l(r,.9,-3.2,'lf_cei');F.l(r,.9,-5.2,'lf_cei');F.p(r,3,-5.6,'exting')
    r='cafe';F.run(r,0,9.0,['kbase','ksink','kdish','kdraw','kbase'],SG);k=len(F.L);F.top(k-4,'kc_esp',0,0,0,None,.90);F.top(k-1,'kc_esp',0,0,0,None,.90) if 0 else F.top(k-1,'tierc',0,0,0,None,.90);F.top(k,'kc_waf',0,0,0,None,.90);F.hw(r,0,9.35,1.85,'shelfo');F.hw(r,0,11.7,1.85,'shelfo',OK);F.p(r,0,12.9,'fridge',SG)
    F.m(r,10.45,3.05,'on_isl',0,OK);k=len(F.L);F.top(k,'cupck',-.7);F.top(k,'crois',-.4);F.top(k,'ccake',0);F.top(k,'donut',.45);[F.m(r,10.45+a,3.78,'on_stl',180,OK) for a in(-.6,0,.6)]
    for i,(x,z) in enumerate(((3.75,4.9),(5.75,5.25),(7.75,4.7),(9.7,5.35),(11.7,5.2))):F.m(r,x,z,'no_caf');F.top(len(F.L),('cg_mug','pdais','fltul','cg_mug','ppink')[i]);F.m(r,x-.68,z,'ko_chr',90,(CL,TQ,YL,PK,BL)[i]);F.m(r,x+.68,z,'ko_chr',-90,(CL,TQ,YL,PK,BL)[i])
    F.p(r,3,4.55,'ko_sof','#8f9a93');F.m(r,13.0,4.3,'on_cof',90);F.p(r,3,2.33,'booklow',OK);F.top(len(F.L),'bookr',-.3);F.top(len(F.L)-1,'booken',.3);F.hw(r,3,2.35,1.6,'a_teapot');F.p(r,1,5.3,'pfiddle');F.p(r,0,2.9,'olive' if 0 else 'polive')
    for x in(3.55,5.6,7.6,9.7,11.7):F.l(r,x,4.95,'bellp')
    F.l(r,9.6,1.9,'ko_cei');F.l(r,12.2,1.9,'ko_cei');F.l(r,4.0,2.2,'ko_cei');F.l(r,13.6,4.3,'ko_cei')
    r='play';F.m(r,12.4,-4.6,'rc_sof',0);F.m(r,3.15,-3.2,'slid7',180);F.m(r,8.6,-4.6,'sl_trn');F.m(r,6.0,-2.6,'ktable');F.seats(r,6.0,-2.6,'kchair',((-.55,0,90),(.55,0,-90),(0,.55,180)));F.p(r,2,8.0,'lr_bin');F.p(r,2,9.6,'dollh');F.p(r,2,11.3,'tw_pup');F.p(r,2,13.2,'cubby');F.m(r,9.2,-1.6,'rugsun4');F.m(r,9.2,-1.7,'rhorse',40);F.m(r,11.4,-1.9,'teepe',-30);F.m(r,4.9,-.7,'on_bnc',90);F.p(r,2,2.9,'ko_ben',YL);F.p(r,3,-1.4,'toych');F.top(len(F.L),'bear');F.m(r,6.6,-5.3,'sv_bag',20)
    for x in(3.8,6.6,9.4,12.2):F.l(r,x,-4.4,'ko_cei');F.l(r,x,-1.3,'ko_cei')
    F.hw(r,1,-3.0,1.7,'th_kit');F.hw(r,3,-3.6,1.75,'th_bir')
    r='fr1';F.m(r,17.6,2.6,'bikea',90,'#5d7a9c');F.m(r,17.6,3.4,'bikea',90,'#c8453c');F.m(r,17.6,4.2,'mot_ebike',90,'#c3cdb9');F.m(r,17.75,5.1,'bikek',90,'#e5b84e');F.p(r,1,3.2,'rc_bks');F.p(r,1,4.8,'ws_brl');F.hw(r,1,4.8,1.6,'ws_pbw');F.l(r,16.7,3.0,'ko_cei');F.l(r,16.7,5.0,'ko_cei');F.hw(r,1,2.9,1.9,'cg_whl') if 0 else None
    r='nar1';[F.m(r,15.9,z,'scoot',-80,c) for z,c in((-5.6,'#c8453c'),(-5.0,'#3f7d8c'),(-4.4,'#e5b84e'),(-3.8,'#8a6f9c'))];F.p(r,3,-1.6,'cg_skb');F.hw(r,3,-2.8,1.35,'cg_skw');F.p(r,1,-1.3,'pramd') if 0 else None;F.l(r,15.5,-1.6,'ko_cei');F.l(r,15.5,-4.6,'ko_cei');F.hw(r,1,-3.2,1.6,'cg_rcd') if 0 else None
    F.l('porch',-6.0,7.6,'ko_cei');F.l('porch',-3.2,7.6,'ko_cei');F.m('porch',-6.25,8.1,'moliv');F.m('porch',-2.95,8.1,'moliv');F.p('estep',0,19.6,'psnake') if 0 else None
    F.paint('lob','#efe9dc');F.S['lob.0']=['slats',None];F.paint('off','#dfe4e0');F.paint('mail',TQ);F.paint('sen','#efdfc4');F.paint('gwc',['kitkat','#b9cbb9']);F.paint('rec','#dfe5da');F.S['rec.0']=['paint','#9bb58a'];F.paint('cafe','#f1ebdd');F.S['cafe.0']=['zelst' if 0 else 'kitkat','#e9e4d6'];F.S['cafe.1']=['paint',CL];F.paint('play','#f3efe4');F.S['play.0']=['paint','#a9cdd0'];F.S['play.3']=['paint','#f0cf82'];F.S['play.1']=['paint','#e2b9ae'];F.paint('fr1','#e4e5e2');F.paint('nar1','#a9cdd0');F.paint('sl1','#efe9dc');F.paint('lh1','#efe9dc')
    F.floor(lob='terraz',off='w_oak',mail='terraz',sen='w_oak',gwc='hexa',rec='polconc',cafe='w_oak',play='w_oak',fr1='rubber',nar1='linol',sl1='terraz')
# ------------------------------------------------------------------ level 2: rooms for everybody
def f2(F):
    landing(F,2,'a_marsei' if 'a_marsei' in SZ else None,'ptree');slim(F,2);stairs(F,2)
    r='gym';F.p(r,1,-3.2,'gm_tmil') if 0 else None
    for z in(-4.4,-3.3,-2.2):F.p(r,1,z,'gm_tmil')
    F.p(r,1,2.6,'gm_bike');F.p(r,1,3.4,'gm_bike');F.p(r,1,4.4,'gym_ell');F.hw(r,3,.2,1.25,'gym_mir');F.hw(r,3,2.05,1.25,'gym_mir');F.hw(r,3,3.9,1.25,'gym_mir');F.p(r,3,5.4,'gym_kbr') if 0 else F.p(r,2,-11.95,'gym_med') if 0 else None;F.p(r,3,-1.3,'gym_kbr');F.p(r,3,-4.9,'gym_cbl');F.p(r,0,-12.6,'gm_dumb');F.p(r,0,-16.55,'gym_med');F.m(r,-14.6,-4.7,'gm_bnch');F.m(r,-14.6,-1.0,'gym_row',0);[F.m(r,-13.2,z,'ws_mat',90,c) for z,c in((.9,TQ),(2.4,CL),(3.9,YL))];F.m(r,-14.9,5.4,'gym_bal',0,BL);F.m(r,-13.2,5.4,'gym_hlf');F.p(r,2,-11.8,'ko_air') if 0 else F.p(r,3,5.6,'ko_air');[F.l(r,x,z,'ko_cei') for x in(-15.6,-13.0) for z in(-4.4,-.6,3.6)];F.hw(r,1,.2,1.9,'tvw');F.p(r,1,.9,'rc_bot') if 0 else None
    r='cor'
    for x in(-1.4,2.4,6.2,10.0,13.4):F.l(r,x,-2.94,'ko_cei')
    for w,u,i in((0,-1.6,'a_lgeorg'),(0,2.65,'a_calmse'),(0,6.4,'a_cypr'),(0,10.6,'a_harvest'),(0,13.95,'a_applbl'),(2,-.5,'a_iris8'),(2,3.4,'a_olive'),(2,7.6,'a_whaler'),(2,13.7,'a_grape' if 'a_grape' in SZ else 'a_hayst')):F.hw(r,w,u,1.62,i)
    F.p(r,2,9.6,'on_bnc');F.p(r,3,-2.9,'pfiddle') if 0 else None
    r='wc2';F.p(r,1,-5.6,'toilet');F.p(r,1,-4.6,'toilet');F.p(r,0,.9,'sc_wst');F.hw(r,0,1.0,1.65,'mirw');F.p(r,3,-4.6,'hamper');F.l(r,-1.4,-5.0,'ko_cei');F.l(r,.9,-5.0,'ko_cei');F.hw(r,2,-1.4,1.6,'a_strawb')
    r='trn';F.p(r,0,4.2,'cn_trn');F.hw(r,1,-5.0,1.9,'tw_rl2');F.hw(r,3,-5.0,1.9,'tw_rl2');F.p(r,2,5.5,'sc_stl');F.p(r,2,2.7,'sc_stl');F.l(r,3.3,-4.6,'lf_pul') if 0 else F.l(r,4.2,-5.4,'ko_cei');F.l(r,4.2,-4.3,'ko_cei');F.hw(r,2,3.0,1.6,'lf_clk')
    r='sew';F.p(r,0,8.4,'sc_tab');k=len(F.L);F.top(k,'st_mac',-.7,0,180);F.top(k,'st_srg',0,0,180);F.top(k,'st_mac',.7,0,180);[F.m(r,8.4+a,-5.05+.05,'sc_stl',0) for a in(-.7,.05,.7)];F.p(r,1,-4.7,'dr_frm',PK);F.p(r,3,-5.0,'steelsh');F.fill(len(F.L),STEEL,('st_yrn','st_yrn'),('bin','bin'),('st_qlt',),('basket','basket'));F.p(r,2,9.6,'st_yrn');F.hw(r,2,7.1,1.6,'cs_tdr' if 0 else 'ws_pbe') if 0 else None;F.l(r,7.4,-5.0,'ko_cei');F.l(r,9.4,-5.0,'ko_cei')
    r='fix';F.p(r,0,12.4,'ws_ben');k=len(F.L);F.top(k,'ws_sol',.5,.1);F.top(k,'ws_rob',.1,.1);F.p(r,3,-4.9,'ws_brl');F.hw(r,3,-4.9,1.6,'ws_pbb');F.p(r,1,-5.1,'ws_chr');F.hw(r,2,11.3,1.5,'ws_pbw');F.p(r,2,13.6,'ws_vac');F.l(r,12.0,-5.0,'ws_lgt');F.l(r,13.8,-5.0,'ko_cei')
    r='stu'
    for z in(-1.0,.10,1.2,2.3,3.4,4.5):F.p(r,1,z,'ko_car',OK);F.m(r,3.35,z,'officec',-90,BL)
    for z in(1.0,2.1,3.2,4.3):F.p(r,3,z,'ko_car',OK);F.m(r,7.3,z,'officec',90,BL)
    F.m(r,5.35,2.7,'sc_tab',90);k=len(F.L);F.top(k,'books',-.6);F.top(k,'lap',.3,.2,180);lit(F) if 0 else None;F.seats(r,5.35,2.7,'ko_chr',((-.78,-.6,90),(-.78,.6,90),(.78,-.6,-90),(.78,.6,-90)),SG);F.p(r,0,7.6,'ko_ven','#c3cdb9');F.p(r,3,-.55,'pfern');[F.l(r,x,z,'ko_cei') for x in(3.6,7.0) for z in(-.8,2.0,4.6)];F.l(r,5.35,2.7,'ko_lan')
    r='cook'
    for w,u0 in((1,.2),(3,.2)):F.run(r,w,u0,['kbase','ksink','kdraw','krange','kbase'],(YL,TQ)[w>1]);F.hw(r,w,u0+.603+.903+.603+.38,2.10,'khood')
    F.p(r,3,5.0,'fridge',WH);F.p(r,1,5.0,'ko_kim');t=F.m(r,11.6,1.6,'lf_isl',90);F.top(t,'kc_mlt',-.45,0,0,None,.92);F.top(t,'lettu' if 'lettu' in SZ else 'salad',.1,.05,0,None,.92);F.top(t,'kc_wok',.5,0,0,None,.92);t=F.m(r,11.6,3.9,'ko_din',90,OK);F.top(t,'kc_pas',-.45);F.top(t,'salad',.1);F.top(t,'bread',.5);F.seats(r,11.6,3.9,'ko_chr',A4,CL);F.p(r,2,13.7,'ko_jas') if 0 else [F.p(r,2,x,'ko_jas') for x in(9.0,9.4,14.2)];F.p(r,0,9.6,'pantry',WH) if 0 else F.p(r,0,9.6,'pshelf');F.p(r,0,13.7,'pshelf');[F.l(r,x,z,'ko_cei') for x in(9.9,13.3) for z in(-.6,2.4)];F.l(r,11.6,1.6,'ko_lan');F.l(r,11.6,3.9,'ko_lan')
    r='fr2';F.p(r,1,4.1,'ko_kar');F.p(r,3,4.0,'ko_sof','#7a4f86');F.m(r,16.75,4.0,'ky_low',90,'#4a3b34');k=len(F.L);F.top(k,'ko_tam',-.3);F.top(k,'soda1',.1,.1);F.top(k,'ko_tam',.4,-.05,30);F.l(r,16.7,4.0,'sv_bal') if C['sv_bal']['s'][1]<.7 else None;F.l(r,16.7,2.4,'ko_cei');F.l(r,16.7,5.5,'ko_cei');F.p(r,0,18.0,'ko_ven','#e2b9ae')
    r='nar2';F.p(r,3,-4.75,'ko_com',OK);F.p(r,3,-2.90,'ko_com',OK);F.m(r,15.25,-5.65,'beanb',20,YL);F.l(r,15.3,-1.4,'ko_cei');F.l(r,15.3,-4.4,'ko_cei');F.p(r,1,-3.5,'sv_fls',CL)
    F.paint('lh2','#e7e3d6');F.paint('gym','#e4e8e6');F.S['gym.0']=['paint','#6f8fa3'];F.paint('cor','#f4f1e9');F.paint('wc2',['kitkat','#d9b7a6']);F.paint('trn','#8fb3c9');F.paint('sew','#ecd9cf');F.paint('fix','#d9dcd6');F.S['fix.0']=['plyb',None];F.paint('stu','#e6e8df');F.S['stu.0']=['paint','#6f8a78'];F.paint('cook','#f3efe4');F.S['cook.1']=F.S['cook.3']=['square','#f4f2ea'];F.paint('fr2','#5b4a86');F.S['fr2.1']=['paint','#3d3566'];F.paint('nar2','#e5b84e');F.paint('sl2','#e7e3d6')
    F.floor(gym='rubber',cor='terraz',wc2='penny',trn='w_oak',sew='w_oak',fix='polconc',stu='w_oak',cook='terrazd',fr2='plush',nar2='w_oak',sl2='terraz')
# ------------------------------------------------------------------ level 3: a garden in the ring; the animator and the cats
def anim(F,n):
    r='wd3';F.p(r,3,1.2,'st_drf');F.p(r,3,2.9,'ko_dsk',OK) if 0 else F.p(r,3,2.85,'desk');k=len(F.L);F.top(k,'monitw',.1,-.05);F.top(k,'st_lbx',-.38,.1);F.m(r,-12.15,2.85,'officec',90,TQ);F.p(r,1,3.9,'st_flt');F.top(len(F.L),'st_mrk',-.2);F.top(len(F.L)-1,'st_man',.2);F.p(r,1,5.4,'sl_prj');F.hw(r,1,.9,1.6,'cork');F.p(r,1,.9,'on_sid' if 0 else 'st_stl');F.p(r,3,4.9,'booktall',OK);F.hw(r,3,1.2,1.95,'shelfo') if 0 else None;F.l(r,-12.45,1.0,'ko_cei');F.l(r,-12.45,3.6,'ko_cei');F.l(r,-12.45,5.4,'ko_cei')
def cats(F,n):
    r='ws3';F.p(r,0,-15.6+.1,'ko_cat');F.p(r,1,-3.0,'ko_cat');F.m(r,-16.2,-4.9,'je_cat',30);F.m(r,-15.8,-4.4,'rugr2',0,PK);F.p(r,3,-4.6,'cg_cr4') if 0 else F.p(r,3,-4.7,'booklow',OK);F.top(len(F.L),'yarn' if 'yarn' in SZ else 'st_yrn',.35);F.hw(r,3,-4.9,1.5,'shelfo',OK);F.hw(r,3,-4.2,1.9,'shelfo',OK);F.hw(r,3,-5.6,1.9,'shelfo',OK);F.hw(r,2,-16.4,1.3,'shelfo',OK);F.p(r,1,-5.6,'catst');F.l(r,-16.1,-4.3,'ko_cei');F.hw(r,2,-16.4,1.75,'a_grlil') if 0 else None
def f3(F):
    n=3;landing(F,3,'a_woodrd',('prubber',None));slim(F,3);stairs(F,3);west(F,3,(TQ,'#d8cfc0'),kit=TQ,sofa=('ko_sof','#b9a58a'),art=('a_fbat','a_hunter','a_rosfru','a_bridge'),wd=anim,ws=cats,plant='pmonst')
    r='ghal';F.p(r,0,-4.0,'ko_ben',SG);F.p(r,0,-2.7,'gards' if 'gards' in SZ else 'umbst');F.p(r,2,-6.2,'pfern');F.p(r,2,-1.2,'sc_bnc');F.hw(r,2,-1.2,1.6,'a_wheatr' if 0 else 'a_montma');F.p(r,0,1.2,'plntb2');F.hw(r,0,1.2,1.5,'hosew');F.l(r,-5.0,-1.14,'ko_cei');F.l(r,-2.2,-1.14,'ko_cei');F.l(r,.8,-1.14,'ko_cei');F.l('pasw',4.0,-1.15,'lf_cei');F.l('pase',13.1,.8,'lf_cei')
    r='gros';F.p(r,0,-1.5,'plntb2');F.p(r,0,.2,'plntb2');F.p(r,0,1.5,'ptree');F.p(r,1,-5.0,'steelsh');F.fill(len(F.L),STEEL,('potcl','potcl','potcl'),('pherb',),('psuc2','psucc','paloe'),('kc_gdn','kc_gdn'));F.p(r,1,-3.4,'moliv');F.p(r,3,-4.75,'ppalm');F.p(r,3,-3.6,'steelsh');F.fill(len(F.L),STEEL,('potcl','potcl'),('plav','pdais'),('ppink','pperi'),('pcact','pbons'));F.p(r,2,1.5,'mlemt');F.m(r,-.6,-3.9,'on_so2' if 0 else 'pnben' if 0 else 'ws_ben' if 0 else 'st_wdg',0);F.p(r,2,-2.2,'pmonst') if 0 else None;F.l(r,-1.6,-2.8,'hpoth');F.l(r,1.0,-4.6,'hspid');F.l(r,-.3,-5.2,'ko_cei');F.l(r,-.3,-3.0,'ko_cei')
    r='club'
    for i,x in enumerate((-4.9,-2.55)):
        t=F.m(r,x,3.2,'lf_tab',0)
        for a in(-.72,0,.72):
            for e in(-1,1):F.m(r,x+a,3.2+e*.76,('ko_chr','pr_ch2','on_chr','ky_chr')[(i+int(a*2)+(e>0))%4],0 if e<0 else 180,(CL,None,None,None)[(i+int(a*2)+(e>0))%4])
        F.top(t,('fltul','flsun')[i],0);F.top(t,('kc_lof' if 'kc_lof' in SZ else 'bread','salad')[i],-.6,.1);F.top(t,('waterb' if 'waterb' in SZ else 'grape','grape')[i],.6,-.1)
    F.l(r,-4.9,3.2,'ko_rin');F.l(r,-2.55,3.2,'ko_rin');F.m(r,.55,1.55,'ko_gri',0,OK);[F.m(r,.55+a,1.55+b,'ko_sto',0,'#a3472f') for a,b in((-.80,0),(.80,0),(0,.80),(0,-.80))];F.run(r,3,3.0,['kbase','ksink','kdish'],WH);F.p(r,1,1.4,'lf_shl');F.p(r,1,4.9,'pfiddle');F.hw(r,0,-6.2,1.6,'a_peach');F.hw(r,0,-.9,1.7,'a_merien' if 0 else 'a_basket');F.l(r,-5.4,.9,'ko_cei');F.l(r,-1.6,.9,'ko_cei');F.l(r,.9,4.6,'ko_cei')
    r='fr3';F.p(r,3,2.6+.2,'st_kil');F.p(r,3,4.2,'st_shl');F.m(r,16.2,4.6,'st_whl',180);F.m(r,16.2,4.6-.62,'st_stl',0);F.p(r,1,3.3,'st_wdg');F.p(r,1,5.0,'st_cly');F.p(r,3,5.6,'st_cly');F.l(r,16.7,3.0,'ko_cei');F.l(r,16.7,5.0,'ko_cei')
    r='nar3';F.p(r,3,-1.6,'steelsh');F.fill(len(F.L),STEEL,('kc_gdn','kc_gdn'),('kc_gdn','kc_gdn'),('pherb',),('potcl','potcl','potcl'));F.p(r,3,-3.0,'steelsh');F.fill(len(F.L),STEEL,('kc_gdn','kc_gdn'),('psucc','psuc2','psucc'),('kc_gdn','kc_gdn'),('basket','basket'));F.p(r,3,-4.4,'raisedb') if 0 else F.p(r,3,-4.5,'plntb2');F.p(r,0,15.2,'pfern');F.l(r,15.3,-1.6,'ko_cei');F.l(r,15.3,-4.4,'ko_cei')
    r='ring';F.m(r,8.6,4.0,'ko_pin');F.m(r,8.6,-3.9,'on_ham',90) if 0 else F.m(r,8.6,-4.6,'ko_pin',90);F.m(r,9.9,-1.4,'on_arm',-60,YL) if 0 else F.m(r,10.55,-1.6,'cp_ben',-90) if 'cp_ben' in SZ else F.m(r,10.55,-1.6,'bench',-90);F.m(r,6.7,1.5,'moliv');F.m(r,10.6,3.0,'mlemt');F.m(r,6.6,-3.2,'plav');F.m(r,6.55,3.2,'pdais');F.m(r,6.7,1.5+.9,'plntb2',90) if 0 else None;F.m(r,10.6,-3.4,'plntb2',90);F.m(r,8.3,-.3,'ko_sob',0,OK) if 0 else None
    F.paint('lh3','#dfe5da');F.paint('ghal','#cfd9c6');F.paint('gros','#eef0ea');F.paint('club','#f1e6d2');F.S['club.3']=['kitkat','#c3cdb9'];F.paint('fr3','#e6d3c3');F.paint('nar3','#cfd9c6');F.paint('pasw pase','#e9dcc3');F.paint('sl3','#dfe5da');F.paint('ws3','#f3dcd3');F.paint('wd3','#5f8791');F.floor(ghal='terraz',gros='terra',club='w_oak',fr3='polconc',nar3='linol',pasw='slate',pase='slate',sl3='terraz')
# ------------------------------------------------------------------ level 4: a family with twins; a pastry baker
def twinp(F,n):
    r='wd4';F.p(r,3,1.0,'cubby') if SZ['cubby'][0]<1.7 else None;F.m(r,-12.35,3.4,'ktable');F.seats(r,-12.35,3.4,'kchair',((0,-.52,0),(0,.52,180)));F.p(r,3,4.9,'dollh');F.p(r,1,4.3,'toych');F.top(len(F.L),'bear',-.2);F.top(len(F.L)-1,'bunny',.2);F.p(r,1,5.4,'tw_sta') if 0 else F.p(r,1,5.4,'pouf',YL);F.hw(r,3,2.8,1.9,'tw_rl2');F.hw(r,1,.9,1.6,'chalkw' if 'chalkw' in SZ else 'th_net') if 0 else None;F.m(r,-12.45,1.4,'rugrb1');F.m(r,-13.35,1.1,'scoot',70,'#c8453c');F.l(r,-12.45,1.6,'ko_cei');F.l(r,-12.45,4.4,'ko_cei')
def twinb(F,n):
    r='ws4';F.m(r,-16.66,-5.05,'bunk',0);F.p(r,3,-4.6,'ko_dsk',OK);F.m(r,-16.0+.2,-4.6,'kchair',90);F.p(r,1,-3.2,'booklow',OK);F.top(len(F.L),'blocks',-.2);F.top(len(F.L)-1,'moonl',.4);lit(F);F.hw(r,2,-16.4,1.6,'tw_pus');F.l(r,-16.1,-4.3,'ko_cei')
def bakek(F,n):
    r='ek4';F.m(r,-.95,-3.8,'lf_isl',0);k=len(F.L);F.top(k,'standm',-.6,0,0,None,.92);F.top(k,'bdayc',0,.05,0,None,.92);F.top(k,'crois',.45,-.1,0,None,.92);F.top(k,'cupck',.55,.15,0,None,.92);F.m(r,-1.4,-3.05,'ko_sto',0,CL);F.m(r,-.5,-3.05,'ko_sto',0,CL);F.l(r,-.95,-3.8,'ko_lan')
def cakes(F,n):
    r='es4';F.p(r,1,1.3+.3,'sc_tb2');k=len(F.L);F.top(k,'cake',-.35);F.top(k,'ccake',0,.1);F.top(k,'tierc',.38);F.p(r,1,3.3,'steelsh');F.fill(len(F.L),STEEL,('bowls' if 'bowls' in SZ else 'pot','pot'),('jarp','jarc','jarr','jarl'),('kc_waf','kc_ice'),('basket','basket'));F.p(r,3,4.2,'ko_din' if 0 else 'sc_tb2');k=len(F.L);F.top(k,'bdayc',-.3);F.top(k,'donut',.25);F.m(r,-2.0,4.2,'ko_sto',0,PK);F.p(r,1,4.9,'fridge',PK);F.hw(r,3,4.2,1.6,'a_strawb') if 0 else F.hw(r,3,4.2,1.55,'th_kit');F.l(r,-1.95,1.6,'ko_cei');F.l(r,-1.95,4.4,'ko_cei')
def f4(F):
    landing(F,4,'a_seasid',('polive',None));slim(F,4);stairs(F,4)
    west(F,4,(YL,'#d9c7a0'),kit='#e9dcc3',sofa=('ko_sof','#8f9a93'),art=('a_bubble','a_circus','a_sunfl','a_roses'),wd=twinp,ws=twinb,rug='rugar',plant='ptree')
    east(F,4,(PK,'#e2b9ae'),kit=PK,sofa=('on_so2','#c98f86'),art=('a_pears' if 'a_pears' in SZ else 'a_ginger','a_applbl','a_pinkfl'),es=cakes,ek=bakek,plant='pfiddle')
    r='fr4';F.p(r,3,4.0,'st_pht');F.m(r,16.0,4.2,'st_stl' if 0 else 'sl_prj',90);F.p(r,1,3.2,'desk');F.top(len(F.L),'monit',0,-.05);F.top(len(F.L)-1,'vcam',.45,.05);F.hw(r,1,3.2,1.6,'cork') if 0 else None;F.p(r,1,5.0,'st_flt');F.l(r,16.7,2.6,'ko_cei');F.l(r,16.7,5.4,'ko_cei')
    r='nar4'
    for i in range(6):F.p(r,3,-5.70+.93*i,'booktall',OK)
    for i in range(6):
        k=len(F.L)-5+i if 0 else None
    F.p(r,1,-5.5,'sv_fls',BL);F.m(r,15.1,-4.4,'sv_fls',90,CL);F.l(r,15.3,-1.6,'ko_cei');F.l(r,15.3,-4.4,'ko_cei')
    F.paint('lh4','#ecdcc6');F.paint('wd4','#a9cdd0');F.S['wd4.1']=['paint','#f0cf82'];F.paint('ws4','#8fa9c4');F.paint('es4','#f3dcd3');F.paint('fr4','#6d7278');F.paint('nar4','#6f8a78');F.paint('sl4','#ecdcc6');F.floor(fr4='polconc',nar4='w_oak',sl4='terraz',es4='check')
# ------------------------------------------------------------------ level 5: a robot builder and a cellist; a gamer
def robot(F,n):
    r='wd5';F.p(r,3,1.7,'ws_ben');k=len(F.L);F.top(k,'ws_3dp',-.65);F.top(k,'ws_rob',0,.1);F.top(k,'ws_osc',.45);F.hw(r,3,1.7,1.7,'ws_pbl');F.p(r,3,3.7,'ws_chr');F.p(r,3,4.9,'lf_prt');F.p(r,1,4.2,'desk');F.top(len(F.L),'monit',0,-.05);F.top(len(F.L)-1,'ws_sol',.4,.1);F.m(r,-12.75,4.2,'officec',-90,CL);F.p(r,1,5.5,'cg_rob') if 0 else F.p(r,1,1.0,'sc_stl');F.top(len(F.L),'cg_rob');F.l(r,-12.45,1.6,'ws_lgt');F.l(r,-12.45,4.6,'ko_cei')
def drumr(F,n):pass
def bigtv(F,n):
    r='el5';F.p(r,1,3.5,'ko_sof','#3f4a5a');F.hw(r,3,3.5,1.45,'tvw5');F.p(r,3,3.5,'ko_tvc',DK);k=len(F.L);F.top(k,'console',-.4);F.top(k,'gamep',.1);F.top(k,'gamep',.4,0,30);F.p(r,3,1.7,'el_mon') if 0 else F.p(r,3,1.6,'pm_gam');F.p(r,3,5.6,'ko_air');F.m(r,-5.2,3.5,'rugg2',90,'#6f8fa3');F.m(r,-5.4,2.7,'beanb',20,TQ);F.m(r,-5.4,4.4,'beanb',-10,YL);F.p(r,1,5.6,'psnake');F.p(r,1,1.0,'bookw',WH);F.l(r,-5.1,1.6,'ko_cei');F.l(r,-5.1,4.6,'ko_cei')
def gamer(F,n):
    r='es5';F.p(r,1,3.2,'lf_dsk');k=len(F.L);F.top(k,'monitw',-.40,-.08);F.top(k,'monitw',.48,-.08);F.top(k,'kbm',0,.15);F.m(r,-2.62,2.2,'pctow',90);F.m(r,-2.15,3.2,'gamec',-90);F.p(r,1,5.2,'ko_mat','#8fa6b8');F.p(r,3,4.6,'booktall',WH);F.p(r,3,5.5,'soda6') if 0 else None;F.p(r,1,1.0,'fridge' if 0 else 'pm_gam');F.l(r,-1.95,1.6,'ko_cei');F.l(r,-1.95,4.4,'ko_cei')
def f5(F):
    landing(F,5,'a_violin',('pfiddle',None));slim(F,5);stairs(F,5)
    west(F,5,(CL,'#c9b79c'),kit='#7f8f86',sofa=('sofa2','#c97f5e'),art=('a_oyster','a_lute','a_redbou','a_winter'),wd=robot,rug='rugdr',tv=0)
    r='wl5';F.m(r,-9.9,1.9,'or_cel',120);F.m(r,-10.2,2.75,'or_std',110) if 0 else F.m(r,-9.0,1.35,'or_std',200);F.m(r,-9.5,1.35+.1,'ko_chr',30,CL) if 0 else F.p(r,1,1.6,'piano') if 0 else None;F.top(F.L.index(next(q for q in F.L if q[1]=='ko_tvc'))+1,'wrecp' if 0 else 'cg_rec' if 0 else 'books2',0)
    east(F,5,(BL,'#8fa6b8'),kit='#4a5560',bed=('ko_bed','#8fa6b8'),art=('a_thundr','a_graywe','a_vethe'),es=gamer,el=bigtv)
    r='fr5';F.m(r,17.0,4.1,'el_kit',-90);F.m(r,15.5,4.1,'el_amp',90) if 0 else F.p(r,1,3.0,'el_stk');F.p(r,1,4.4,'el_amp');F.p(r,1,5.3,'el_gtr');F.l(r,16.7,2.6,'ko_cei');F.l(r,16.7,5.0,'ko_cei')
    r='nar5';F.p(r,3,-1.0,'umbst');F.p(r,3,-1.5,'umbst');F.p(r,3,-2.0,'umbst');F.p(r,3,-3.1,'steelsh');F.fill(len(F.L),STEEL,('pcrate','pcrate'),('ws_rob','binoc','basket'),('kc_waf','kc_ice','iron'),('basket','basket'));F.p(r,3,-4.5,'steelsh');F.fill(len(F.L),STEEL,('pcrate','pcrate'),('or_snr' if 0 else 'basket','oldtv2'),('ei_box',),('bin','bin'));F.p(r,3,-5.7,'vacuum');F.hw(r,1,-2.6,1.6,'coatr' if 'coatr' in SZ else 'sc_hok');F.p(r,0,15.2,'suitcase' if 'suitcase' in SZ else 'no_trk');F.l(r,15.3,-1.6,'ko_cei');F.l(r,15.3,-4.4,'ko_cei')
    F.paint('lh5','#d5dee2');F.paint('wd5','#e5e4dc');F.S['wd5.3']=['plyb',None];F.paint('wl5','#e9d9c8');F.S['wl5.1']=['paint','#b06a4d'];F.paint('es5','#3f4a6a');F.paint('el5','#cfd6dc');F.S['el5.3']=['paint','#39435a'];F.paint('fr5','#8a5a50');F.paint('nar5','#8fb8ba');F.paint('sl5','#d5dee2');F.floor(fr5='plush',nar5='linol',sl5='terraz',es5='w_walnut',el5='w_walnut')
# ------------------------------------------------------------------ level 6: three generations; a collector of lamps
def grand(F,n):
    r='wd6';F.m(r,-12.25,4.75,'ko_ma2',180,'#e9dcc3');F.p(r,3,1.35,'hv_che' if 0 else 'ko_rol');F.p(r,1,4.3-.3,'pr_chs') if 0 else F.p(r,1,3.6,'booklow','#b98f62');k=len(F.L);F.top(k,'ko_moo',-.35);F.top(k,'no_acc' if 0 else 'photof',.2);F.m(r,-12.55,2.65,'ko_sob',0,'#b98f62');F.top(len(F.L),'tu_tea',0,0,0,None,.268);F.m(r,-13.2,2.65-.45,'ky_zab',60,PK) if 0 else F.m(r,-11.95,2.65,'ky_zab',-90,PK);F.p(r,1,1.3,'sideb') if 0 else F.p(r,1,1.0,'ko_kar') if 0 else None;F.p(r,1,5.5,'pbons') if 0 else None;F.l(r,-12.45,1.4,'ko_cei');F.l(r,-12.45,4.2,'ko_lan')
def teen(F,n):
    r='ws6';F.p(r,3,-5.05,'ko_bdc','#8fa6b8');F.p(r,1,-3.3,'ko_dsk',OK);F.top(len(F.L),'lap',-.2,.1,0,None,.75);F.m(r,-16.25,-3.3,'officec',-90,YL);F.p(r,2,-16.65,'cg_skb') if 0 else None;F.hw(r,2,-16.4,1.6,'cg_skw') if 0 else F.hw(r,2,-16.5,1.6,'cg_rcd');F.l(r,-16.1,-4.3,'ko_cei')
def lamps(F,n):
    r='el6';F.p(r,1,3.5,'on_sof' if 0 else 'on_so2','#e6dfd0');F.m(r,-5.2,3.5,'rugw',90,'#6f6a63')
    for i,(x,z,y) in enumerate(((-6.6,1.4,'mistl' if 0 else 'on_flo'),(-6.55,5.55,'globefl'),(-3.7,5.5,'tripod'),(-3.65,.5,'de_flo'),(-6.6,.4,'ky_flo'),(-3.75,4.6,'misfl'))):F.m(r,x,z,y,-90 if x>-5 else 90);lit(F)
    F.p(r,3,2.55,'booklow',OK);k=len(F.L);[(F.top(k,i,x),lit(F)) for i,x in(('mistl',-.42),('on_tab',0),('de_tlp',.36))];F.p(r,3,3.85,'sidew');F.top(len(F.L),'sv_msh');lit(F);F.l(r,-5.6,1.9,'ko_lan');F.l(r,-4.5,2.7,'de_pen');F.l(r,-5.5,4.3,'mispn');F.l(r,-4.4,5.0,'pend');F.l(r,-4.3,1.3,'globe')
def lampw(F,n):
    r='es6';F.p(r,1,2.1,'desk');k=len(F.L);F.top(k,'pipel',-.45,-.05);lit(F);F.top(k,'ws_sol',.1,.1);F.m(r,-2.2,2.1,'sc_stl',0);F.p(r,1,3.6,'lf_prt');F.p(r,1,5.0,'steelsh');F.fill(len(F.L),STEEL,('basket','basket'),('th_lnt','moonl','th_lnt'),('sv_msh','th_msh'),('ky_tbl','th_jar','sv_lav'));F.p(r,3,4.4,'cg_tch' if 'cg_tch' in SZ else 'ws_chr');F.top(len(F.L),'cg_bot',.3);lit(F);F.l(r,-1.95,1.6,'lf_pul') if SZ['lf_pul'][1]<.5 else F.l(r,-1.95,1.6,'ko_cei');F.l(r,-1.95,4.4,'ko_cei')
def f6(F):
    landing(F,6,'a_ferry',('ppalm',None));slim(F,6);stairs(F,6)
    west(F,6,(SG,'#cdbfa5'),kit='#dfe4da',sofa=('ko_sof','#cfc0a4'),bed=('ko_bed','#e2b9ae'),art=('a_mongar','a_gpiano','a_peony','a_pines'),wd=grand,ws=teen,rug='rugsq',plant='moliv')
    east(F,6,(YL,'#e6dfd0'),kit='#d9b25a',art=('a_moon','a_rialto','a_toledo'),el=lamps,es=lampw)
    r='fr6';F.m(r,17.5,3.4,'ph_tel',60);F.m(r,15.9,5.2,'og_tel',160);F.p(r,1,3.2,'sc_shl');F.hw(r,1,4.9,1.6,'sc_sol');F.m(r,16.9,4.6,'ar_dab' if 0 else 'beanb',200,BL);F.m(r,16.3,3.5,'beanb',120,DK);F.p(r,0,18.2,'sc_stl');F.top(len(F.L),'sc_orr') if SZ['sc_orr'][0]<.7 else None;F.l(r,16.7,2.6,'th_cei');F.l(r,16.7,5.2,'th_cei')
    r='nar6';F.hw(r,3,-1.75,1.45,'bk_sc1');F.hw(r,3,-4.25,1.45,'bk_sc3');F.p(r,1,-1.9,'sc_bnc');F.p(r,1,-3.6,'sc_bnc');F.p(r,1,-5.2,'suitcase' if 'suitcase' in SZ else 'no_trk');F.hw(r,1,-3.2,2.1,'tw_rl2');F.l(r,15.3,-1.6,'ko_cei');F.l(r,15.3,-4.4,'ko_cei')
    F.paint('lh6','#e4d9e0');F.paint('wd6','#efe4cf');F.floor(wd6='linol');F.paint('ws6','#9fb3a3');F.paint('el6','#4a5560');F.paint('es6','#e9dcc3');F.paint('fr6','#2f3a5e');F.paint('nar6','#7f4f42');F.paint('sl6','#e4d9e0');F.floor(fr6='plush',nar6='linol',sl6='terraz',wd6='w_oak');F.dark='fr6'
# ------------------------------------------------------------------ level 7: a sauna in the sky; a tea lover
def tea(F,n):
    r='wd7';F.m(r,-12.4,3.3,'ko_sob',0,'#7d5b3e');F.top(len(F.L),'teapo',0,0,0,None,.268);[F.m(r,-12.4+a,3.3+b,'ky_zab',c,SG) for a,b,c in((-.68,0,90),(0,.68,180),(0,-.68,0))];F.p(r,3,1.3,'sc_shl');F.p(r,3,4.9,'th_shl' if 0 else 'lf_shl');F.fill(len(F.L),(.35,.80),('teapo','tu_tea'),('grue1','grue3')) if 0 else None;F.p(r,1,4.2,'ko_jas');F.p(r,1,4.7,'ko_jas');F.p(r,1,5.5,'pbons') if 0 else F.p(r,1,5.4,'pr_pst');F.top(len(F.L),'pbons');F.l(r,-12.4,3.3,'ko_lan');F.l(r,-12.45,1.2,'ko_cei')
def pillows(F,n):
    r='ws7';k=F.m(r,-16.44,-5.1,'ko_ma2',0,'#c9d3c4');F.top(k,'sv_fls',-.35,.5,20,PK,.24);F.top(k,'sv_fls',.3,.4,-30,YL,.24);F.p(r,3,-5.4,'ko_rol');F.m(r,-16.6,-3.3,'sv_bag',70);F.m(r,-15.5,-3.5,'sv_fls',60,BL);F.l(r,-16.1,-4.3,'th_cei')
def f7(F):
    landing(F,7,'a_shore',('ptree',None));slim(F,7);stairs(F,7)
    west(F,7,(SG,'#b7b89f'),kit='#8a9a80',sofa=('on_so2','#8f9a80'),bed=('ko_ma2','#c9d3c4'),art=('a_olean','a_rhine','a_apples','a_marco'),wd=tea,ws=pillows,rug='rugj',plant='pfiddle')
    r='sky';F.l(r,-1.4,-2.94,'ko_cei');F.l(r,1.0,-2.94,'ko_cei');F.p(r,0,.9,'ko_ben',OK);F.top(len(F.L),'ko_shp',0) ;F.hw(r,3,-2.94,1.6,'a_grape' if 0 else 'a_calves');F.p(r,2,1.7,'pfern')
    r='wash';F.p(r,1,-5.1,'rc_lkr');F.p(r,3,-5.3,'rc_lkr');F.p(r,0,-1.0,'sc_wst');F.p(r,0,1.2,'on_van') if 0 else F.p(r,0,.4,'toilet');F.p(r,2,.9,'bench');F.hw(r,2,.9,1.5,'mirw');F.p(r,2,-2.2,'hamper');F.l(r,-1.3,-5.0,'ko_cei');F.l(r,1.0,-5.0,'ko_cei')
    r='hob';F.m(r,-4.3,3.6,'gm_pool',90);F.hw(r,1,3.6,1.5,'gm_cues');F.m(r,.1,4.3,'ko_din',0,OK);k=len(F.L);F.top(k,'tu_chs',-.4);F.top(k,'pads' if 0 else 'books2',.4);F.seats(r,.1,4.3,'ko_chr',B4,TQ);F.p(r,1,.4,'st_ozl');F.p(r,1,1.6,'st_cnv');F.m(r,-5.2,.5,'sc_stl');F.p(r,0,-3.3,'piano');F.p(r,3,-1.2,'booklow',OK);F.top(len(F.L),'cd_bar' if 0 else 'bookr',-.3);F.p(r,3,5.7,'pmonst');F.p(r,0,-5.6,'ko_air');F.l(r,-4.3,3.6,'pr_lin' if SZ['pr_lin'][1]<1 else 'ko_lan');F.l(r,.4,4.4,'ko_lan');F.l(r,-4.8,0,'ko_cei');F.l(r,-.6,.6,'ko_cei');F.hw(r,3,4.2,1.7,'a_hayst')
    r='sau'
    for i,x in enumerate((3.4,4.6,5.8,7.0,8.2)):F.m(r,x,3.2+.0,'ws_mat',90,(SG,PK,YL,TQ,CL)[i])
    F.p(r,3,4.6,'ko_mas');F.p(r,3,3.4,'ko_mas');F.m(r,11.6,2.6,'ko_sob',0,OK);F.top(len(F.L),'eggs',0,0,0,None,.268);[F.m(r,11.6+a,2.6+b,'ky_zab',c,CL) for a,b,c in((-.68,0,90),(.68,0,-90),(0,.68,180))];F.p(r,0,5.9,'wl_stm');F.p(r,0,9.9,'wl_fot');F.m(r,9.2,5.0,'on_cof') if 0 else None;F.p(r,2,6.5,'ppalm');F.p(r,2,10.7,'ptree');F.p(r,0,13.6,'ko_ven','#c3cdb9');F.p(r,1,4.8,'ko_ben',OK);F.top(len(F.L),'ko_shp');F.hw(r,3,-.9,1.7,'a_rattray');F.p(r,1,-.6,'steelsh');F.fill(len(F.L),STEEL,('fsheet' if 0 else 'basket','basket'),('ltowel' if 'ltowel' in SZ else 'towels' if 'towels' in SZ else 'basket',),('basket','basket'),('ky_zab',));[F.l(r,x,z,'ko_cei') for x in(4.0,8.0,12.4) for z in(-.4,3.6)]
    r='salt';F.m(r,3.0,-5.0,'ko_sal',0);F.m(r,4.2,-5.0,'ko_sal',0);F.m(r,5.4,-5.0,'ko_sal',0);F.p(r,1,-2.95,'wl_buc');F.p(r,3,-3.2,'wl_sto');F.l(r,3.4,-3.2,'th_cei');F.l(r,5.0,-5.0,'th_cei')
    r='ice';F.p(r,1,-4.6,'wl_cld') if SZ['wl_cld'][2]<1.5 else F.m(r,7.05,-4.6,'wl_cld',0);F.p(r,3,-5.4,'wl_ice');F.p(r,3,-3.9,'on_bnc');F.l(r,7.8,-3.2,'ko_cei');F.l(r,7.8,-5.0,'ko_cei')
    r='bat7';F.m(r,12.9,-4.3,'wl_tub',0);F.p(r,1,-5.6,'wl_rai');F.p(r,1,-4.4,'wl_rai');F.p(r,1,-3.2,'ky_stb');F.p(r,2,13.7,'psink');F.hw(r,2,13.7,1.6,'mirw');F.l(r,10.6,-3.2,'ko_cei');F.l(r,10.6,-5.2,'ko_cei');F.l(r,13.2,-3.0,'ko_cei');F.p(r,2,10.2,'hamper')
    r='fr7';F.p(r,3,2.4,'ko_ven','#e9dcc3') if 0 else F.p(r,0,18.1,'fridge',WH);F.run(r,1,2.1,['kbase','ksink','kdraw'],WH);F.top(len(F.L),'kc_ric',0,0,0,None,.90);F.m(r,17.3,4.4,'no_caf');F.top(len(F.L),'eggs');[F.m(r,17.3+a,4.4+b,'ko_chr',c,YL) for a,b,c in((-.7,0,90),(.7,0,-90),(0,.7,180))];F.p(r,1,5.0,'ko_kim');F.l(r,16.7,2.8,'ko_cei');F.l(r,17.3,4.4,'ko_lan')
    r='nar7';F.p(r,3,-1.4,'washer');F.p(r,3,-2.1,'washer');F.p(r,3,-2.8,'dryer');F.p(r,3,-4.0,'steelsh');F.fill(len(F.L),STEEL,('lbask',),('deterg','deterg','iron'),('basket','basket'),('bin','bin'));F.p(r,3,-5.4,'hamper');F.l(r,15.3,-1.6,'ko_cei');F.l(r,15.3,-4.4,'ko_cei')
    F.paint('lh7','#dde4e4');F.paint('sky','#f4f1e9');F.S['sky.0']=['slats',None];F.paint('wash',['square','#e9e4d6']);F.paint('hob','#d9dfcf');F.paint('sau','#ecdcc0');F.S['sau.0']=['slats',None];F.paint('salt',['encst' if 0 else 'brick','#f0c4ae']);F.paint('ice',['penny','#cfe2ea']);F.paint('bat7',['kitkat','#8fb0ac']);F.paint('fr7','#f0d9a0');F.paint('nar7','#cfe0de');F.paint('wd7','#d5cdb4');F.paint('ws7','#cbbfd6');F.paint('sl7','#dde4e4');F.floor(sky='terraz',wash='hexa',hob='w_oak',sau='w_oak',salt='pebble',ice='penny',bat7='slate',fr7='check',nar7='linol',sl7='terraz')
# ------------------------------------------------------------------ level 8: the roof
def f8(F):
    r='lh8';F.l(r,-9.6,-2.94,'ko_cei');F.l(r,-6.6,-2.94,'ko_cei');F.l(r,-4.1,-2.94,'ko_cei');F.l('lc8',TW.LX,TW.LZ,'flush');F.hw(r,0,-6.62,2.36,'ap_exi');F.p(r,0,-5.8,'exting');F.p(r,0,-9.6,'ko_ben',SG);F.p(r,0,-10.7,'umbst');F.l('st8',-5.6,-4.7,'lf_cei');F.l('st8',-10.6,-4.7,'lf_cei');F.l('s8',16.9,-.65,'lf_cei');F.l('s8',17.0,-5.6,'lf_cei')
    r='roofw';F.m(r,-14.6,-4.7,'ko_jrs',0);F.m(r,-12.4,-4.9,'ko_jar');F.m(r,-16.2,-1.6,'raisedb',90);F.m(r,-16.2,.3,'raisedb',90);F.m(r,-16.2,2.2,'raisedb',90);F.m(r,-13.9,-1.4,'dryrk',20);F.m(r,-13.9,.4,'dryrk',10);F.m(r,-13.0,4.6,'ko_wai',0);F.m(r,-15.6,4.7,'ko_str',90);F.m(r,-12.3,2.0,'bench',-90)
    r='rooff';F.m(r,-9.6,2.6,'ko_pin');F.m(r,-6.4,4.2,'ko_pin',40);F.m(r,-3.6,1.2,'slounge',180);F.m(r,-2.4,1.2,'slounge',180);F.m(r,-1.2,1.2,'slounge',180);F.m(r,2.4,2.6,'umbp');F.m(r,2.4,2.6-.0,'lf_tab' if 0 else 'ko_din',0,OK) if 0 else None;F.m(r,6.4,2.6,'grill',180) if 0 else F.m(r,6.6,5.2,'grill',180);F.m(r,6.4,2.4,'ko_din',0,OK);F.seats(r,6.4,2.4,'ko_chr',B4,YL);F.m(r,10.4,2.2,'on_ham',0);F.m(r,14.0,3.4,'moliv');F.m(r,16.4,3.2,'cdome' if 0 else 'moliv');F.m(r,13.8,.6,'plntb2',90);F.m(r,16.6,1.2,'mlemt');F.m(r,-10.4,5.3,'moliv');F.m(r,2.4,5.2,'plntb2');F.m(r,10.4,5.2,'plntb2');F.m(r,-1.9,4.8,'plntb2')
    r='roofb';[F.m(r,x,-5.2,'spout',0) for x in(-1.6,-.6,.4,1.4)];[F.m(r,x,-4.0,'spout',0) for x in(-1.6,-.6,.4,1.4)];F.m(r,5.4,-4.0,'solr8',0);F.m(r,10.0,-4.0,'solr8',0);F.m(r,14.1,-4.8,'acout')
    F.paint('lh8','#e7e3d6');F.floor(lh8='terraz')
FF={0:f0,1:f1,2:f2,3:f3,4:f4,5:f5,6:f6,7:f7,8:f8}
ENT={3:SG,4:PK,5:BL,6:YL,7:SG}
def run(p):
    F=Fit(p);M=F.M;L=TW.PARTS[p]
    for n in L:FF[n](F)
    I=F.I;have=lambda r:r in I;lift=[(I[f'lh{n}'],I[f'lc{n}']) for n in L];out={};only=[];skip=list(lift)
    for a,b,p0,p1,*_ in M.PLAN['doors']:
        i,j=F.R[a][0],F.R[b][0];pr=(a,b);w=p1-p0
        if i=='garage' and j=='apron':skip.append(pr);continue
        if a>=M.EXT or b>=M.EXT:out[pr]=('drgla','=#3a3d40') if j!='bstep' else ('drfir','#6f8a78');continue
        if i[:2]=='lh' and j[:2]=='st' or i[:2]=='sl' and j[0]=='s' and j[1:].isdigit():out[pr]=('drfir','#8f979a')
        elif i=='lh0' and j[:2]!='lc':out[pr]=('drfir',{'garage':'#d9b25a','mech':'#6f8a9c','stor':'#8f979a'}[j])
        elif j in('rec',):out[pr]=('drfir','#6f8a78')
        elif j[:2] in('we','ee') and i[:2]=='lh':n=int(j[2:]);out[pr]=('drpan',(CL,BL,SG,YL,TQ,PK,DK)[(n*2+(j[0]=='e'))%7])
        elif j in('salt','ice','bat7','sau'):out[pr]=('drgla','=#c08a58')
        elif i[:3]=='sl1' or j[:2]=='sl':out[pr]=('drfla',WH)
    if p=='':
        g=I['garage'];F.y=TW.Y(0);id=next(q for q in ('ko_gar','drgam') if q in C);F.a(id,TW.GX,TW.ZF,TW.Y(0),D,WH,wl=2,ab=True)
    F.doors(('drgla','=#3a3d40'),('drgla','=#3a3d40'),('drfla',OK),skip=skip,only=only,extra=out)
    cov=F.S;W0={'we':'#efe9dc','wp':'#efe9dc','wl':'#f1ebdd','wk':'#f3efe6','wm':'#e3ddd0','ee':'#efe9dc','ep':'#efe9dc','el':'#ece7da','ek':'#f3efe6','em':'#dcd9cf','ws':'#e8e2d2','wd':'#e8e2d2','es':'#e8e2d2'}
    for q in F.R[:M.EXT]:
        r=q[0];k=r[:2]
        if r[2:].isdigit() and k in W0 and f'{r}.0' not in cov:F.paint(r,W0[k])
        if r[2:].isdigit() and k in('wb','wt','eb','et'):n=int(r[2:]);F.paint(r,[('square','kitkat','penny','zellige','subway')[n%5],('#e6ebe4','#c3d0c4','#e9ddd0','#cfdde0','#efe9dc')[(n+(k[1]=='t'))%5]]);F.S[r+'.5']=[('hexa','terraz','penny')[n%3],None]
        if k=='st' and r[2:].isdigit() or r[0]=='s' and r[1:].isdigit():F.paint(r,'#e6e4dd');F.S[r+'.5']=['concr',None]
        if k=='lc':F.paint(r,'#a9adae');F.S[r+'.5']=['nero',None]
        if k=='lh':F.S.setdefault(r+'.5',['terraz',None])
        if r+'.5' not in cov:F.S[r+'.5']=['w_oak',None]
        F.S[r+'.4']=['paint','#e6e2d9'] if r!=getattr(F,'dark','') else ['paint','#232c52']
        for e in range(4):F.S.setdefault(f'{r}.{e}',['paint','#efe9dc'])
    for q in F.R[M.EXT:]:F.S[q[0]+'.5']=[{'ring':'cedar','roofw':'bluest','rooff':'silverd','roofb':'concr'}.get(q[0],'slate'),None]
    for k,v in F.S.items():   # big windows and pale floors: the paint is a shade deeper, so that nothing is blinding
        if isinstance(v,list) and v[0]=='paint' and v[1] and not k.startswith('ext') and k[-2:]!='.4':F.S[k]=['paint','#'+''.join('%02x'%round(int(v[1][i:i+2],16)*.87) for i in(1,3,5))]
    F.S.update({'ext.0':['paint','#a3998b'],'ext.1':['paint','#d9d4c8'],'ext.2':['concr','#a7a59f'],'ext.3':['concr','#9b9a96'],'ext.4':['paint','#f7f5ef'],'ext.6':['concr',None]});F.save()
