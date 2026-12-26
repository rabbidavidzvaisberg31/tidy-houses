"""Furnishes the 1895 New Orleans shotgun house -> site/start_shot.json (things then settle onto whatever is under them)"""
import json,math,shot
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90
C0=shot.H1
TQ='#5f9a98';CR='#f2efe6';RU='#c9713f';OC='#e0b04a';WI='#8a3b3a';GR='#3f5a4a';PK='#e6a9a4';BL='#5a7fa8';WD='#c98f60';BR='#8a5a3c'
# front parlor: the fire, the settee and the band by the window
m=a('no_fir',.65,2.52,t=CR);on(m,-.42,1.18,0,'no_tru');on(m,.40,1.18,0,'no_mag');a('no_mir',.65,2.2,1.30,wl=0);a('no_sco',-.35,2.2,1.65,wl=0);a('no_sco',1.65,2.2,1.65,wl=0);a('coals',1.62,2.62)
a('rugmg2',.95,4.25,yaw=W);a('no_set',2.22,4.20,yaw=E,t='#8a3b3a');a('no_cof',1.10,4.20,yaw=W,t=TQ);on(len(L),.28,.44,0,'no_beg');on(len(L)-1,-.30,.44,0,'books2');a('no_arm',-.62,3.45,yaw=62,t='#3f6a62');a('no_pat',-.70,4.75);on(len(L),0,.72,0,'no_tbl',0,CR)
a('no_bas',2.15,5.92,yaw=-150);a('no_gui',1.40,6.02,yaw=170);a('no_sax',.62,5.95,yaw=190);a('no_mus',.95,5.35,yaw=N);a('no_ban',-.20,6.02,yaw=165);a('no_flo',2.28,2.72);a('no_chd',.75,4.30,C0);a('a_moon',-2.6,3.05,1.50,W,wl=1);a('no_fid',-2.6,5.45,1.35,W,wl=1);a('no_msk',2.6,3.18,1.75,E,wl=3);a('no_bds',2.6,5.25,1.55,E,wl=3);a('dmat',-1.80,5.95)
# bedroom
b=a('no_bed',1.42,.34,yaw=E,t=CR);a('no_nst',2.35,1.74,yaw=E,t=WD);on(len(L),0,.70,0,'no_tbl',0,PK);a('no_drs',-2.33,-.98,yaw=W,t=WD);on(len(L),-.25,.82,.10,'perfum');on(len(L)-1,.30,.82,.10,'jewel');m=a('no_fir',.40,1.76,yaw=D,t='#5f7f7c');on(m,.35,1.18,0,'candle');on(m,-.35,1.18,0,'candle');on(m,0,1.18,0,'no_clk') if 0 else a('a_harvest',.40,2.08,1.40,D,wl=2)
a('no_trk',-.13,.34,yaw=E,t=GR);on(len(L),0,.57,0,'no_acc',0,WI);a('no_fan',.35,.30,C0);a('rugrr5',-1.80,.25,yaw=W);a('no_cla',-.92,-1.36);a('a_merien',-2.6,1.54,1.50,W,wl=1);a('no_sco',2.6,-1.15,1.65,E,wl=3)
# back hall
c=a('no_con',-2.42,-2.30,yaw=W);on(c,-.25,.84,0,'no_tbl',0,TQ);on(c,.25,.84,.04,'hatbx');a('no_hok',-1.12,-2.10,1.60,E,t=BR,wl=3);a('no_clk',-2.6,-3.85,1.70,W,wl=1);a('no_bul',-1.86,-2.95,C0);a('no_bds',-1.12,-3.65,1.55,E,wl=3);a('broom',-1.20,-3.98,yaw=E)
# bathroom
a('no_cft',.44,-3.02,yaw=D,t=TQ);a('gw_wc',-.52,-3.84);a('tp',-.10,-4.04);a('gw_bas',-.52,-1.99,yaw=D);a('no_mir',-.52,-1.72,1.15,D,wl=2);a('no_sco',.10,-1.72,1.75,D,wl=2);a('towbar',.9,-3.95 if 0 else -1.98,1.25,E,wl=3) if 0 else a('towbar',-.55,-4.2,1.45,wl=0);a('bmat',-.38,-2.95,yaw=W);a('no_bul',-.05,-2.95,C0);a('hitlt',-.02,-4.03) if 0 else None
# closet
a('rackd',1.80,-2.36);a('hatbx',1.35,-2.36,1.62);a('hatbx',2.25,-2.36,1.62);a('no_bul',1.81,-2.15,C0)
# mechanical room: furnace, water heater, washer, electric panel
a('furn',1.51,-3.15,yaw=D);a('wheat2',2.31,-3.04,yaw=D);a('washer',2.27,-3.85,yaw=E);on(len(L),0,.85,0,'deterg');a('epanl',1.02,-3.80,1.05,W,wl=1);a('no_bul',1.81,-3.5,C0)
# kitchen
a('no_sin',2.30,-6.30,yaw=E,t='#c99a45');a('no_bs1',2.29,-5.28,yaw=E,t=TQ);on(len(L),0,.88,0,'cutlc');a('no_bs2',2.29,-7.31,yaw=E,t=TQ);on(len(L),0,.88,0,'toast');a('no_upr',2.6,-5.28,1.50,E,t=TQ,wl=3);a('no_upr',2.6,-7.45,1.50,E,t=TQ,wl=3)
r=a('crang',-.72,-4.65,yaw=D);on(r,-.22,.92,0,'no_gum',0,WI);a('no_pie',.42,-4.54,yaw=D,t=WD);a('fridge',-.72,-7.60);a('no_ibx',.13,-7.70,t=WD);on(len(L),0,1.22,0,'pfern')
t=a('no_ktb',.0,-6.08,yaw=W,t=WI);on(t,-.30,.76,0,'no_crw');on(t,.36,.76,0,'no_kng');[a('no_ice',x,z,yaw=y) for x,y in((-.62,W),(.62,E)) for z in(-6.40,-5.76)];a('no_fan',.0,-6.10,C0);a('no_shl',-2.6,-5.15,1.45,W,t=CR,wl=1);on(len(L),0,.12,.10,'mug') if 0 else None;a('no_wsh',-2.6,-7.45,1.20,W,wl=1);a('rugrr5',-1.80,-6.1,yaw=W);a('dmat',-1.80,-7.72)
# front porch
a('no_rok',.02,7.20,t=TQ);a('no_rok',2.02,7.20,t=TQ);a('no_caf',1.02,7.10);on(len(L),0,.74,0,'no_mag');a('no_gaw',-2.56,6.54,1.72,wl=0);a('no_gas',-1.85,7.55,3.30);a('no_frn',-.18,8.08,3.30);a('no_frn',1.65,8.08,3.30);a('dmat',-1.80,6.98)
# back porch
a('no_caf',1.05,-9.15);on(len(L),0,.74,0,'no_beg');a('no_ice',.40,-9.10,yaw=W);a('no_ice',1.72,-9.10,yaw=E);a('no_tub',2.20,-8.50,yaw=200) if 0 else a('ferns',2.06,-9.45);a('no_gaw',-1.02,-8.14,1.75,D,wl=2);a('dmat',-1.80,-8.55)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(living='hpine',bed='hpine',hall='hpine',bath='bwpenny',closet='hpine',mech='concr',kitchen='hpine').items():S[r+'.5']=[f,None]
for r in('living','bed','kitchen'):S[r+'.4']=['tinp','#f4f1e8']
S['porch.5']=['paint','#6f7f86'];S['stoop.5']=['paint','#6f7f86']
P('living','#efe0b8');S['living.0']=['wmagn',None];P('bed','#a9c6c0');S['bed.3']=['wmagn',None] if 0 else ['paint','#8db3ac'];P('hall','#d98f78');P('bath',['beadb','#cfe0dc']);P('closet','#f4f1e8');P('mech','#e4e2dc');P('kitchen',['beadb','#e8d6a8'])
S['ext.0']=['clap','#e8b95a'];S['ext.1']=['paint','#2f6f73'];S['ext.2']=['tinrf','#b9c1c4'];S['ext.3']=['brick',None];S['ext.4']=['fscale','#c9604a']
[r.append(1) for r in L if r[1]=='no_bul']   # lit where no daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_shot.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py shot (run after this script)
