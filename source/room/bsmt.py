"""Furnishes the new basements: python3 bsmt.py [--write] [house…]   Run ONCE per house on its start file (after house.py's PLAN has the rooms).
The furnace and its companions move down, the old furnace room gets its new use, and all of it also reaches homes furnished earlier (fixlib rounds)."""
import sys,math,importlib,json
from fixlib import Fix,C
FIN=json.load(open('site/finishes.json'));FID={e['id'] for e in FIN}|{'paint'}|set(json.load(open('site/mats.json')))
def head(h):
    P=importlib.import_module(h).PLAN;H=P['H'];return dict(rooms=[dict(id=r[0],n=r[1],lo=[r[2],(r[8] if len(r)>8 and r[8] is not None else 0),r[4]],hi=[r[3],(r[8] if len(r)>8 and r[8] is not None else 0)+(r[9] if len(r)>9 and r[9] else H),r[5]]) for r in P['rooms']],P=P)
class B(Fix):
    def __init__(s,h):super().__init__(h,head(h));s.group();s.S={};s.q=next(q for q in s.G['P']['stairs'] if q['a']==s.rid('base'))
    def w(s,i,r,wl,at,y=None,t=None,gap=.045,on=None):   # against a wall; i: a number moves what is there already
        rm=s.rid(r);R=s.R[rm];u=i if isinstance(i,int) else None;e=C[s.row(u)[1] if u else i];f=R['lo'][1]
        if e['k']=='w':
            if u:
                x,z=(at,R['lo' if wl==0 else 'hi'][2]) if wl%2==0 else (R['lo' if wl==1 else 'hi'][0],at);s.mv(u,x,f+y,z,(0,90,180,-90)[wl]);s.row(u)[7]=wl;return u
            return s.onwall(i,rm,wl,at,y,t,on)
        d=e['s'][2]/2+gap;x,z=(at,R['lo'][2]+d) if wl==0 else (R['lo'][0]+d,at) if wl==1 else (at,R['hi'][2]-d) if wl==2 else (R['hi'][0]-d,at);a=(0,90,180,-90)[wl]
        if u:s.mv(u,x,f,z,a);return u
        return s.add(i,x,f,z,a,t,-1,on)
    def p(s,i,r,x,z,yaw=0,t=None,on=None):
        f=s.R[s.rid(r)]['lo'][1]
        if isinstance(i,int):s.mv(i,x,f,z,yaw);return i
        return s.add(i,x,f,z,yaw,t,-1,on)
    def on(s,u,i,lx=0,ly=0,lz=0,yaw=0,t=None):
        r=s.row(u);e=C[r[1]];a=r[4];c,n=math.cos(a),math.sin(a);return s.add(i,r[3][0]+lx*c+lz*n,r[3][1]+(ly or e['s'][1])+.004,r[3][2]-lx*n+lz*c,math.degrees(a)+yaw,t)
    def c(s,i,r,*P,t=None):
        for x,z in P:
            if isinstance(i,int):s.mv(i,x,s.R[s.rid(r)]['hi'][1],z)
            else:s.ceil(i,s.rid(r),x,z,t,0,1)
    def f(s,r,fl,wa,ce):s.S.update({f'{r}.5':fl,f'{r}.4':ce,**{f'{r}.{k}':wa for k in range(4)}})
    def heat(s,**k):   # {uid: (wall, at)} into the new furnace room
        for u,v in k.items():s.w(int(u[1:]),'mech',v[0],v[1],v[2] if len(v)>2 else None)
    def boxes(s,u,*i):
        for y,q in zip((.16,.72,1.28),i):
            if q:s.on(u,q,0,y)
    def table(s,t,r,x,z,ch,n,rad,top=(),yaw=0):
        u=s.p(t,r,x,z,yaw)
        for k in range(n):a=2*math.pi*k/n+.5;s.p(ch,r,x+rad*math.sin(a),z+rad*math.cos(a),math.degrees(a)+180)
        for i,lx,lz in top:s.on(u,i,lx,0,lz)
        return u
    def done(s,write):
        J=s.J;bad=[v for v in s.S.values() if v[0] not in FID];assert not bad,bad
        for k in range(6):
            if f'mech.{k}' in J['s']:J['s'][f'stor.{k}']=J['s'][f'mech.{k}']
        J['s'].update(s.S)
        if write:s.save()
CONC,GR=['concr',None],['concr','#c9c5bb'];PT=lambda c:['paint',c]
def splt(b):
    b.mv(11,-4.4,None,.22);b.mv(14,-.42,None,2.35,-90)
    b.heat(u61=(3,2.55),u62=(3,3.45)) if 0 else None
    b.w(61,'base',3,2.75);b.w(62,'base',3,1.75);b.w(67,'base',3,.95,1.5);b.w('usink','base',3,.2);b.c(71908,'base',(-1.4,2.6))
    k=b.w(70,'base',0,-3.6);b.boxes(k,'cardb','pcrate','gbox');k=b.w('steelsh','base',0,-2.3);b.boxes(k,'crate','cardb','toolb')
    k=b.w('ws_brl','base',0,-6.4);b.on(k,'cg_can',.5);b.on(k,'toolb',-.45);b.w('peg','base',0,-6.4,1.55);b.p('msto2','base',-6.3,-3.05,20);b.w('gm_frz','base',2,-6.9);b.w('no_trk','base',2,-5.3);b.p('bikea','base',-7.75,.6,0)
    b.p('laddr','base',-.75,-3.4,-90);b.w('gm_jars','base',2,-3.6);b.p('dehum','base',-.5,-1.75,-90);b.w('lo_ski','base',1,2.9,1.0);b.p('cardb','base',-4.75,3.4,12);u=b.p('cardb','base',-7.5,-1.7,78);b.on(u,'pcrate')
    b.c('ws_lgt','base',(-6.4,-3.3),(-2.8,-2.9),(-5.6,2.6),(-2.2,2.6),(-6.6,.2));b.f('base',CONC,GR,['hpine',None])
    b.w('pshelf','mech',1,2.5)
def pomo(b):
    b.p('gm_pool','base',4.85,-2.75,0,'#2f7d78');b.w('gm_cues','base',3,-2.75,1.1);b.w('pm_sof','base',3,1.4);b.p('pm_cof','base',5.0,1.4,90);u=b.p('pm_med','base',2.28,1.75,90);b.on(u,'tv');b.w('pm_gam','base',2,3.6);b.w('pm_gam','base',2,4.5,t=None);b.w('gm_popc','base',2,5.6)
    b.w('pm_bkc','base',0,-.9);b.w('dartb','base',0,2.85,1.6);b.p('pm_arm','base',-.9,2.75,150);b.p('pm_ott','base',-.4,1.75,0);b.c('pm_bul','base',(4.1,-2.75),(5.6,-2.75),(4.6,1.4),(-.6,-2.2),(-.6,2.2))
    b.f('base',['loop','#a8cfca'],PT('#f6dcc4'),PT('#fbf6ec'))
    b.heat(u98=(1,1.2),u99=(1,2.3),u103=(1,3.0),u100=(0,-5.4,1.5));b.c(101,'mech',(-4.6,2.4));b.w('usink','mech',2,-5.2);k=b.w('steelsh','mech',2,-3.6);b.boxes(k,'cardb','toolb','gbox');b.c('ws_lgt','mech',(-5.2,.9),(-3.4,2.2));b.f('mech',CONC,GR,['hpine',None])
    for x,q in((-6.4,('cardb','pcrate','gbox')),(-5.1,('crate','cardb',0)),(-3.8,('pcrate','gbox','cardb'))):k=b.w('steelsh','store',0,x);b.boxes(k,*q)
    b.w('gm_frz','store',2,-6.2);b.w('no_trk','store',2,-4.7);b.p('bikea','store',-2.55,-1.62,0);b.c('ws_lgt','store',(-5.6,-2.4),(-3.6,-2.6));b.f('store',CONC,GR,['hpine',None])
    b.w('pshelf','stor',3,-5.6);b.w('cubby','stor',0,6.25)
def seven(b):
    b.w('sv_sof','base',1,-2.3);b.p('sv_cof','base',-5.0,-2.3,90);u=b.p('sv_tv','base',-1.13,-1.35,-90);b.p('sv_bag','base',-5.7,-.35,120);b.w('sv_str','base',0,-3.6);b.w('sv_spk','base',0,-4.8);b.w('sv_spk','base',0,-2.4);b.w('sl_bar','base',2,-5.4);b.p('gm_foos','base',-2.5,2.75,0)
    b.w('dartb','base',2,-3.7,1.6);b.w('sv_crt','base',0,-1.7);b.c('sv_bal','base',(-3.6,.9));b.c('sv_cei','base',(-4.7,-2.4),(-2.5,-2.8),(-5.2,2.2),(-2.5,2.7));b.f('base',['shag','#b9773c'],['pan70',None],PT('#efe3cc'))
    b.heat(u91=(3,-1.3),u92=(3,-2.4),u93=(2,1.5,1.5));b.c(71905,'mech',(3.2,-1.6));b.w('usink','mech',0,4.7);k=b.w('steelsh','mech',0,3.6);b.boxes(k,'cardb','pcrate','gbox');b.w('gm_frz','mech',0,2.1);b.p('bikea','mech',2.9,-.85,90);b.c('ws_lgt','mech',(2.0,-2.4),(4.1,-2.2));b.f('mech',CONC,GR,['hpine',None])
    b.w('cubby','stor',0,-8.3);b.w('hooks','stor',1,-3.4,1.65);b.w('coat','stor',1,-3.4,1.15);b.w('boots','stor',1,-3.4);b.w('broom','stor',3,-3.7)
def eigh(b):
    b.w('pscreen','base',1,-3.62,1.35)
    for x in(2.3,3.9):
        for z in(-4.2,-3.05):b.p('recln','base',x,z,-90)
    b.c('projc','base',(3.1,-3.62));b.row(b.n)[4]=-math.pi/2;b.row(b.n)[5]=[0,math.sin(-math.pi/4),0,math.cos(-math.pi/4)]
    b.w('gm_popc','base',0,5.35);b.w('pm_gam','base',0,6.3);b.w('pm_gam','base',0,7.15);u=b.w('ei_dsk','base',2,.9);b.w('ei_eta','base',2,2.4);b.w('beanb','base',3,-1.9);b.w('dartb','base',3,-2.9,1.6);b.p('ei_neo','base',2.4,.2,180) if 0 else None
    b.c('ei_trk','base',(1.2,-.9),(6.4,-3.0),(3.0,-1.6));b.f('base',['plush','#7d8b98'],PT('#c9d3d6'),PT('#f1efe9'))
    b.heat(u64=(1,-1.7),u65=(1,-2.9),u70=(1,-3.8,1.5));b.c(71907,'mech',(-4.6,-2.4));k=b.w('steelsh','mech',0,-6.2);b.boxes(k,'cardb','pcrate','gbox');k=b.w('steelsh','mech',0,-4.9);b.boxes(k,'crate','cardb','toolb');b.w('gm_frz','mech',2,-4.6);b.w('usink','mech',0,-3.4);b.p('laddr','mech',-1.85,-3.9,-90);b.c('ws_lgt','mech',(-5.6,-2.6),(-3.0,-2.6));b.f('mech',CONC,GR,['hpine',None])
def glas(b):
    for x in(3.2,5.15,7.0):b.w('gm_wine','base',0,x)
    b.w('gm_csks','base',3,-1.0);b.w('gm_cask','base',3,.8);b.w('gm_cask','base',3,1.75);b.table('rtab2','base',4.6,-.2,'gw_sto',3,.78,[('cs_gob',-.12,.1)]);b.w('gm_jars','base',2,3.0);b.w('gm_jars','base',2,4.25);b.w('no_pie','base',2,5.5);b.w('mwine','base',2,6.6);k=b.w('steelsh','base',0,-.9);b.boxes(k,'crate','cardb','basket')
    b.c('gw_bul','base',(4.6,-1.6),(4.6,1.2),(-.5,-1.8),(-.5,1.4),(6.9,.2));b.f('base',['brick',None],['ashlar','#cfc6b4'],PT('#e9e3d5'))
    b.heat(u93=(1,.2),u94=(1,1.4),u95=(1,2.2),u96=(2,-6.4,1.5),u98=(0,-6.4));b.c(97,'mech',(-4.8,1.4));b.w('usink','mech',2,-4.8);k=b.w('steelsh','mech',0,-4.6);b.boxes(k,'cardb','toolb','gbox');b.w('firwd','mech',0,-3.1);b.c('gw_bul','mech',(-6.2,.8),(-3.6,1.6));b.f('mech',['brick',None],PT('#dcd8cc'),PT('#e9e3d5'))
    u=b.w('gw_kta','stor',0,6.5);b.on(u,'fltul',-.4);b.on(u,'basket',.35);b.p('ps_bk1','stor',7.6,-7.0);b.p('ps_bk3','stor',5.4,-7.0);b.w('usink','stor',1,-5.9);b.w('pshelf','stor',3,-5.6);b.w('hooks','stor',1,-4.8,1.6)
def greek(b):
    u=b.w('gr_pis','base',0,2.9);b.on(u,'gr_jug');b.w('gm_jars','base',0,4.2);b.w('gm_jars','base',0,5.4);b.w('gm_csks','base',3,-1.7);b.w('gm_wine','base',3,.7);b.w('no_trk','base',2,5.0);b.w('treadl','base',2,3.4);b.p('gr_chn','base',2.05,2.65);b.w('ct_crat','base',2,-.8);b.p('gr_bas','base',5.8,2.55,160);b.w('firwd','base',1,-1.3)
    b.c('cage','base',(3.6,-3.6),(3.6,1.9),(5.4,-.6),(-.5,1.9));b.f('base',['brick',None],['fstone',None],['widep',None])
    b.heat(u143=(0,-5.6),u144=(0,-4.4),u145=(0,-3.6),u148=(1,-2.8),u146=(1,-1.7,1.5));b.c(147,'mech',(-3.6,-2.2));b.w('usink','mech',2,-5.4);b.w('firwd','mech',2,-3.6);b.c('cage','mech',(-5.6,-.7),(-2.3,-1.6));b.f('mech',['brick',None],['fstone',None],['widep',None])
    b.w('pshelf','stor',0,2.1);b.w('pshelf','stor',0,3.5);b.p('gr_bas','stor',4.6,-10.0,-30);b.w('gr_blk','stor',2,2.3)
def deco(b):
    b.w('bo_bar','base',0,4.4);b.w('de_shl','base',0,6.6);b.w('de_sof','base',3,1.2);b.p('de_cof','base',5.55,1.2);b.p('de_arm','base',4.3,.55,75);b.p('de_arm','base',4.3,1.95,105);u=b.w('de_gra','base',2,3.0);b.on(u,'de_gaz');b.p('de_flo','base',7.0,2.75,0,None,1);b.w('de_buf','base',2,-.6);b.w('de_tal','base',0,-.9)
    b.c('de_flu','base',(4.4,-1.9),(5.5,1.2),(3.2,.6),(-.6,1.6),(-.6,-2.2));b.f('base',['w_floor3',None],PT('#e8cdbd'),PT('#f7f0e2'))
    b.heat(u102=(1,-2.6),u103=(1,-1.5),u104=(1,-.6),u106=(0,-5.6),u105=(2,-6.0,1.5));b.c(107,'mech',(-4.6,-1.4));k=b.w('steelsh','mech',0,-4.2);b.boxes(k,'cardb','toolb','gbox');b.w('firwd','mech',2,-4.2);b.c('de_flu','mech',(-5.6,-1.8),(-3.0,-1.8));b.f('mech',CONC,PT('#d9d6cc'),PT('#efece3'))
    b.w('cp_trk','stor',1,-5.0);u=b.w('no_trk','stor',0,-6.9);b.on(u,'suitcase');b.w('de_shl','stor',1,-3.75)
def bauh(b):
    b.w(70,'base',2,-5.5);b.w(71,'base',2,-4.8);b.w(72,'base',2,-4.1);b.w('usink','base',2,-3.3);b.p('dryrk','base',-1.9,1.75,0);b.p('lbask','base',-.9,2.2,20)
    k=b.w('ws_brl','base',0,-1.9);b.w('peg','base',0,-1.9,1.55);b.on(k,'toolb',.5);b.p('msto2','base',-1.8,-1.9,15);b.w('bh_shl','base',0,.3);b.p('bikea','base',-5.6,.55,0);b.c('ws_lgt','base',(-1.9,-2.35));b.c('lf_cei','base',(-3.2,-.4),(-.4,.6),(-4.4,1.5))
    b.f('base',['concr','#bdbab2'],PT('#eceae3'),PT('#f4f2ec'));b.S['base.1']=PT('#b9c9d3');b.S['base.3']=PT('#dcb45a')
    b.heat(u68=(3,-2.3),u69=(3,-1.2),u73=(3,-.2,1.5));b.c(71906,'mech',(4.0,-1.0));k=b.w('steelsh','mech',0,3.2);b.boxes(k,'cardb','pcrate','gbox');b.w('gm_frz','mech',2,3.0);b.c('lf_cei','mech',(3.2,-1.2),(4.9,-1.0));b.f('mech',['concr','#bdbab2'],PT('#e9e6de'),PT('#f4f2ec'))
def prair(b):
    b.p('gm_pool','base',1.1,-2.35,0,'#5b6b45');b.w('gm_cues','base',0,3.0,1.1);b.w('pr_set','base',2,1.5);b.p('pr_cof','base',1.5,.75,0);b.p('pr_arm','base',-.35,.95,75);b.w('pr_lbk','base',1,-2.6);b.w('pr_bks','base',1,-.7) if 0 else None;b.w('dartb','base',1,-.6,1.6);u=b.w('pr_med','base',2,3.8) if 0 else None
    b.c('pr_lin','base',(1.1,-2.35));b.c('pr_bul','base',(1.5,1.0),(3.3,-3.2),(3.3,1.0));b.f('base',['qoak',None],PT('#c9b27f'),PT('#efe4c8'));b.w('pr_ott','base',2,3.35)
    b.heat(u111=(3,-1.9),u112=(3,-3.2),u113=(2,7.4,1.5));b.c(71907,'mech',(6.8,-2.4));b.w('usink','mech',3,-.4);k=b.w('steelsh','mech',2,6.1);b.boxes(k,'cardb','toolb','gbox');b.w('coals','mech',0,7.3);b.c('ws_lgt','mech',(6.4,-2.6),(6.8,-.6));b.f('mech',CONC,['fstone','#cfc4ae'],['hpine',None])
    b.w('pshelf','stor',0,-1.05);b.w('pshelf','stor',0,.2);b.w('gr_blk','stor',3,-2.35) if 0 else b.w('ct_crat','stor',1,-2.6)
def chalet(b):
    b.w('gm_csks','base',1,-3.2);b.w('gm_wine','base',1,-1.1);b.w('gm_jars','base',0,-3.6);b.w('gm_jars','base',0,-2.4);b.table('lo_tb2','base',-2.9,-1.0,'lo_stl',4,.95,[('cs_gob',-.3,.1),('gr_app',.2,-.1)]);b.w('firwd','base',2,-4.4);b.w('firwd','base',2,-3.0);b.w('lo_ski','base',2,-1.7,1.0);b.w('ch_sld','base',2,-1.0);b.w('ct_crat','base',0,-1.2)
    b.c('lo_la2','base',(-3.0,-2.6),(-2.9,-.3),(-.5,-3.4),(-.5,.9));b.f('base',['cobble',None],['fstone',None],['widep',None])
    b.heat(u66=(3,-3.7),u67=(3,-2.5),u68=(3,-1.4,1.5));b.c(71905,'mech',(3.4,-1.8));b.w('usink','mech',2,3.0);k=b.w('steelsh','mech',0,3.0);b.boxes(k,'cardb','toolb','gbox');b.w('coals','mech',2,4.2);b.c('lo_la2','mech',(2.6,-2.0),(4.1,-3.0));b.f('mech',CONC,PT('#e9e4d8'),['hpine',None])
    b.w('cubby','stor',0,3.4);b.w('gm_jars','stor',1,-1.9)
def vien(b):
    b.w('gm_wine','base',3,-4.0);b.w('gm_wine','base',3,-2.0);b.w('gm_jars','base',0,2.6);b.w('gm_jars','base',0,3.8);b.w('cp_trk','base',3,.2);b.w('no_trk','base',2,4.6);k=b.w('steelsh','base',2,3.2);b.boxes(k,'cardb','suitcase','gbox');b.p('vn_lou','base',3.4,-1.0,-60);b.w('ps_trk','base',2,-.9);k=b.w('steelsh','base',0,-.7);b.boxes(k,'crate','cardb',0)
    b.c('vn_bul','base',(3.6,-3.6),(3.6,-.4),(-.5,-3.2),(-.4,1.6));b.f('base',['brick',None],['brickw',None],PT('#efeadd'))
    b.heat(u40=(1,-4.0),u41=(1,-2.7),u42=(1,-1.5,1.5));b.c(71963,'mech',(-4.6,-2.4));b.w('usink','mech',0,-5.4);k=b.w('steelsh','mech',0,-4.0);b.boxes(k,'cardb','toolb','gbox');b.w('firwd','mech',2,-4.4);b.c('vn_bul','mech',(-5.8,-2.8),(-3.4,-2.8));b.f('mech',CONC,PT('#e4e0d4'),PT('#efeadd'))
    b.p('bikea','stor',-6.95,-3.6,0);b.p('bikea','stor',-6.2,-3.75,0,'#7a2f35');b.p('bikek','stor',-5.45,-4.45,0)
def paris(b):
    for z in(-5.0,-3.05,-1.1):b.w('gm_wine','base',3,z)
    b.w('gm_csks','base',0,3.2);b.w('gm_cask','base',2,4.5);b.w('gm_cask','base',2,3.6);b.w('mwine','base',2,2.6);b.table('ps_cft','base',3.1,-2.3,'ps_caf',2,.72,[('cs_gob',.1,.05)]);b.w('ps_trk','base',1,-.6);b.w('firwd','base',2,.2);k=b.w('steelsh','base',0,-.9);b.boxes(k,'crate','cardb',0)
    b.c('ps_cei','base',(3.2,-4.4),(3.2,-1.2),(-.5,-3.6),(-.3,-.2));b.f('base',['cobble',None],['ashlar','#d8ceb8'],PT('#ece4d4'))
    b.heat(u44=(1,-5.4),u45=(1,-4.2),u46=(1,-3.2,1.5));b.c(71905,'mech',(-3.6,-3.4));b.w('usink','mech',0,-3.4);b.w('coals','mech',1,-2.3);k=b.w('steelsh','mech',2,-3.4);b.boxes(k,'cardb','toolb','gbox');b.c('ps_cei','mech',(-3.6,-4.8),(-3.5,-2.3));b.f('mech',['cement',None],PT('#e4ddd0'),PT('#ece4d4'))
    b.p('bikea','stor',-4.95,-5.2,0);b.p('bikea','stor',-4.2,-5.2,0,'#2f5d50');b.p('bikek','stor',-3.45,-5.45,0);b.w('sc_hok','stor',0,-2.6,1.6)
def factory(b):
    k=b.w('ws_brl','base',0,3.2);b.on(k,'toolb',.5);b.w('peg','base',0,2.8,1.55);b.w('peg','base',0,3.75,1.55);b.w('ws_bel','base',0,5.1);b.w('lf_prt','base',0,6.6);b.w('lf_shl','base',3,-3.8);b.w('lf_shl','base',3,-2.45);b.w('lf_scl','base',3,-1.2);b.w('lf_trk','base',3,-.4);b.p('lf_tab','base',4.7,-1.6,0);b.p('msto2','base',4.1,-.6,170);b.p('msto2','base',5.4,-2.6,10)
    b.p('bikea','base',3.2,1.95,90);b.p('bikea','base',5.3,1.95,90,'#c9a13b');b.w('gm_frz','base',2,7.3);k=b.w('steelsh','base',0,-.6);b.boxes(k,'cardb','pcrate','gbox');b.p('laddr','base',-1.1,1.6,60)
    b.c('ws_lgt','base',(3.2,-5.0),(5.1,-5.0),(4.7,-1.6));b.c('lf_cei','base',(7.4,-3.0),(6.4,1.0),(-.5,-2.6),(-.4,1.4),(2.8,.9));b.f('base',CONC,['brick',None],['concr','#cfcac0'])
    b.heat(u181=(1,-4.6),u182=(1,-3.4),u185=(1,-2.4),u184=(0,-6.2),u183=(2,-6.6,1.5));b.c(186,'mech',(-5.2,-2.4));k=b.w('steelsh','mech',2,-3.4);b.boxes(k,'cardb','toolb','gbox');b.w('coals','mech',0,-4.8);b.w('lf_scl','mech',0,-3.6);b.c('lf_cei','mech',(-6.4,-3.4),(-3.4,-2.6));b.f('mech',CONC,['brick',None],['concr','#cfcac0'])
    k=b.w('lf_shl','stor',3,-4.75);b.p('cardb','stor',2.95,-5.4,8);u=b.p('cardb','stor',3.45,-5.4,-4) if 0 else b.w('lf_trk','stor',2,3.5);u=b.p('cardb','stor',2.3,-5.4,94);b.on(u,'gbox')
def barca(b):
    for z,q in((-4.9,('cardb','suitcase','gbox')),(-3.7,('crate','cardb',0)),(-2.5,('pcrate','cardb','gbox'))):k=b.w('steelsh','base',3,z);b.boxes(k,*q)
    b.w('gm_wine','base',0,3.0);b.w('gm_jars','base',0,4.7);b.w('cp_trk','base',3,-.8);b.w('no_trk','base',2,5.6);b.w('gm_frz','base',2,4.1);b.w('gm_cask','base',2,2.8);b.table('rtab2','base',4.1,-1.4,'mladd',2,.8,[('oljas',0,0)] if 'oljas' in C else []);k=b.w('steelsh','base',0,-.7);b.boxes(k,'crate','cardb',0);b.w('ps_trk','base',2,-.9)
    b.c('bc_flu','base',(4.0,-3.8),(4.2,.6),(-.5,-3.4),(-.4,1.6));b.f('base',['terra',None],['plast','#e9dcc4'],PT('#f1e9d8'))
    b.heat(u137=(1,-4.9),u138=(1,-3.8),u145=(1,-3.0),u139=(1,-2.0,1.5));b.c(146,'mech',(-5.0,-3.4));k=b.w('steelsh','mech',0,-5.6);b.boxes(k,'cardb','toolb','gbox');b.w('coals','mech',0,-4.4);b.w('firwd','mech',2,-5.0);b.c('bc_flu','mech',(-6.2,-3.4),(-3.6,-3.4));b.f('mech',CONC,PT('#dcd6c6'),PT('#f1e9d8'))
    b.p('bikea','stor',4.3,-5.4,90);b.p('bikea','stor',4.3,-4.65,90,'#3f7f8a');b.p('bikek','stor',3.9,-2.75,90)
def spanish(b):
    b.w('gm_wine','base',3,-3.7);b.w('gm_wine','base',3,-1.7);b.w('gm_csks','base',0,1.3);b.w('gm_jars','base',0,3.3);b.p('oljar','base',4.15,.95);b.p('oljar','base',3.5,1.0);b.p('oljar','base',4.2,.3);b.table('rtab2','base',1.9,-1.6,'mladd',3,.82,[('cs_gob',-.1,.1)]);b.w('gm_cask','base',2,.6);b.w('gm_cask','base',2,1.6);b.w('mwine','base',2,2.6)
    b.c('lf_cei','base',(1.9,-3.4),(1.9,-.6),(3.4,-2.6),(-.7,.7));b.f('base',['terra',None],['plast','#f3e8d2'],['darkpl',None])
    b.heat(u73=(1,-4.3),u74=(1,-3.1),u75=(1,-1.9,1.5));b.c(71907,'mech',(-4.2,-2.8));b.w('usink','mech',0,-4.6);k=b.w('steelsh','mech',0,-3.0);b.boxes(k,'cardb','toolb','gbox');b.w('firwd','mech',2,-3.6);b.c('lf_cei','mech',(-5.4,-2.4),(-2.8,-2.6));b.f('mech',CONC,PT('#e9e4d8'),PT('#f3ecdc'))
    b.w('treadl','stor',1,-3.45);b.p('mladd','stor',-6.05,-3.45,-90);b.p('ps_maq','stor',-6.45,-4.55,30);b.w('pshelf','stor',0,-5.2)
def lhouse(b):
    b.w('lh_crt','base',0,1.75);b.w('gm_jars','base',0,2.8);k=b.w('steelsh','base',0,4.05);b.boxes(k,'crate','cardb','gbox');u=b.w('lh_drw','base',2,2.4);b.on(u,'lh_oil');b.w('gm_cask','base',2,3.5);b.w('gm_cask','base',2,4.4);b.w('no_trk','base',2,5.5);b.w('firwd','base',2,6.8)
    b.c('lh_cei','base',(2.6,.2),(4.4,.4),(5.4,1.4));b.f('base',['bluest',None],['fstone','#d5d2ca'],PT('#e9e6dc'))
    b.heat(u76=(1,-1.2),u77=(1,0),u78=(1,1.1,1.5));b.c(71905,'mech',(-1.6,.2));b.w('usink','mech',0,-2.2);k=b.w('steelsh','mech',2,-1.4);b.boxes(k,'cardb','toolb','gbox');b.w('gm_frz','mech',0,-.6);b.w('coals','mech',2,-2.8);b.c('lh_cei','mech',(-2.6,.4),(-.2,.4));b.f('mech',CONC,PT('#e6e2d6'),PT('#e9e6dc'))
    b.w('pshelf','stor',0,-5.4);b.w('gm_jars','stor',1,-1.38);b.w('gr_jug','stor',0,-4.4)
def jer(b):
    b.w(68,'stor',1,2.9);b.w(69,'stor',2,3.0+1.9)
    for x,z in((1.95,-2.3),(2.6,-2.32),(3.25,-2.3),(1.95,-.2)):b.p('oljar','base',x,z)
    b.w('gm_jars','base',0,4.4);b.w('je_spk','base',3,-1.9);b.w('je_spk','base',3,-1.0);b.table('rtab2','base',3.5,.7,'je_sto',3,.72,[('cs_gob',0,0)]);b.w('gm_jars','base',1,1.0);b.w('gm_wine','base',1,2.7);b.w('mwine','base',2,3.0);b.w('ct_crat','base',2,4.1)
    b.c('lh_cei','base',(3.4,-1.4),(3.4,1.2),(4.4,3.6));b.f('base',['limest',None],['ashlar','#e3d3ae'],['plast','#f3ead6'])
    b.heat(u65=(1,-1.9),u66=(1,-.7),u67=(1,.5,1.5));b.c(71907,'mech',(-1.6,-.4));b.w('usink','mech',2,-3.0);k=b.w('steelsh','mech',0,-2.4);b.boxes(k,'cardb','toolb','gbox');b.w('firwd','mech',2,-1.2);b.c('lh_cei','mech',(-3.0,-.4),(-.2,-.4));b.f('mech',CONC,['plast','#efe5d0'],['plast','#f3ead6'])
    b.w('pshelf','stor',1,1.75);b.w('gm_jars','stor',0,4.55)
def sovi(b):
    for z,q in((-.9,('cardb','suitcase','gbox')),(.4,('crate','cardb',0))):k=b.w('steelsh','base',3,z);b.boxes(k,*q)
    b.w('gm_jars','base',3,1.65);b.w('gm_jars','base',3,2.85);b.w('gm_cask','base',2,4.7);b.w('gm_cask','base',2,3.8);b.w('lo_ski','base',2,2.7,1.0);b.w('ch_sld','base',2,2.0);b.p('bikea','base',2.0,-1.15,90);b.w('ct_crat','base',2,-.6);b.p('sb_jar','base',4.0,3.0) if 0 else None;b.w('no_trk','base',0,4.0)
    b.c('vn_bul','base',(3.4,.2),(3.4,2.8),(-.5,1.0),(.6,4.0));b.f('base',['concr','#cfcac0'],PT('#cdd5ca'),PT('#eeece4'))
    b.heat(u57=(1,-.9),u58=(1,.2),u59=(1,1.3,1.5));b.c(71911,'mech',(-3.4,.4));b.w('usink','mech',2,-3.2);k=b.w('steelsh','mech',2,-4.8);b.boxes(k,'cardb','toolb','gbox');b.w('coals','mech',0,-3.4);b.c('vn_bul','mech',(-4.2,.4),(-2.4,.8));b.f('mech',['concr','#cfcac0'],PT('#e2ded2'),PT('#eeece4'))
    b.p('dryrk','stor',3.75,-4.15,0);b.w('ironb','stor',3,-3.6);b.p('lbask','stor',3.4,-2.9,10)
ALL=dict(splt=splt,pomo=pomo,seven=seven,eigh=eigh,glas=glas,greek=greek,deco=deco,bauh=bauh,prair=prair,chalet=chalet,vien=vien,paris=paris,factory=factory,barca=barca,spanish=spanish,lhouse=lhouse,jer=jer,sovi=sovi)
def flat(b,o='site/',out=None):   # a plan of the new rooms and of the old furnace room, with everything in them
    from PIL import Image,ImageDraw;K=70;im=[]
    for r in('base','mech','store','stor') if b.h!='splt' else('base','living','mech'):
        ids=[k for k,q in enumerate(b.R) if q['id']==r]
        if not ids:continue
        R=b.R[ids[0]];x0,y0,z0=R['lo'];x1,y1,z1=R['hi'];I=Image.new('RGB',(int((x1-x0+.4)*K),int((z1-z0+.4)*K)+14),'white');d=ImageDraw.Draw(I);X=lambda x:(x-x0+.2)*K;Z=lambda z:(z-z0+.2)*K+14;d.rectangle((X(x0),Z(z0),X(x1),Z(z1)),outline='black',width=2);d.text((4,1),b.h+' '+r,fill='red')
        for q in b.G['P']['stairs']:
            if ids[0] in(q['a'],q['b']) and 'x0' in q:
                w=(q['x0'],q['x1'],q['z0'],q['z1']) if ids[0]==q['a'] else q.get('well',(0,0,0,0));d.rectangle((X(w[0]),Z(w[2]),X(w[1]),Z(w[3])),fill='#f3d9b0',outline='#c08030')
        for D in b.G['P']['doors']:
            if ids[0] in D[:2]:
                A,Bq=[b.R[k] for k in D[:2]];p,q=D[2:4]
                v=abs(A['lo'][0]-Bq['hi'][0])<.25 or abs(A['hi'][0]-Bq['lo'][0])<.25
                if v:x=(max(A['lo'][0],Bq['lo'][0]));x=x0 if abs(x-x0)<.3 else x1;d.line((X(x),Z(p),X(x),Z(q)),fill='blue',width=6)
                else:z=max(A['lo'][2],Bq['lo'][2]);z=z0 if abs(z-z0)<.3 else z1;d.line((X(p),Z(z),X(q),Z(z)),fill='blue',width=6)
        for t in b.L:
            if not t[3] or not(x0-.1<t[3][0]<x1+.1 and z0-.1<t[3][2]<z1+.1 and y0-.1<t[3][1]<y1+.1) or t[1] not in C:continue
            e=C[t[1]];w,h,p=e['s'];a=t[4];zc=p/2 if e['k']=='w' else 0;P=[]
            for u,v in((-w/2,-p/2+zc),(w/2,-p/2+zc),(w/2,p/2+zc),(-w/2,p/2+zc)):P.append((X(t[3][0]+u*math.cos(a)+v*math.sin(a)),Z(t[3][2]-u*math.sin(a)+v*math.cos(a))))
            c=dict(f='#3a7',w='#a3a',c='#cc2').get(e['k'],'#888');d.polygon(P,outline=c);d.line((P[2],P[3]),fill=c,width=3);d.text((min(q[0] for q in P)+2,sum(q[1] for q in P)/4-6),t[1],fill='black')
        im.append(I)
    W=sum(i.width for i in im);H=max(i.height for i in im);o=Image.new('RGB',(W,H),'white');x=0
    for i in im:o.paste(i,(x,0));x+=i.width
    o.save(out)
if __name__=='__main__':
    import os;A=[a for a in sys.argv[1:] if a in ALL] or list(ALL);S=os.environ.get('S','/tmp')
    for h in A:
        b=B(h)
        if any(q[3] and q[3][1]<-1.5 for q in b.L) and '--write' in sys.argv:print(h,'already furnished below: skipped');continue
        ALL[h](b);b.done('--write' in sys.argv);flat(b,out=f'{S}/pl_{h}.png');print(h,'ok')
