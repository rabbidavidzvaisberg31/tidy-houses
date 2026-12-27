"""Furnishes the cellars and dens added beneath five houses: python3 cellar.py [--write] [house ...]
Its pieces have numbers from 71001 up, and are taken out and set anew each time. Run after any start_*.py; plant() on the page gives the same rows to houses already lived in."""
import json,sys,math
N,W,D,E=0,90,180,-90;Y=-2.7;C=Y+2.35
class Hs:
    def __init__(s,h):s.h=h;s.L=[];s.S={}
    def a(s,id,x,z,y=0,yaw=0,t=None,wl=-1,p=0,lit=0):r=math.radians(yaw);q=[71001+len(s.L),id,t,[x,Y+y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]+([1] if lit else []);s.L.append(q);return q
    def on(s,e,lx,ly,lz,id,yaw=0,t=None):c,n=math.cos(e[4]),math.sin(e[4]);return s.a(id,e[3][0]+lx*c+lz*n,e[3][2]-lx*n+lz*c,e[3][1]-Y+ly+.01,math.degrees(e[4])+yaw,t)
    def c(s,id,*P):[s.a(id,x,z,2.35,lit=1) for x,z in P]
    def f(s,r,fl,ce,wa):s.S.update({f'{r}.5':fl,f'{r}.4':ce,**{f'{r}.{w}':wa for w in range(4)}})
def castle(o):
    a,on=o.a,o.on
    a('gm_csks',-2.42,-5.32);a('gm_wine',-3.42,-3.55,yaw=W);a('gm_wine',-2.35,-.90,yaw=D);t=a('rtab2',-.75,-2.95);on(t,-.10,.746,.10,'cs_gob');on(t,.16,.746,-.08,'cs_plt');[a('cs_stl',-.75+.78*math.sin(q),-2.95+.78*math.cos(q),yaw=math.degrees(q)+180) for q in(.6,2.7,4.4)]
    a('gm_cask',-.62,-5.30);a('gm_jars',3.43,-3.60,yaw=E);a('cs_che',3.05,-5.42);a('cs_key',2.35,-5.55) if 0 else None;a('cs_amr',.10,-1.05,yaw=D,t='#7a2430');a('cs_tor',-1.12,-5.35,lit=1);a('cs_sco',-3.6,-1.95,1.62,W,wl=1,lit=1);a('cs_sco',3.6,-2.45,1.62,E,wl=3,lit=1);a('cs_ban',-3.6,-5.05,1.52,W,wl=1,t='#2a437e') if 0 else None
    o.c('cs_cei',(-2.2,-2.6),(-.8,-4.2),(2.8,-3.6));o.f('cellar',['bluest',None],['darkpl',None],['ashlar','#cbbfa8'])
def tudor(o):
    a,on=o.a,o.on
    a('washer',6.55,.35,yaw=E);a('dryer',6.55,-.35,yaw=E);a('dryrk',5.0,1.55,yaw=D);b=a('gm_frz',6.62,-3.2,yaw=E);on(b,0,.86,0,'lbask');a('gm_jars',5.0,-3.80);a('steelsh',3.65,-3.70);s=a('steelsh',2.45,-3.70)
    for y,i in((.16,'cardb'),(.72,'crate'),(1.28,'gbox')):on(s,0,y,0,i)
    w=a('wtab2',-.55,-3.58);on(w,-.25,.80,0,'toolb');a('peg',-.55,-4.0,1.45,N,wl=0);a('msto2',-.45,-2.75);a('ladder',.95,-3.45,yaw=20) if 0 else None;a('gm_tmil',3.0,1.30,yaw=D);a('gm_bike',2.10,-1.25,yaw=W) if 0 else a('gm_bike',4.0,-1.6,yaw=E);a('tu_trk',6.55,1.80,yaw=E);a('dehum',-.95,2.0,yaw=D)
    o.c('cage',(-.3,-2.9),(3.6,-1.9),(5.2,.2),(.2,1.8));o.f('cellar',['concr',None],['darkpl',None],['brickb',None])
    a('gm_pool',-4.35,-.75,yaw=W,t='#7d2a35');a('gm_cues',-7.0,-.9,1.10,W,wl=1);a('dartb',-7.0,-2.75,1.55,W,wl=1);a('gm_foos',-5.75,2.45,t=None);a('tu_sof',-3.95,-3.48);a('tu_sid',-2.40,-3.55);a('tu_wng',-6.35,-3.35,yaw=40);a('tu_crt',-1.72,1.15,yaw=E);a('gm_popc',-1.85,2.85,yaw=E,t='#c23b34');t=a('tu_gat',-3.40,2.55,yaw=W);on(t,0,.74,0,'tu_chs');a('tu_stu',-4.10,2.55,yaw=W);a('tu_stu',-2.70,2.55,yaw=W)
    a('tu_tap',-3.95,-4.0,1.35 if 0 else 1.42,N,wl=0) if 0 else a('tu_plt',-3.95,-4.0,1.62,N,wl=0);a('tu_sco',-7.0,.85,1.60,W,wl=1,lit=1);a('tu_sco',-1.42,-2.2,1.60,E,wl=3,lit=1)
    o.c('tu_cei',(-4.35,-1.45),(-4.35,.0),(-5.6,2.3),(-3.0,2.3),(-4.0,-3.2));o.f('games',['w_floor3',None],['paint','#f1e8d6'],['paint','#4a5b4c'])
def lodge(o):
    a,on=o.a,o.on
    a('gm_pool',4.15,-2.05,t='#5b5d63');a('gm_cues',4.15,-4.16,1.10,N,wl=0);t=a('tvst',3.55,3.92,yaw=D);on(t,0,.55,0,'tv');a('lo_sof',3.55,1.35);a('lo_cof',3.55,2.45);a('lo_arm',5.45,2.35,yaw=E);a('lo_sid',5.15,1.30);a('gm_popc',5.95,3.75,yaw=D+30) if 0 else a('gm_popc',5.95,3.80,yaw=D,t='#2f7d5b')
    a('gm_foos',1.35,2.75,yaw=W);a('gm_wine',6.18,.10,yaw=E) if 0 else a('mwine',6.18,.25,yaw=E);a('lo_bea',.72,3.75,yaw=135);a('lo_shl',1.98,-3.90);a('beanb',2.05,3.55,yaw=150);a('lo_sno',.32,1.35,1.45,W,wl=1);a('lo_oar',6.36,-2.05,1.35,E,wl=3);a('lo_scn',6.36,1.25,1.60,E,wl=3,lit=1);a('lo_ski',.32,-3.55,1.30,W,wl=1)
    o.c('lo_la2',(3.55,-2.05),(4.75,-2.05),(3.5,2.2),(1.2,2.6));o.f('cellar',['widep',None],['cedar',None],['paint','#8a9a86']);o.S['cellar.3']=['fstone','#b3a895']
def school(o):
    a,on=o.a,o.on
    a('gm_mat',2.95,.55,t='#2f5f9e');a('pingp',4.55,-3.15,yaw=W);a('hoopw',6.5,.55,1.62,E,wl=3);a('gm_foos',-.55,-1.35,yaw=W);a('sc_lkr',-.90,2.18,yaw=D);a('sc_lkr',.05,2.18,yaw=D);a('gm_dumb',5.20,2.05,yaw=D) if 0 else None;a('gm_bnch',2.30,-3.90,yaw=0) if 0 else a('gm_bnch',-.50,-4.15);a('gm_dumb',1.55,-4.73);a('sc_bnc',2.25,2.02,yaw=D);b=a('sc_cub',6.27,2.15 if 0 else -1.05,yaw=E)
    a('bball2',5.35,1.75);a('bball2',5.75,1.40);a('ball',5.45,1.15);a('yogam',4.65,2.10,yaw=8);a('sc_br2',2.60,2.4,1.45,D,wl=2) if 0 else None;a('sc_clk',4.55,-5.0,1.75,N,wl=0);a('sc_wmp',-1.38,.55,1.35,W,wl=1);a('gm_tmil',3.05,-3.75) if 0 else None
    o.c('sc_flu',(3.0,-3.0),(5.4,-3.0),(4.6,.4),(2.6,.4),(-.5,-3.2),(-.4,.8));o.f('cellar',['w_floor0',None],['panel','#f1eee4'],['paint','#f0ead8'])
def church(o):
    a,on=o.a,o.on
    a('tvw',-2.55,-6.2,1.22,N,wl=0);a('go_sbd',-2.55,-5.92) if 0 else a('go_cof',-2.55,-4.35);a('go_sof',-2.55,-2.85,yaw=D);a('go_arm',-3.72,-3.90,yaw=115);a('beanb',-1.30,-4.45,yaw=-125,t='#7a4a93');a('gm_popc',-.75,-5.84,t='#3a3d42');a('gm_wine',.95,-6.02);t=a('rtab2',1.05,-4.25);a('go_din',.35,-4.25,yaw=W);a('go_din',1.75,-4.25,yaw=E);on(t,0,.746,0,'chess')
    a('gm_cask',2.45,-5.72);a('no_drm',-3.35,-1.75,yaw=D+25);a('go_sid',-1.25,-2.95);a('go_shl',.10,-1.34,yaw=D);a('go_bel',1.55,-1.65);a('go_can',.0,-1.0) if 0 else None;a('go_scn',-4.2,-5.1,1.62,W,wl=1,lit=1);a('go_scn',-4.2,-2.6,1.62,W,wl=1,lit=1);a('go_tap',-1.75,-1.12,1.25,D,wl=2)
    o.c('lf_cei' if 0 else 'cs_cei' if 0 else 'tu_cei',(-2.5,-3.8),(.8,-4.6),(1.4,-2.3));o.f('cellar',['flagt',None],['limest','#e8dfcc'],['ashlar','#d9cdb4'])
HS=dict(castle=castle,tudor=tudor,lodge=lodge,school=school,church=church)
def rows(h):o=Hs(h);HS[h](o);return o.L,o.S
if __name__=='__main__':
    A=sys.argv[1:];CT={e['id'] for e in json.load(open('site/catalog.json'))};MT=json.load(open('site/mats.json'))
    for h in [x for x in A if x in HS] or HS:
        L,S=rows(h);miss={r[1] for r in L}-CT;print(h,len(L),'missing:',miss,{v[0] for v in S.values()}-set(MT)-{'paint'})
        if '--write' in A and not miss:
            f=f'site/start_{h}.json';J=json.load(open(f));J['i']=[r for r in J['i'] if not 71000<r[0]<71900]+L;J['s'].update(S);json.dump(J,open(f,'w'),separators=(',',':'))
