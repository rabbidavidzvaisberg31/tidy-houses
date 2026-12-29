"""The furnishing of the floors between the lobby and the penthouse: one function for each floor; start_penta.py and so on call run('a')."""
import tower as TW
from startlib import *
C=__import__('catl').cat();SZ={i:e['s'] for i,e in C.items()}
class Fit(House):
    def __init__(s,p):super().__init__('pent'+p);s.p_=p;s.I={q[0]:i for i,q in enumerate(s.R)};s.x={}
    def rm(s,r):q=s.R[s.I[r]];return q[2],q[3],q[4],q[5],q[8],q[9]
    def p(s,r,wall,u,id,t=None,y=0,gap=.025):   # against a wall of the room, its middle at u along the wall
        x0,x1,z0,z1,b,_=s.rm(r);d=SZ[id][2]/2+gap;x,z=((u,z0+d),(x0+d,u),(u,z1-d),(x1-d,u))[wall];s.y=b;return s.a(id,x,z,y,YAW[wall],t)
    def m(s,r,x,z,id,yaw=0,t=None,y=0):s.y=s.rm(r)[4];return s.a(id,x,z,y,yaw,t)
    def hw(s,r,wall,u,y,id,t=None):return s.w(s.I[r],wall,u,y,id,t)
    def l(s,r,x,z,id,t=None,on=1):return s.c(s.I[r],x,z,id,t,on)
    def top(s,h,id,lx=0,lz=0,yaw=0,t=None,ly=None):return s.on(h,lx,SZ[s.L[h-1][1]][1] if ly is None else ly,lz,id,yaw,t)
    def run(s,r,wall,u,ids,t=None,dirn=1):   # cabinets side by side from u on
        o=[]
        for i in ids:
            if isinstance(i,(int,float)):u+=dirn*i;continue
            w=SZ[i][0];o.append(s.p(r,wall,u+dirn*w/2,i,t));u+=dirn*(w+.003)
        return o
    def bathA(s,r,tub,toi,snk,mir,tt=None,ts=None):   # the tub along the outside wall, toilet and basin side by side on the back wall
        x0,x1,z0,z1,b,_=s.rm(r);u=x1-SZ[snk][0]/2-.02;s.p(r,1,z0+SZ[tub][0]/2+.03,tub,tt);s.p(r,0,u,snk,ts);s.p(r,0,u-SZ[snk][0]/2-SZ[toi][0]/2-.04,toi,tt);s.hw(r,0,u,1.62,mir);s.m(r,x0+1.22,z1-.75,'bmat',90,tt);s.hw(r,2,(x0+x1)/2+.1,1.25,'towbar')
    def bathB(s,r,sh,toi,snk,mir,tt=None,ts=None):   # narrow room behind the elevator: shower and toilet to the right, basin by the door
        x0,x1,z0,z1,b,_=s.rm(r);s.p(r,3,z1-SZ[sh][0]/2-.02,sh,tt);s.p(r,3,z0+SZ[toi][0]/2+.06,toi,tt);u=x0+SZ[snk][0]/2+.10;s.p(r,2,u,snk,ts);s.hw(r,2,u,1.62,mir);s.m(r,x0+.62,z0+.62,'bmat',0,tt)
def landing(F,n,lamp='de_flu'):
    r=f'lh{n}';F.l(r,-1.75,-3.15,lamp);F.l(r,.55,-3.15,lamp);F.l(f'tr{n}',.68,-4.7,'flush');F.m(f'tr{n}',-.23,-4.905,'ap_chu',90);F.p(f'tr{n}',3,-4.67,'ap_slm');F.m(f'sw{n}',-.55,-5.92,'ap_hos',90);F.hw(f'lh{n}',0,.675,2.36,'ap_exi');F.hw(f'tr{n}',0,.825,2.36,'ap_exi');F.hw(f'tr{n}',3,-4.7,1.25,'exting' if C['exting']['k']=='w' else 'ws_fak');F.p(f'lh{n}',0,-.40,'exting')
    F.l(f'lc{n}',TW.LX,TW.LZ,'flush')
def stair(F,r,lamp='lf_cei'):x0,x1,z0,z1,b,_=F.rm(r);F.l(r,5.45,-6.4,lamp);F.l(r,1.2,-5.9,lamp)
# ------------------------------------------------------------------ level 2: for everybody in the building
def f2(F):
    n=2;landing(F,2);r='lh2';F.p(r,2,.75,'og_sta');F.p(r,2,-2.05,'pr_ch2');F.hw(r,2,.75,1.65,'cork')
    r='gal';F.m(r,-.85,-.25,'rugar2');b=F.p(r,2,-2.62,'lf_lok') if 'lf_lok' in SZ else F.p(r,2,-2.62,'umbst') if 'umbst' in SZ else None
    F.p(r,1,.75,'pr_pst');F.top(len(F.L),'pfern');F.p(r,3,.75,'vn_ben');F.p(r,3,-1.60,'tw_pen');F.hw(r,0,-2.40,1.55,'a_sculls');F.hw(r,0,.72,1.55,'a_apples');F.hw(r,1,.72,1.75,'a_orchrd');F.hw(r,3,.72,1.72,'a_mongar');F.l(r,-.85,-.35,'ph_cha')
    r='big'
    for i,z in enumerate((3.46,5.80)):   # one long table down the middle of the room
        t=F.m(r,.42,z,'lf_tab',90)
        for dz in(-.72,0,.72):
            for e in(-1,1):F.m(r,.42+e*.74,z+dz,('lf_din','pr_ch2','lh_din','sc_din')[(i+int(dz*2)+(e>0))%4],-90 if e>0 else 90)
        F.top(t,('kc_lof','tu_rst')[i],-.55,.10);F.top(t,('fltuy','fltul')[i],.05,0);F.top(t,('cg_mug','tu_tea')[i],.62,-.12,20)
        F.l(r,.42,z,'lf_pul')
    F.m(r,.42,4.55,'rugs4',90,'#c9b08a');F.p(r,2,0,'no_con');F.top(len(F.L),'tu_rad',-.2);F.hw(r,2,0,1.72,'cg_sun');F.p(r,2,2.75,'pfiddle');F.p(r,2,-2.75,'mlemt')
    F.p(r,0,-2.53,'lf_shl');F.hw(r,3,4.35,1.65,'a_merien');F.p(r,3,4.35,'pr_lbk');q=len(F.L);F.top(q,'sc_apl',-.45);F.top(q,'kc_tea',.1);F.top(q,'sc_hbl',.55);F.hw(r,0,2.78,1.9,'vn_sco');F.hw(r,0,.72,1.9,'vn_sco');F.hw(r,1,4.35,1.6,'th_kit')
    r='pkit';o=None
    # along the back and the long left wall under and between the windows: sink at the back, range between the windows
    F.p(r,0,-6.54+.93/2+.02,'fridge','#d8dcda');F.p(r,0,-5.12,'lf_snk');F.p(r,0,-4.34,'lf_bas');F.p(r,0,-3.68,'lf_drw');F.hw(r,0,-5.12,1.80,'kup2','#8fa39a');F.hw(r,0,-4.34,1.80,'kup','#8fa39a');F.hw(r,0,-3.70,1.80,'kup','#8fa39a')
    F.p(r,1,1.55,'lf_rng' if 'lf_rng' in SZ else 'krange');F.hw(r,1,1.55,2.12,'khood');F.m(r,-4.85,1.15,'lf_isl',90);q=len(F.L);F.top(q,'kc_wok',-.45,0,0,None,.92);F.top(q,'kc_rck',.45,.1,0,None,.92);F.p(r,3,.95,'sc_crd');F.p(r,2,-6.02,'gm_popc')
    F.l(r,-4.85,1.15,'lf_lin');F.l(r,-4.85,-1.35,'lf_cei');F.l(r,-4.85,3.1,'lf_cei');F.m(r,-4.95,3.0,'rugj1')
    r='lot'
    F.p(r,1,4.80,'cg_cr4');F.p(r,2,-3.98,'tw_lot')
    k=F.m(r,-5.05,5.70,'pr_lib',90);F.top(k,'lh_log',0,.0);F.top(k,'sc_tlp',.55,-.1);F.top(k,'sc_hbl',-.5,.1);F.m(r,-5.72,5.70,'pr_dch',90)
    F.hw(r,0,-6.0,1.65,'cork');F.l(r,-4.9,5.9,'sc_pen')
    r='play';F.m(r,5.0,.3,'rugar7',90);F.p(r,0,4.55,'tw_pup');F.p(r,0,5.95,'toych');F.p(r,1,.95,'dollh');F.p(r,1,-1.15,'chalk');F.m(r,5.35,.1,'ktable');[F.m(r,5.35+a,.1+b,'kchair',c) for a,b,c in((-.52,0,90),(.52,0,-90),(0,.52,180))];F.m(r,5.78,3.0,'th_bag',-60);F.p(r,3,1.55,'cubby')
    F.p(r,2,6.0,'rhorse');F.top(len(F.L)-1,'blocks',-.3);F.top(len(F.L)-2,'bear',.25);F.l(r,4.9,-.6,'th_cei');F.l(r,4.9,2.6,'th_cei');F.hw(r,0,5.95,1.75,'th_bir');F.hw(r,1,.95,1.75,'tw_pus')
    r='game';F.m(r,4.75,6.62,'gm_foos',90)
    F.hw(r,1,6.92,1.6,'dartb' if C['dartb']['k']=='w' else 'gm_cues');F.m(r,5.92,5.28,'sv_bag',-90);F.p(r,0,3.80,'tu_sid');F.top(len(F.L),'tu_chs');F.l(r,4.75,6.6,'lf_pul')
    r='cwc';F.p(r,0,2.05,'toilet');F.p(r,0,2.72,'psink');F.hw(r,0,2.72,1.62,'vn_mir');F.l(r,2.36,-.4,'sc_flu');F.p(r,2,2.42,'hamper');F.m(r,2.5,-1.05,'bmat',0,'#7f9aa6');F.hw(r,3,.65,1.55,'a_fbat');F.hw(r,3,-1.0,1.25,'towbar')
    r='fix';F.p(r,0,3.05,'ws_ben');F.hw(r,0,3.05,1.72,'ws_pbt');F.p(r,0,4.62,'ws_chr');F.p(r,0,5.30,'ws_bsw');F.p(r,2,5.55,'ws_brl');F.hw(r,2,5.55,1.65,'ws_pbb');F.hw(r,2,3.20,1.65,'cg_bik','#c8453c')
    F.p(r,0,6.05,'ws_vac');F.l(r,3.1,-3.9,'ws_lgt');F.l(r,5.3,-3.7,'ws_lgt');k=4;F.p(r,1,-4.62,'sc_stl')
    r='gsl';F.p(r,2,-5.35,'vn_set');F.m(r,-5.3,-3.45,'rugvk1');F.p(r,1,-3.05,'vn_pst');F.top(len(F.L),'pfern');F.p(r,0,-6.02,'vn_vit');F.p(r,2,-3.72,'vn_cot');F.l(r,-4.9,-3.45,'vn_sky');F.hw(r,2,-5.35,1.72,'a_teapot');F.p(r,3,-4.05,'vn_con');F.top(len(F.L),'vn_man')
    r='gsb';b=None
    F.p(r,1,-6.70,'vn_bed')
    F.p(r,1,-5.50,'vn_nst');F.top(len(F.L),'vn_tbl');F.p(r,3,-5.70,'vn_drs');F.m(r,-3.75,-6.25,'rugvc1',90);F.l(r,-4.9,-6.2,'vn_lus');F.hw(r,2,-3.62,1.65,'a_genera')
    F.bathB('gst','ct_shwr','toilet','ct_basn','vn_mir');F.l('gst',-1.95,-6.95,'vn_bul')
    F.paint('lh2','#e3d3b2');F.paint('gal','#c9d6cf');F.paint('big','#e9d7a8');F.S['big.2']=['brick',None];F.paint('pkit',['subway','#eef0ea']);F.S['pkit.3']=['paint','#d98a5a'];F.S['pkit.2']=['paint','#d98a5a'];F.paint('lot','#7fa39a');F.paint('play','#f0cf82');F.S['play.3']=['paint','#8fc0c9'];F.paint('game','#46607a');F.paint('cwc',['kitkat','#9cc0b4']);F.paint('fix','#d9dcd6');F.paint('gsl','#e6e0cf');F.paint('gsb','#b9c9c4');F.paint('gst',['vitro','#dfe8e4'])
    F.floor(gal='terraz',big='w_oak',pkit='check',lot='w_oak',play='linol',game='w_walnut',cwc='hexa',fix='concr',gsl='w_oak',gsb='w_oak',gst='penny')
def small(F,n,west,east):landing(F,n);F.p(f'lh{n}',2,-.6,west);F.m(f'lh{n}',-2.55,-3.10,'dmat',90);F.m(f'lh{n}',.98,-3.12,'dmat',-90)
# ------------------------------------------------------------------ level 3: two musicians; a costume maker
def f3(F):
    landing(F,3);F.p('lh3',2,-.75,'or_std');F.p('lh3',2,.45,'dr_frm','#c8a27a');F.hw('lh3',2,-1.9,1.6,'a_lute');F.m('lh3',-2.62,-3.10,'dmat',90);F.m('lh3',.95,-3.12,'dmat',-90)
    r='we3';F.hw(r,1,-3.98,1.70,'sc_hok');F.l(r,-3.88,-3.4,'sv_cei');F.hw(r,3,-4.10,1.6,'a_rosbwl')
    r='wt3';F.bathA(r,'sl_tub','toilet','psink','cg_mir',None);F.l(r,-5.4,-3.4,'sv_cei')
    r='wb3';F.p(r,2,-5.50,'sv_rnd');F.p(r,3,-5.62,'sv_drs');k=len(F.L);F.top(k,'sv_opt',.45);F.top(k,'sv_grp',-.3);F.hw(r,3,-5.62,1.65,'sv_mir');F.l(r,-4.7,-6.4,'sv_swg');F.m(r,-4.9,-7.0,'rugsh1',0,'#d98a4a');F.hw(r,1,-5.02,1.6,'sv_owl')
    r='wc3';F.p(r,2,-1.75,'closet');F.p(r,3,-7.10,'hamper');F.l(r,-1.75,-6.95,'sv_cei')
    r='wk3';F.run(r,0,-6.52,['sv_bas','sv_snk','sv_bas'],'#d9a441');F.hw(r,0,-5.47,1.85,'sv_upr','#d9a441')
    F.run(r,3,-.80,['sv_frg',.01,'sv_bs2','sv_rng'],None);F.hw(r,3,-.80+.91+.603+.38,1.78,'sv_hud')
    F.m(r,-5.76,.05,'no_pat');[F.m(r,-5.76+a,.05+b,'sv_chr',c,'#c8653f') for a,b,c in((0,-.62,0),(0,.62,180))];F.top(len(F.L)-2,'sv_per',.12);F.l(r,-4.9,-.35,'sv_spt')
    r='wd3';F.m(r,-1.05,-1.02,'el_kit',-20);F.p(r,1,-1.55,'el_stk');F.p(r,1,-.80,'el_amp');F.p(r,1,-.18,'el_gtr');F.p(r,1,.30,'el_bas');F.p(r,3,.62,'el_2ti');F.m(r,-2.0,-1.62,'el_mic');F.m(r,-1.75,.15,'el_ped',180);F.m(r,-1.5,-.7,'rugrr2',0)
    [F.hw(r,w,u,1.75,'el_foa','#6b4a66') for w,u in((0,-2.55),(0,-1.85),(0,-.75),(1,-1.0),(3,-1.4),(3,-.70))];F.hw(r,1,.05,1.75,'ps_pct');F.l(r,-1.6,-.4,'sv_spt')
    r='wl3';F.m(r,-1.20,4.25,'grandp',-90);F.m(r,-2.45,4.25,'pstool');F.p(r,1,4.65,'sv_sof','#8a4b2f');F.m(r,-4.72,4.65,'sv_cof',90);F.top(len(F.L),'vn_met',.35);F.top(len(F.L)-1,'fltuy',-.2);F.m(r,-4.6,4.6,'rugsh',90,'#c97b3a')
    F.p(r,2,-3.35,'or_pod');c=[(-4.55,6.95,150,'or_cel'),(-5.35,6.55,120,'or_vio')]
    F.m(r,-5.95,7.05,'or_cel',140);F.m(r,-5.15,7.10,'no_bas',165);F.p(r,1,2.15,'or_vla');F.p(r,3,2.45,'sv_str');k=len(F.L);F.top(k,'recds' if 'recds' in SZ else 'sv_crt',-.45);F.hw(r,3,2.45,1.85,'a_gpiano');F.hw(r,3,6.30,1.70,'cg_rcd');F.p(r,3,6.55,'sv_crt');F.p(r,2,-.42,'prubber')
    F.p(r,0,-3.60,'no_sax');F.hw(r,0,-3.60,1.75,'a_circus');F.l(r,-4.6,4.6,'sv_glb');F.l(r,-1.9,6.2,'sv_bal',None,0);F.l(r,-1.9,2.6,'sv_cei');F.p(r,0,-1.10,'sv_flo' if 'sv_flo' in SZ else 'sv_pol')
    # east: the costume maker
    r='ee3';F.l(r,2.5,-3.0,'no_bul');F.hw(r,0,2.05,1.65,'a_vgself')
    r='et3';F.p(r,1,-4.72,'ct_shwr');F.p(r,0,2.98,'psink');F.hw(r,0,2.98,1.62,'ys_mir' if 'ys_mir' in SZ else 'de_med');F.p(r,1,-4.05,'toilet');F.l(r,2.5,-4.5,'no_bul');F.m(r,2.75,-4.25,'bmat',90,'#c79a96')
    r='eb3';F.p(r,0,5.72,'no_bd2');F.p(r,0,4.74,'no_sto');F.top(len(F.L),'no_tbl');F.p(r,1,-4.43,'no_wdr');F.p(r,2,5.55,'no_trk');F.hw(r,2,5.0,1.70,'a_dance');F.l(r,5.1,-3.7,'no_chd');F.m(r,5.0,-3.0,'rugwr1')
    r='ek3';F.run(r,0,3.30,['tu_frg','sl_bas',.004,'sl_ckt','sl_snk']);F.hw(r,0,3.30+.743+.60+.007+.45,1.85,'sl_hod');F.hw(r,0,6.05,1.86,'sl_upr');F.m(r,5.80,.35,'no_caf');F.m(r,5.80,-.27,'sl_chr',0);F.m(r,5.80,.97,'sl_chr',180);F.top(len(F.L)-2,'kc_tea');F.l(r,4.7,-.4,'de_flu');F.p(r,2,3.80,'sl_trs')
    r='ed3'
    F.run(r,1,-2.10,['sc_cub',.05,'mk_cb'],None);F.p(r,0,1.12,'ps_trk');F.hw(r,0,1.10,1.75,'dr_hts');F.p(r,3,.72,'treadl' if 'treadl' in SZ else 'st_mac');F.hw(r,3,.72,1.65,'a_emmav');F.p(r,3,-1.55,'ps_maq');F.l(r,1.6,-.4,'no_fan');F.m(r,1.75,-.2,'rugro1',90)
    q=[k for k,x in enumerate(F.L) if x[1]=='mk_cb'][-1]+1
    r='el3';t=F.m(r,3.35,4.70,'sc_tab');F.top(t,'st_mac',-.72,0);F.top(t,'st_qlt',.05,.12);F.top(t,'st_srg',.78,-.15);F.top(t,'st_emb',.62,.3);F.m(r,2.62,5.52,'sc_stl');F.m(r,4.15,3.85,'sc_stl')
    F.hw(r,1,2.70,1.72,'tw_thr');F.p(r,1,2.72,'no_con');F.top(len(F.L),'fltul',.2);F.p(r,1,4.55,'lf_rck');F.m(r,.62,5.75,'dr_sut',90)
    F.p(r,3,4.65,'dr_mir');F.m(r,4.98,6.62,'dr_frm',-150,'#5b7f9a');F.p(r,2,6.05,'dr_ste');F.p(r,2,3.25,'ps_lov','#8d3a4c');F.p(r,0,3.35,'tw_pen');F.hw(r,1,5.95,1.65,'a_madx');F.p(r,1,7.05,'chest6')
    F.l(r,3.35,4.70,'sputnik');F.l(r,1.5,6.4,'sc_flu');F.l(r,5.4,2.7,'sc_flu');F.m(r,3.3,4.7,'rugmg4');F.p(r,0,6.10,'dr_val')
    F.paint('lh3','#e0c9b0');F.paint('we3','#e8d3a6');F.paint('wt3',['vitro','#d9a86a']);F.paint('wb3','#b8694a');F.paint('wc3','#e8d3a6');F.paint('wk3','#e9dfc4');F.S['wk3.0']=['zellige','#d6b06a'];F.paint('wd3','#4d3547');F.paint('wl3','#2f6266');F.S['wl3.1']=['slatw',None];F.floor(we3='chevron',wt3='penny',wb3='w_walnut',wc3='w_walnut',wk3='check',wd3='w_floor3',wl3='w_walnut')
    F.paint('ee3','#efe1d6');F.paint('et3',['vitro','#e3b7b0']);F.paint('eb3',['wrose',None]);F.paint('ek3','#f0dcd2');F.S['ek3.0']=['subway','#f1c9c0'];F.paint('ed3','#7b4257');F.paint('el3','#f3e8dc');F.S['el3.0']=['paint','#d98d84'];F.floor(ee3='check',et3='hexa',eb3='w_oak',ek3='check',ed3='w_oak',el3='w_oak')
def rail(F,r,wall,pts,y=2.50):   # shelves for the toy train: (middle, model) along a wall
    for u,i in pts:F.hw(r,wall,u,y-.069,i)
# ------------------------------------------------------------------ level 4: a toymaker and twins
def f4(F):
    landing(F,4);F.p('lh4',2,.55,'rhorse','#d9b48a');F.m('lh4',-1.10,-2.62,'dmat',180);F.p('lh4',2,-2.10,'cg_skb');F.hw('lh4',2,-2.10,1.6,'ps_pbl')
    r='tfoy';F.m(r,-.85,-.3,'rugrb4');F.p(r,1,.75,'cubby');F.top(len(F.L),'bs_trn',.2);F.top(len(F.L)-1,'th_squ',-.35);F.p(r,3,.72,'tw_pen');F.p(r,0,.62,'pr_win');F.hw(r,1,.75,1.75,'th_kit');F.hw(r,0,.62,1.6,'a_bubble');F.hw(r,1,-1.55,1.65,'pr_hok');F.l(r,-.85,-.35,'cg_jar');F.p(r,2,.78,'sc_blk' if 'sc_blk' in SZ else 'bh_blk')
    r='tliv';F.m(r,.1,4.7,'rugcf4');F.m(r,.15,5.0,'sl_trn');F.p(r,1,4.62,'pr_set','#c06a3a');F.p(r,1,6.75,'pr_end');F.top(len(F.L),'pr_tb2');F.p(r,3,2.62,'th_tre');F.p(r,3,6.55,'bs_dol');F.m(r,1.62,6.55,'pr_arm',-160,'#4f7f7a');F.p(r,2,0.,'pr_med');F.top(len(F.L),'tv');F.p(r,2,-2.72,'pfiddle')
    F.p(r,0,-2.45,'pr_pst');F.top(len(F.L),'pfern');F.hw(r,1,4.62,1.65,'cg_plk');F.hw(r,3,6.55,1.80,'tw_pus');F.hw(r,0,1.55,1.60,'a_montma');F.l(r,0,4.6,'pr_pen');F.l(r,-1.9,2.8,'pr_bul');F.l(r,1.9,6.6,'pr_bul')
    rail(F,r,0,((-2.15,'tw_rl2'),(-.15,'tw_rl2'),(1.85,'tw_rl2'),(2.995,'tw_rls')));F.hw(r,1,1.685,2.569-.0,'tw_tun');F.hw(r,3,1.685,2.569,'tw_tun');F.m(r,-.35,1.685,'tw_trn',0,None,2.462)
    r='tdin';t=F.m(r,4.95,5.25,'pr_din',90);[F.m(r,4.95+e*.72,5.25+a,'pr_chr',-90 if e>0 else 90) for e in(-1,1) for a in(-.6,0,.6)];F.top(t,'fltuy',0,0);F.top(t,'tu_pie',.5,.1);F.p(r,1,2.65,'pr_sid');F.top(len(F.L),'pr_man') if SZ['pr_sid'][1]<1 else F.l(r,4.95,5.25,'pr_lin');F.hw(r,1,6.55,1.65,'a_strawb');F.p(r,1,6.55,'pr_pst');F.top(len(F.L),'ppink');F.p(r,2,3.72,'plntb')
    rail(F,r,0,((4.27,'tw_rl2'),(5.42,'tw_rls'),(5.72,'tw_rls'),(6.02,'tw_rls')));F.hw(r,1,1.685,2.569,'tw_tun');F.hw(r,3,1.60+.19+.012,2.431,'tw_rlc');rail(F,r,3,((2.99,'tw_rl2'),(4.99,'tw_rl2')));F.p(r,3,5.62,'tw_sta',None,2.449)
    r='tkit';F.p(r,1,-1.72,'de_fri','#c8453c');F.p(r,0,5.87,'pr_sin');F.hw(r,0,5.87,1.86,'pr_upr');F.p(r,3,-1.13,'pr_bs2');F.p(r,1,.30,'krange','#c8453c');F.hw(r,1,.30,2.12,'khood');F.p(r,1,1.07,'pr_bs1');F.hw(r,1,1.07,1.80,'kup','#c89a62');F.top(len(F.L)-1,'standm');F.p(r,3,1.12,'pr_bs1');F.top(len(F.L),'kc_waf',-.15);F.l(r,4.9,-.4,'pr_sky')
    r='twrk';F.p(r,0,2.72,'ws_ben');F.hw(r,0,2.72,1.72,'ws_pbw');F.top(len(F.L)-1,'bs_trn',-.5);F.top(len(F.L)-2,'mboat',.2);F.top(len(F.L)-3,'ws_pla',.75);F.p(r,0,4.18,'ws_scr' if SZ['ws_scr'][1]>.7 else 'ws_bsw');F.p(r,0,5.62,'lf_shl');k=len(F.L);[F.on(k,x,y,.0,i) for x,y,i in((0,SZ['lf_shl'][1],'ctrai'),)];F.p(r,2,5.70,'ws_brl');F.top(len(F.L),'ws_3dp',-.3);F.hw(r,2,5.70,1.75,'ws_drb');F.p(r,2,2.95,'ws_bsn' if SZ['ws_bsn'][1]>.7 else 'ws_dpr');F.p(r,2,3.70,'ws_vac');F.l(r,2.8,-3.9,'ws_lgt');F.l(r,5.3,-3.7,'ws_lgt');F.m(r,2.72,-4.0,'ws_mat')
    r='tlau';F.p(r,0,1.92,'washer');F.p(r,0,2.55,'dryer');F.top(len(F.L)-1,'deterg');F.hw(r,0,2.25,1.75,'kup2');F.p(r,2,2.36,'gm_jars');F.p(r,3,.62,'hamper');F.hw(r,1,.72,1.7,'ct_pegr');F.l(r,2.36,-.4,'pr_bul')
    r='tpas';F.m(r,-3.725,-1.55,'sc_hop',0);F.l(r,-3.725,-3.4,'pr_bul');F.l(r,-3.725,.4,'pr_bul');[F.hw(r,w,u,1.6,i) for w,u,i in((3,-1.85,'a_shoes'),(1,-1.55,'a_calves'),(3,.75,'a_pinkfl'))]
    r='ttwn';F.p(r,3,3.78,'cs_tow');F.p(r,3,6.55,'th_bed');F.m(r,-3.62,5.13,'th_stu');F.top(len(F.L),'th_msh');F.p(r,0,-5.62,'th_tre');F.p(r,1,4.65,'toych');F.top(len(F.L),'bunny',.2);F.top(len(F.L)-1,'bear',-.2);F.l(r,-4.9,2.4,'tw_moo');F.l(r,-4.9,6.3,'th_cei');F.m(r,-5.6,2.75,'rugsun2');F.hw(r,3,5.13,1.65,'cg_clk')
    F.hw(r,3,1.685,2.569,'tw_tun');rail(F,r,0,((-4.27,'tw_rl2'),(-5.42,'tw_rls'),(-5.72,'tw_rls'),(-6.02,'tw_rls')));F.hw(r,0,-6.54+.19+.012,2.431,'tw_rlc');rail(F,r,1,((2.99,'tw_rl2'),(4.99,'tw_rl2')))
    r='tstu';F.p(r,0,-5.62,'tw_pup');[F.m(r,-5.62+a,b,'th_stu') for a,b in((-.50,-.62),(.0,-.45),(.45,-.72))];F.hw(r,2,-5.42,1.62,'tw_pus');F.m(r,-5.42,1.00,'obed',90);F.l(r,-5.4,-.3,'th_cei');F.p(r,0,-4.66,'th_crt');F.hw(r,3,-1.35,1.75,'ps_pct');F.m(r,-5.6,-.55,'rugr2',0,'#d9a62e')
    r='tfb';F.bathA(r,'lh_tub','toilet','ct_basn','cg_mir');F.l(r,-5.6,-3.4,'pr_bul');F.p(r,2,-5.9,'hamper');F.m(r,-6.3,-2.7,'duck',60)
    r='tmb';F.p(r,2,-5.60,'pr_bed');F.p(r,3,-5.62,'pr_wdr');F.p(r,0,-6.22,'pr_nst');F.top(len(F.L),'pr_tbl');F.p(r,0,-3.55,'pr_ch2');F.l(r,-4.7,-6.4,'pr_fan');F.m(r,-5.2,-7.05,'rugsq1');F.hw(r,2,-5.60,1.75,'a_hayst')
    F.bathB('tmt','ct_shwr','toilet','ct_basn','lf_mir');F.l('tmt',-1.95,-6.95,'pr_bul')
    F.paint('lh4','#e8c987');F.paint('tfoy','#7fa8a0');F.paint('tliv','#f0dfb8');F.S['tliv.0']=['paint','#4f8f94'];F.paint('tdin','#4f8f94');F.paint('tkit',['subway','#f3e6c8']);F.S['tkit.3']=['paint','#e7b45a'];F.S['tkit.2']=['paint','#e7b45a'];F.paint('twrk','#dfe3d8');F.paint('tlau','#a9c9c4');F.paint('tpas','#f2d49a');F.paint('ttwn','#8fc0c9');F.S['ttwn.2']=['paint','#ef9f6a'];F.S['ttwn.3']=['paint','#ef9f6a'];F.paint('tstu','#3f3f6e');F.paint('tfb',['vitro','#9fd0d4']);F.paint('tmb','#a7b79a');F.paint('tmt',['vitro','#d3dfcf'])
    F.floor(tfoy='check',tliv='w_oak',tdin='w_oak',tkit='linol',twrk='plyb',tlau='linol',tpas='w_oak',ttwn='w_floor1',tstu='w_floor1',tfb='penny',tmb='w_oak',tmt='hexa')
# ------------------------------------------------------------------ level 5: a collector of plants; a stargazer
def f5(F):
    landing(F,5);F.p('lh5',2,-.75,'prubber');F.p('lh5',2,.5,'marmi') if SZ['marmi'][1]>.7 else F.p('lh5',2,.55,'og_sta');F.top(len(F.L),'marmi') if SZ['marmi'][1]<=.7 else F.hw('lh5',2,-2.0,1.6,'a_olive');F.m('lh5',-2.62,-3.10,'dmat',90);F.m('lh5',.95,-3.12,'dmat',-90)
    r='we5';F.hw(r,1,-3.98,1.72,'th_peg');F.hw(r,3,-4.10,1.5,'wplant');F.l(r,-3.88,-3.4,'th_cei')
    r='wt5';F.p(r,1,-3.80,'th_tub');F.p(r,0,-4.98,'th_toi');F.p(r,2,-5.95,'th_van');F.hw(r,2,-5.95,1.72,'th_mir');F.l(r,-5.4,-3.2,'th_cei');F.l(r,-5.02,-4.05,'hpoth',None,0);F.hw(r,0,-5.95,1.55,'wplant');F.m(r,-5.1,-3.3,'bmat',90,'#5d7f5a')
    r='wb5';F.p(r,2,-5.55,'th_hbd');F.p(r,0,-6.20,'th_nst');F.top(len(F.L),'th_jar');F.p(r,3,-5.62,'th_drs');F.p(r,0,-3.62,'pfiddle');F.l(r,-4.6,-6.3,'th_chd');F.m(r,-5.0,-7.0,'ruglf1');F.hw(r,3,-5.62,1.65,'th_lvs')
    r='wc5';F.p(r,2,-1.75,'th_war');F.p(r,3,-7.10,'th_crt');F.l(r,-1.75,-6.95,'th_cei')
    r='wk5';F.run(r,0,-6.52,['th_frg','th_snk','th_bas']);F.hw(r,0,-5.52,1.78,'th_upr');F.run(r,3,-.80,['th_bas','th_rng','th_bs2']);F.hw(r,3,-.80+.603+.28,2.12,'khood');F.hw(r,3,.90,1.80,'th_hrb');F.m(r,-5.74,.05,'ct_fold');F.top(len(F.L),'mherb');F.m(r,-5.74,-.62,'th_chr',0);F.m(r,-5.74,.74,'th_chr',180);F.l(r,-4.9,-.35,'th_jrs')
    r='wd5';F.run(r,0,-3.08,['bk_gro',.05,'bk_gst']);F.p(r,1,-.35,'bk_gtm') ;F.p(r,3,-.45,'bk_gmc');F.m(r,-1.55,-.2,'cg_bxp',90);F.m(r,-1.05,1.0,'ps_wat',30);F.p(r,2,-.62,'st_stl');F.l(r,-1.6,-.4,'ws_lgt')
    r='wl5';F.m(r,-1.12,4.62,'greeh',0);F.m(r,-1.12,4.35,'gd_ptb' if 'gd_ptb' in SZ else 'bk_gtw');F.m(r,-1.62,5.3,'mherb',90);F.p(r,1,4.65,'th_sof');F.m(r,-4.62,4.65,'th_cof',90);F.top(len(F.L),'th_nbk',.1);F.top(len(F.L)-1,'th_gor',-.2);F.m(r,-4.55,4.65,'ruglf',90)
    F.m(r,-.80,2.30,'ppalm');F.m(r,-5.88,7.02,'pmonst');F.p(r,2,-3.60,'mlemt');F.p(r,2,-2.95,'prubber');F.p(r,0,-3.62,'th_shl');k=len(F.L);F.top(k,'pfern',.0);F.l(r,-3.35,6.30,'swing',None,0);F.l(r,-4.1,2.45,'no_frn',None,0);F.l(r,-2.95,3.0,'sv_frn',None,0);F.p(r,2,-.48,'polive');F.m(r,-6.15,2.05,'pfiddle');F.l(r,-4.6,4.6,'th_chd');F.l(r,-2.2,2.4,'th_cei');F.hw(r,0,-1.05,1.65,'a_irises')
    F.p('bw5',2,-1.65,'fbox')
    r='ee5';F.l(r,2.5,-3.0,'vn_bul');F.hw(r,0,2.05,1.65,'a_rouen')
    r='et5';F.p(r,1,-4.72,'ct_shwr');F.p(r,0,2.98,'psink');F.hw(r,0,2.98,1.62,'vn_mdc');F.p(r,1,-4.05,'toilet');F.l(r,2.5,-4.5,'vn_bul');F.m(r,2.75,-4.25,'bmat',90,'#3e4c7b')
    r='eb5';F.p(r,0,5.62,'vn_bed');F.p(r,0,4.50,'vn_nst');F.top(len(F.L),'moonl');F.p(r,1,-4.43,'vn_wdr');F.l(r,5.05,-3.75,'tw_pla');F.p(r,2,5.95,'vn_stl');F.hw(r,2,5.0,1.65,'a_shore');F.m(r,4.75,-3.0,'rugcs1')
    r='ek5';F.run(r,0,3.30,['vn_bs1','vn_rng','vn_sin']);F.hw(r,0,3.76,1.82,'vn_upr');F.hw(r,0,4.73,2.40,'hd_can');F.hw(r,0,5.86,1.82,'vn_upr');F.p(r,3,1.13,'sb_frg');F.m(r,4.05,.92,'vn_cft');F.m(r,4.05,.30,'vn_caf',0);F.top(len(F.L)-1,'vn_cfm');F.l(r,4.8,-.4,'vn_sky')
    r='ed5';F.p(r,1,-1.15,'vn_bks');F.p(r,1,.18,'eh_dsk');k=len(F.L);F.top(k,'sc_orr',-.38);F.top(k,'sc_tlp',.55,-.12);F.m(r,1.15,.18,'vn_arm',-90);F.p(r,0,1.05,'ck_sky');F.p(r,3,.78,'vn_vit');F.hw(r,3,-1.55,1.6,'a_stars');F.hw(r,1,.18,1.70,'sc_sol');F.l(r,1.6,-.4,'sputnik');F.m(r,1.75,-.1,'rugrd2',90)
    r='el5';F.m(r,5.45,6.55,'th_tel',160);F.p(r,1,3.95,'eh_so2','#3e4c7b');F.p(r,1,6.0,'vn_lou');F.m(r,2.10,4.35,'eh_drm');F.top(len(F.L),'globew');F.m(r,2.75,4.7,'rugcs4');F.m(r,3.35,5.65,'sv_bag',-160,'#5a63a8');F.m(r,3.35,3.75,'sv_bag',-40,'#c9962e');F.p(r,3,4.65,'ck_cur') ;F.p(r,2,3.15,'lh_cht');k=len(F.L);F.top(k,'lh_sex',-.3);F.top(k,'lh_spy',.3);F.p(r,0,3.35,'vn_bks');F.p(r,2,.45,'pcal');F.p(r,0,.52,'vn_flo');F.hw(r,1,3.95,1.65,'a_whaler')
    F.l(r,3.1,4.6,'tw_moo');F.l(r,5.3,2.5,'vn_bul');F.l(r,1.2,6.8,'vn_bul');F.p(r,0,6.12,'vn_plt')
    F.p('be5',2,1.65,'fboxl')
    F.paint('lh5','#b9c9b0');F.paint('we5','#dfe6cf');F.paint('wt5',['subway','#a9c9a4']);F.paint('wb5','#8fa67f');F.paint('wc5','#dfe6cf');F.paint('wk5',['subway','#eef2e2']);F.S['wk5.2']=['paint','#7f9f74'];F.S['wk5.1']=['paint','#7f9f74'];F.paint('wd5','#eef0e4');F.paint('wl5','#4c6b4f');F.S['wl5.0']=['canop',None];F.S['wl5.1']=['canop',None];F.floor(we5='flagt',wt5='pebble',wb5='w_oak',wc5='w_oak',wk5='terra',wd5='concr',wl5='terra')
    F.paint('ee5','#2c3560');F.paint('et5',['vitro','#8fa3d0']);F.paint('eb5',['wstar','#3b467f']);F.paint('ek5',['subway','#f2f2ee']);F.S['ek5.2']=['paint','#54619c'];F.S['ek5.3']=['paint','#54619c'];F.S['ek5.1']=['paint','#54619c'];F.paint('ed5','#39447a');F.paint('el5','#2a3358');F.S['el5.1']=['wstar','#2f3a68'];F.floor(ee5='check',et5='bwpenny',eb5='w_walnut',ek5='check',ed5='w_walnut',el5='blackoak')
    F.dark='ed5 el5 eb5'
# ------------------------------------------------------------------ level 6: grandparents, parents and a teenager who all bake
def f6(F):
    landing(F,6);F.p('lh6',2,.55,'ps_bag');F.p('lh6',2,-2.15,'tu_bnc');F.hw('lh6',2,-2.15,1.6,'a_wheat');F.m('lh6',-1.10,-2.62,'dmat',180)
    r='bfoy';F.m(r,-.85,-.3,'ruggr' if 'ruggr' in SZ else 'rughk2');F.p(r,1,.78,'no_con');F.top(len(F.L),'ps_bqt');F.hw(r,1,.78,1.65,'no_mir');F.p(r,3,1.05,'umbst');F.p(r,0,.30,'ps_hat');F.hw(r,1,-1.55,1.6,'a_ginger');F.hw(r,0,-2.40,1.6,'a_rhine');F.l(r,-.85,-.35,'no_chd')
    r='bkit';F.run(r,1,1.66,['ps_frg','ps_bs2','ps_rng','ps_bas']);F.hw(r,1,1.66+.89+.60+.006+.595,2.42,'hd_can','#b87a4a')
    F.p(r,3,2.92,'ps_snk');F.hw(r,3,2.92,1.85,'ps_upr');F.p(r,3,6.52,'ps_buf')
    t=F.m(r,.20,5.75,'tu_ref');[F.m(r,.20,5.75+e*.72,'tu_bnc') for e in(-1,1)];F.top(t,'kc_lof',-.8,.1);F.top(t,'kc_rck',-.3,-.1);F.top(t,'tu_pie',.25,.1);F.top(t,'kc_muf',.78,-.05)
    t=F.m(r,-.55,3.50,'vn_isl');F.top(t,'kc_rol',-.30,.05);F.top(t,'standm',.45,-.12);F.top(t,'kc_brd',.12,.18);F.p(r,2,-2.70,'ps_bag');F.hw(r,2,0,1.55,'tw_gia');F.p(r,0,.95,'tu_wel');F.hw(r,0,-2.45,1.65,'a_oyster')
    F.l(r,.20,5.75,'tu_ch2');F.l(r,-.55,3.50,'lf_lin');F.l(r,2.1,3.2,'no_bul');F.l(r,-2.1,6.9,'no_bul')
    r='bliv';F.m(r,4.9,4.75,'rugbs');F.p(r,3,4.65,'ps_sof','#5f7f6a');F.m(r,5.0,4.65,'no_cof',90);F.top(len(F.L),'sc_apl') ;F.m(r,4.2,6.45,'tu_wng',140);F.p(r,2,3.72,'tu_clk');F.p(r,1,2.65,'upright' if 'upright' in SZ else 'sv_org');F.p(r,2,6.18,'ps_cag');F.p(r,1,6.55,'no_bks');F.p(r,0,6.25,'no_flo');F.l(r,4.9,4.6,'no_fan')
    r='bhrb';F.p(r,0,-5.75,'bk_ghb');F.p(r,0,-4.15,'th_shl');F.p(r,1,6.20,'plntb2');F.p(r,2,-4.70,'no_ktb');k=len(F.L);F.top(k,'kc_mor',-.35);F.top(k,'mherb',.2);F.hw(r,3,7.0-.05,1.70,'th_hrb');F.p(r,3,6.98,'og_sta');F.top(len(F.L),'plav');F.l(r,-4.9,6.1,'cg_jar');F.l(r,-6.0,7.0,'no_frn',None,0);F.m(r,-4.9,6.2,'ct_rug')
    r='btee';F.m(r,-5.48,4.02,'cg_bd2',90);F.p(r,0,-5.25,'cg_lok');F.p(r,3,3.45,'cg_dsk');F.top(len(F.L),'laptop' if 'laptop' in SZ else 'cg_tbx',0);F.m(r,-4.30,3.45,'cg_dst');F.p(r,1,2.02,'el_gtr');F.hw(r,2,-5.2,1.75,'cg_skw');F.hw(r,3,3.45,1.70,'cg_hub');F.hw(r,2,-3.85,1.65,'ps_pbk');F.l(r,-4.9,3.0,'cg_whl');F.m(r,-5.0,2.55,'rugdn1')
    r='bpan';F.p(r,0,2.36,'pshelf');F.p(r,3,.62,'gm_jars');F.l(r,2.3,.3,'no_bul')
    r='bvst';F.l(r,2.36,-1.62,'no_bul');F.hw(r,2,2.36,1.6,'a_pitcher')
    r='bmbd';F.p(r,1,-4.20,'tu_bed');F.p(r,0,4.10,'tu_nst');F.top(len(F.L),'tu_tbl');F.p(r,0,5.45,'tu_drs');F.hw(r,0,5.45,1.70,'tu_mir');F.p(r,2,4.70,'tu_che');F.hw(r,2,4.70,1.65,'a_vethe');F.p(r,2,6.05,'tu_wng');F.l(r,4.2,-3.8,'tu_lan');F.m(r,4.7,-3.8,'rugtu')
    r='bclo';F.p(r,0,3.95,'lf_shl');F.p(r,0,5.17,'lf_shl');F.hw(r,2,4.45,1.7,'sc_hok');F.l(r,4.7,-1.45,'tu_cei')
    r='bmbt';F.p(r,2,4.20,'ps_tub');F.p(r,1,-.52,'ps_toi');F.p(r,0,4.55,'ps_van');F.hw(r,0,4.55,1.72,'ps_mir');F.l(r,4.9,.2,'ps_cei');F.m(r,4.3,.35,'bmat');F.p(r,2,5.55,'ct_ladd')
    r='bpas';F.m(r,-3.725,-3.0,'ruglr5',90);F.m(r,-3.725,-.3,'ruglr5',90);F.l(r,-3.725,-3.4,'no_bul');F.l(r,-3.725,.4,'no_bul');[F.hw(r,w,u,1.6,i) for w,u,i in((3,-1.85,'a_cards2'),(1,-1.55,'a_basket'),(3,.72,'a_redbou'))]
    r='bcab';F.p(r,0,-5.98,'lh_sng');F.p(r,2,-5.72,'lh_dsk');F.m(r,-5.72,.55,'lh_cap',180);F.hw(r,0,-5.05,1.65,'lh_rng');F.hw(r,3,-1.30,1.60,'lh_map');F.hw(r,3,.98,1.75,'lh_bar');F.p(r,0,-5.05,'lh_sid');F.top(len(F.L),'lh_bot');F.l(r,-5.4,-.3,'lh_lan');F.hw(r,1,1.08,1.7,'lh_clk')
    r='bfb';F.bathA(r,'sl_tub','toilet','ct_basn','no_mir');F.l(r,-5.6,-3.4,'no_bul');F.p(r,2,-5.9,'hamper')
    r='bgpb';F.p(r,1,-7.05,'ps_irn');F.p(r,1,-5.42,'ps_irn');F.p(r,3,-5.62,'tu_drs');F.top(len(F.L),'no_tbl',.3);F.p(r,0,-4.12,'lh_rok');F.p(r,0,-3.60,'st_yrn');F.hw(r,3,-5.62,1.65,'a_bridge');F.l(r,-4.7,-6.3,'no_chd');F.m(r,-4.0,-5.9,'ct_rug',90)
    F.bathB('bgpt','ct_shwr','toilet','ct_basn','vn_mir');F.l('bgpt',-1.95,-6.95,'no_bul')
    F.paint('lh6','#ecd9a8');F.paint('bfoy',['wvine',None]);F.paint('bkit',['subway','#f5f1e4']);F.S['bkit.2']=['brick',None];F.S['bkit.0']=['paint','#d9b06a'];F.S['bkit.3']=['paint','#d9b06a'];F.paint('bliv','#a9533f');F.paint('bhrb','#dfe8d0');F.paint('btee','#5b6e8c');F.S['btee.2']=['chkwood',None];F.paint('bpan','#f0e6cc');F.paint('bvst bclo','#efe0c6');F.paint('bmbd','#6f7f63');F.paint('bmbt',['vitro','#e7dcc8']);F.paint('bpas','#efe0c6');F.paint('bcab',['beadb','#dfe7e8']);F.paint('bfb',['vitro','#f0c9a0']);F.paint('bgpb',['wblush',None]);F.paint('bgpt',['vitro','#d9e3ea'])
    F.floor(bkit='check',bfoy='encau',bliv='w_oak',bhrb='terra',btee='w_floor1',bpan='linol',bvst='w_oak',bmbd='w_walnut',bclo='w_walnut',bmbt='hexa',bpas='w_oak',bcab='widep',bfb='penny',bgpb='w_oak',bgpt='hexa')
# ------------------------------------------------------------------ level 7: a traveler; a painter
def f7(F):
    landing(F,7);F.p('lh7',2,-.75,'suitcase');F.p('lh7',2,.55,'st_cnv');F.hw('lh7',2,-1.9,1.6,'a_rialto');F.m('lh7',-2.62,-3.10,'dmat',90);F.m('lh7',.95,-3.12,'dmat',-90)
    r='we7';F.hw(r,1,-3.98,1.72,'lh_oar') if SZ['lh_oar'][0]<1.24 else F.hw(r,1,-3.98,1.72,'pr_hok');F.hw(r,3,-4.08,1.6,'a_stoke');F.l(r,-3.88,-3.4,'cg_cei')
    r='wt7';F.bathA(r,'cg_tub','toilet','psink','cg_mir');F.l(r,-5.4,-3.4,'cg_cei')
    r='wb7';F.p(r,2,-5.60,'cg_bed');F.p(r,0,-6.20,'cg_nst');F.top(len(F.L),'cg_tbx');F.p(r,3,-5.62,'cg_tch');F.p(r,0,-3.60,'suitcase');F.l(r,-4.7,-6.3,'cg_col');F.m(r,-5.0,-7.0,'rugsw1');F.hw(r,3,-5.62,1.65,'a_marco')
    r='wc7';F.p(r,2,-1.75,'closet');F.p(r,3,-7.10,'cg_sui');F.l(r,-2.0,-7.2,'cg_cei')
    r='wk7';F.run(r,0,-6.52,['cg_snk','cg_bas']);F.hw(r,0,-5.10,1.72,'cg_upr');F.run(r,3,-1.16,['cg_fri','cg_rng','cg_bs2']);F.hw(r,3,-1.16+.723+.38,2.12,'cg_hod');F.hw(r,3,.74,1.72,'kc_mag');F.m(r,-5.76,.05,'cg_twr');[F.m(r,-5.76,.05+b,'cg_dst',c) for b,c in((-.68,0),(.68,180))];F.top(len(F.L)-2,'cg_mug');F.l(r,-4.9,-.35,'cg_jar')
    r='wd7';F.p(r,0,-2.55,'no_trk');F.top(len(F.L),'suitcase');F.p(r,0,-1.45,'th_che');F.p(r,1,-.55,'cg_crs');F.p(r,3,-.95,'ps_trk');F.p(r,3,.55,'cg_dsk');k=len(F.L);F.top(k,'globew',-.5);F.top(k,'lh_log',.1);F.m(r,-1.15,.55,'cg_cha',90);F.hw(r,3,.55,1.65,'lh_map');F.hw(r,0,-1.6,1.75,'cg_drw');F.l(r,-1.6,-.4,'cg_btl');F.m(r,-1.8,.2,'rugsw2',90)
    r='wl7';F.p(r,1,4.65,'cg_sof');F.m(r,-4.62,4.65,'cg_cof',90);F.top(len(F.L),'th_cmp',.2) ;F.m(r,-4.6,4.65,'ruglc',90);F.hw(r,3,4.55,1.70,'sc_wmp');F.p(r,3,4.55,'pr_lbk');k=len(F.L);F.top(k,'lh_shi',-.3);F.top(k,'lh_gul',.45);F.p(r,3,6.55,'ck_glb');F.p(r,3,2.45,'th_shl');F.m(r,-5.65,6.85,'og_tel',-45);F.p(r,2,-3.35,'cg_arm');F.p(r,0,-3.60,'sc_map');F.hw(r,0,-3.60,1.70,'th_map');F.m(r,-6.05,2.15,'cg_tri',60);F.hw(r,0,-1.05,1.6,'a_wave');F.l(r,-4.6,4.6,'cg_whl');F.l(r,-1.7,4.6,'cg_col');F.l(r,-3.6,2.5,'cg_cei');F.p(r,2,-.46,'dplc')
    F.m('bw7',-2.25,8.35,'ct_camp',90)
    r='ee7';F.l(r,2.5,-3.0,'lf_cei');F.hw(r,0,2.05,1.65,'a_sunfl')
    r='et7';F.p(r,1,-4.72,'ct_shwr');F.p(r,0,2.98,'psink');F.hw(r,0,2.98,1.62,'lf_mir');F.p(r,1,-4.05,'toilet');F.l(r,2.5,-4.5,'lf_cei');F.m(r,2.75,-4.25,'bmat',90,'#d9a62e')
    r='eb7';F.p(r,0,5.65,'lf_bed');F.p(r,0,4.52,'lf_nig');F.top(len(F.L),'lf_tlp');F.p(r,1,-4.43,'lf_war');F.p(r,2,5.6,'lf_bnc');F.l(r,4.6,-3.4,'lf_cei');F.hw(r,2,5.0,1.65,'a_cypr');F.m(r,4.75,-3.0,'rugbf1')
    r='ek7';F.run(r,0,3.30,['fridge','lf_bas','krange','lf_snk']);F.hw(r,0,3.30+.90+.60+.006+.38,2.12,'khood');F.hw(r,0,4.505,1.80,'kup','#3a3d42');F.hw(r,0,6.05,1.80,'kup2','#3a3d42');F.m(r,5.78,.40,'ps_cft') ;F.m(r,5.78,-.24,'lf_din',0);F.top(len(F.L)-1,'cg_pou') ;F.l(r,4.7,-.4,'lf_cei')
    r='ed7';F.p(r,1,-1.10,'st_flt');F.top(len(F.L),'st_pnc',.2);F.top(len(F.L)-1,'st_brs',-.25);F.p(r,1,.02,'lf_shl') ;F.p(r,1,1.07,'st_dry');F.p(r,0,1.16,'st_drf');F.p(r,3,.75,'lf_prt');F.top(len(F.L),'cg_can');F.p(r,3,-1.60,'st_cnv');F.hw(r,1,-1.10,1.65,'a_jatte');F.l(r,1.6,-.4,'ws_lgt');F.hw(r,2,.62,1.5,'st_apr')
    r='el7';F.m(r,4.35,5.35,'st_ozl',-150);F.m(r,2.75,5.75,'st_ozb',165);F.m(r,3.55,4.55,'st_stl');F.m(r,3.6,5.2,'cg_can');F.p(r,3,4.65,'lf_con');k=len(F.L);F.top(k,'st_oil',-.35);F.top(k,'st_pal',.05);F.top(k,'st_brs',.42);F.p(r,1,2.75,'st_prs');F.p(r,1,5.05,'lf_sof','#8a4f2f');F.m(r,1.95,5.05,'lf_cof',90);F.top(len(F.L),'st_man');F.p(r,1,6.85,'pfiddle');F.p(r,0,3.35,'st_cnv');F.p(r,0,6.10,'ps_bk1');F.p(r,2,3.25,'lf_trk')
    F.hw(r,1,5.05,1.72,'a_adress');F.hw(r,3,4.65,1.75,'a_graywe');F.hw(r,0,3.35,1.85,'a_vetern');F.l(r,3.4,5.0,'lf_lin');F.l(r,1.5,3.2,'lf_pul');F.l(r,5.3,3.2,'lf_pul')
    F.m('be7',2.25,8.35,'ct_camp',-90)
    F.paint('lh7','#a9bfcc');F.paint('we7','#e2cfa6');F.paint('wt7',['zellige','#7fb0b8']);F.paint('wb7','#c98f5a');F.paint('wc7','#5f8f94');F.paint('wk7',['zellige','#e9dcc0']);F.S['wk7.2']=['paint','#c9683f'];F.S['wk7.1']=['paint','#c9683f'];F.paint('wd7','#6f5a48');F.paint('wl7','#e5d2a8');F.S['wl7.3']=['paint','#3f6f7a'];F.floor(we7='terra',wt7='pebble',wb7='w_oak',wc7='w_oak',wk7='encau',wd7='w_floor3',wl7='w_floor2')
    F.paint('ee7','#f2f0ea');F.paint('et7',['subway','#f2c14e']);F.paint('eb7','#6f8fa3');F.paint('ek7',['subway','#f3f3ef']);F.S['ek7.2']=['paint','#e6a03c'];F.S['ek7.1']=['paint','#e6a03c'];F.S['ek7.3']=['paint','#e6a03c'];F.paint('ed7','#e9e6dc');F.paint('el7','#f4f2ec');F.S['el7.0']=['brick',None];F.floor(ee7='w_floor2',et7='hexa',eb7='w_floor2',ek7='concr',ed7='concr',el7='w_floor2')
# ------------------------------------------------------------------ level 8: a home that is mostly a library
def f8(F):
    landing(F,8);F.m('lh8',-1.10,-2.62,'dmat',180);F.p('lh8',2,.55,'sc_sid');F.top(len(F.L),'tu_bok');F.p('lh8',2,-2.2,'sc_bnc');F.hw('lh8',2,-2.2,1.65,'a_remb')
    r='kfoy';F.p(r,1,-1.45,'sc_crd');F.p(r,1,-.35,'sc_crd');F.p(r,1,.75,'sc_crd');F.top(len(F.L)-1,'sc_hbl');F.m(r,-.75,-.30,'sc_tb2');k=len(F.L);F.top(k,'tu_bok',.25);F.top(k,'sc_tlp',-.35);F.p(r,3,.78,'sc_sid');F.top(len(F.L),'pfern');F.p(r,3,-1.62,'tu_umb');F.hw(r,3,-1.62,1.65,'sc_clk');F.hw(r,0,.72,1.6,'a_mada');F.hw(r,0,-2.42,1.6,'a_winter');F.l(r,-.8,-.35,'sc_pen');F.hw(r,3,.78,1.7,'a_peony')
    r='klib';F.p(r,0,-6.09,'lh_bks');F.p(r,0,-3.15,'og_lad');F.run(r,0,.40,['lb_str','lb_st2','lb_st2']);[F.p(r,w,4.65,'lb_str') for w in(1,3)];[F.p(r,2,x,'lb_str') for x in(-3.27,0,3.27)]
    F.m(r,0,4.75,'rugdg4');F.m(r,-1.75,4.75,'sc_sf2',90);F.m(r,1.75,4.75,'sc_sf2',-90);F.m(r,0,4.75,'og_tab');k=len(F.L);F.top(k,'tu_chs',.0,.0);F.m(r,0,3.55,'tu_wng',0);F.m(r,0,5.95,'tu_wng',180)
    for x in(-4.93,-3.95):[F.m(r,x+e*0,4.45+e*.152,('ar_bks','ar_bk2')[(e>0)^(x<-4.5)],0 if e>0 else 180) for e in(-1,1)]
    F.m(r,-4.45,6.30,'sv_bag',170,'#7a5a3a');t=F.m(r,4.45,4.70,'sc_tab',90);F.top(t,'sc_tlp',-.6);F.top(t,'sc_tlp',.6,0,180);F.top(t,'lh_log',.1,.1);[F.m(r,4.45+e*.70,4.70+a,'sc_din',-90 if e>0 else 90) for e in(-1,1) for a in(-.5,.5)]
    F.m(r,-5.95,7.05,'ck_glb');F.m(r,5.85,7.0,'ferns') ;F.p(r,3,3.55,'tu_grm');F.l(r,-4.45,3.3,'sc_pen');F.l(r,-4.45,6.0,'sc_pen');F.l(r,0,4.75,'ph_cha');F.l(r,4.45,3.4,'sc_pen');F.l(r,4.45,6.0,'sc_pen');F.l(r,-1.7,2.6,'sc_flu');F.l(r,1.7,2.6,'sc_flu')
    r='kmap';F.p(r,1,-1.35,'sc_map');F.p(r,1,.30,'lh_cht');k=len(F.L);F.top(k,'lh_sex',-.35);F.top(k,'lh_spy',.2);F.hw(r,1,-.35,1.75,'sc_wmp');F.m(r,4.95,-.35,'ck_sky');F.hw(r,0,5.85,1.6,'lh_map');F.p(r,0,5.95,'tu_trk');F.p(r,3,1.08,'og_sta');F.top(len(F.L),'marmi');F.m(r,4.95,-.3,'ruglc');F.l(r,4.9,.55,'sc_flu')
    r='knok';F.p(r,3,.70,'lb_st2');F.p(r,3,-.35,'ar_bk2');F.m(r,2.30,-1.55,'tu_wng',0,'#2f5d56');F.m(r,2.00,.98,'ri_puf',0,'#b0653a');F.m(r,2.15,-.35,'rugsun1');F.l(r,2.1,-.4,'th_jrs');F.hw(r,0,2.36,1.75,'th_bir');F.hw(r,1,.72,1.7,'th_lvs')
    r='kwri';F.p(r,0,3.10,'pr_dsk');k=len(F.L);F.top(k,'de_typ',0,.10,0,None,.74);F.m(r,3.10,-4.05,'pr_dch',180);F.p(r,0,4.70,'tu_bks');F.p(r,0,5.90,'tu_bks');F.p(r,2,5.88,'ps_lov','#3b4a3a');F.p(r,2,3.25,'pr_lbk');F.hw(r,2,3.25,1.70,'a_thundr');F.top(len(F.L)-1,'tu_dog',-.4);F.l(r,3.9,-3.8,'tu_lan');F.m(r,4.1,-3.7,'rugtg')
    r='kkit';F.run(r,3,-2.13,['tu_frg','sc_drw','krange','sc_bas','sc_snk']);F.hw(r,3,-2.13+.743+.503+.38,2.12,'khood');F.hw(r,3,-2.13+.743+.503+.763+.30,1.80,'kup','#c9b48a');F.hw(r,3,1.0-.08,1.80,'kup2','#c9b48a');F.m(r,-6.02,.0,'sc_tb2',90);F.m(r,-6.02,-.92,'sc_din',0) ;F.m(r,-6.02,.92,'sc_din',180);F.top(len(F.L)-2,'sc_apl');F.l(r,-5.0,-.35,'sc_flu');F.hw(r,0,-5.75,1.7,'sc_lev')
    r='kdrs';F.p(r,0,-3.88,'sc_war');F.p(r,0,-6.02,'chest6');F.p(r,2,-5.88,'rail');F.m(r,-5.72,-3.52,'dr_ott');F.l(r,-4.9,-3.4,'sc_flu')
    r='kbed';F.p(r,1,-6.76,'sc_bed');F.p(r,1,-5.62,'sc_nig');F.top(len(F.L),'sc_tlp');F.p(r,3,-5.70,'sc_drs');F.hw(r,2,-3.60,1.65,'a_woodrd');F.m(r,-3.75,-6.25,'rugtp1',90);F.l(r,-4.9,-6.2,'sc_flu')
    F.bathB('kbat','ct_shwr','toilet','ct_basn','vn_mir');F.l('kbat',-1.95,-6.95,'sc_flu')
    F.m('bk8',0,8.80,'pr_gbn',180);F.m('bk8',-2.40,8.80,'plav');F.m('bk8',2.40,8.80,'plav')
    F.paint('lh8','#c9b08f');F.paint('kfoy','#7a3f35');F.paint('klib','#2f4a3f');F.paint('kmap','#2f5566');F.paint('knok','#a8553a');F.paint('kwri','#5f6b4a');F.paint('kkit',['subway','#f0ead8']);F.S['kkit.1']=['paint','#8fa07a'];F.S['kkit.2']=['paint','#8fa07a'];F.S['kkit.0']=['paint','#8fa07a'];F.paint('kdrs','#d9c9a8');F.paint('kbed','#9fb0a8');F.paint('kbat',['subway','#dfe7e2'])
    F.floor(kfoy='check',klib='basketw',kmap='w_walnut',knok='w_walnut',kwri='w_walnut',kkit='check',kdrs='w_oak',kbed='w_oak',kbat='penny')
FF={2:f2,3:f3,4:f4,5:f5,6:f6,7:f7,8:f8}
DR={('lh2','gal'):None,('lh2','gsl'):('drwtwo','=#7f9f8f'),('lh2','fix'):('drwbrx','=#c8963a'),
 ('lh3','we3'):('drwsun','=#c8803a'),('lh3','ee3'):('drwarc','=#b8485a'),('lh4','tfoy'):('drwdia','=#3f8f94'),('lh4','twrk'):('drwsta','=#d9a62e'),
 ('lh5','we5'):('drwlit','=#4f7f4a'),('lh5','ee5'):('drwsqr','=#2f3a70'),('lh6','bfoy'):('drwfou','=#a8453a'),('lh6','bpas'):('drwfou','=#a8453a'),
 ('lh7','we7'):('drwbrd','=#2f7f8f'),('lh7','ee7'):('drwfiv','=#e0a52e'),('lh8','kfoy'):('drweig','=#5a2430'),('lh8','kdrs'):('drwtwo','=#5a2430'),('lh8','kwri'):('drwtwo','=#5a2430'),('kfoy','knok'):('drbok',None)}
IN={2:'drwfou',3:'drwtwo',4:'drwtri',5:'drwone',6:'drwbrd',7:'drwone',8:'drweig'}
AIR=dict(wb3=(0,-4.90),eb3=(3,-3.10),tmb=(0,-4.90),eb5=(3,-3.10),bmbd=(3,-3.10),wb7=(0,-4.90),kbed=(0,-4.90))   # window units, put in long after the tower was built: the front in the room, the back out over the sill
def air(F):
    for r,(w,u) in AIR.items():
        if r in F.I:x0,x1,z0,z1,b,_=F.rm(r);F.m(r,*((u,z0-.14,'winac',0) if w==0 else (x1+.14,u,'winac',-90)),y=.755)
def run(p):
    F=Fit(p);M=F.M;M_L=TW.PARTS[p]
    for n in M_L:FF[n](F)
    air(F)
    st=[q[0] for q in F.R if q[0][:2]=='sw' or q[0]=='sst']
    for r in st:
        x0,x1,z0,z1,b,_=F.rm(r);F.l(r,5.45 if r!='sst' else 1.45,-6.0 if r!='sst' else -7.07,'lf_cei')
        if r!='sst':F.l(r,.05,-6.6,'lf_cei')
    for n in M_L:   # something to look at on every landing of the service stair
        r=f'sw{n}';i={2:('cg_bik','#5d8aa8'),3:('or_std',None),4:('cg_skb',None),5:('pfiddle',None),6:('ps_wat',None),7:('suitcase','#8a5a3a'),8:('sc_bnc',None)}[n];F.hw(r,2,4.95,1.62,*i) if C[i[0]]['k']=='w' else F.p(r,2,4.95,*i)
    I=F.I;out={(I[a],I[b]):v for (a,b),v in DR.items() if v and a in I and b in I};lift=[(I[f'lh{n}'],I[f'lc{n}']) for n in M_L]
    for a,b,*_ in M.PLAN['doors']:
        i,j=F.R[a][0],F.R[b][0]
        if i[:2]=='tr' or j[:2]=='tr':out[(a,b)]=('drfir','#7f8a86' if i[:2]=='tr' else '#b9b2a4')
        elif (a,b) not in out:
            n=round((F.R[a][8]-TW.F1)/TW.FH)+2;out[(a,b)]=(IN[max(2,min(8,n))],None) if a<M.EXT and b<M.EXT else ('drgla','=#e8e2d2')
    F.doors(('drgla','=#e8e2d2'),('drgla','=#e8e2d2'),('drwtwo',None),skip=lift,extra=out)
    if p=='d':None
    F.paint(' '.join(q for q in st),'#dcd8cc');F.paint(' '.join(f'tr{n}' for n in M_L),'#d5dccf');F.paint(' '.join(f'lc{n}' for n in M_L),'#8a6a42');F.floor(**{q:'concr' for q in st},**{f'tr{n}':'linol' for n in M_L},**{f'lc{n}':'nero' for n in M_L},**{f'lh{n}':'diamt' for n in M_L});F.floor(**{q[0]:'slate' for q in F.R[M.EXT:]})
    F.ceil(' '.join(q[0] for q in F.R[:M.EXT]),['paint','#f6f0e2'])
    if getattr(F,'dark',None):F.ceil(' '.join(q for q in F.dark.split() if q in I),['paint','#232c52'])
    F.S.update({'ext.0':['brick','#d9b98c'],'ext.1':['limest','#e3dac6'],'ext.2':['concr','#8d8c87'],'ext.3':['granite','#8f8a84'],'ext.4':['paint','#e2d8c2']});F.save()
