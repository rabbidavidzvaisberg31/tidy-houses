"""Furnishes the 1937 house -> site/start_deco.json (things then settle onto whatever is under them)"""
import json,math,deco
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
TL='#2f6f6b';CO='#c9694f';NV='#26344a';CR='#d9d2c1';JD='#8fae9b';WI='#7d2f3a';GO='#d9a94f';MP='#e8c9a0';DK='#7a5440';EC='#efe9da';U=deco.U;C0=deco.HA;C1=U+deco.HC;PC=.105
def shelf(h,rows):   # the tall middle of the skyline bookcase
    for y,l in zip((.125,.490,.855,1.22),rows):
        for i,o in enumerate(l):
            if o:on(h,(-.16,.12)[i],y,.0,o)
def bed(x,z,y,yaw,t,nt):
    r=math.radians(yaw);a('de_bed',x+1.08*math.sin(r),z+1.08*math.cos(r),y,yaw,t)
    for s in(-1,1):n=a('de_nig',x+s*1.20*math.cos(r)+.22*math.sin(r),z-s*1.20*math.sin(r)+.22*math.cos(r),y,yaw,nt);on(n,0,.58,-.03,'de_tlp')
# hall
a('rugar5',-.1,2.9,yaw=W);c=a('de_con',-1.55,.75,yaw=W);on(c,-.22,.83,0,'de_pho');on(c,.18,.83,0,'de_vas',0,CO);a('de_mir',-1.75,.75,1.72,W,wl=1);a('de_chd',0,3.75,C0-PC);a('de_pen',-.5,-4.2,C0);a('de_scn',-1.75,-2.6,1.75,W,wl=1);a('de_hok',-1.75,5.05,1.72,W,wl=1);a('dmat',0,5.35);a('de_urn',-1.38,-5.35);a('exting',1.45,-5.45,yaw=E);a('de_scn',1.75,5.15,1.75,E,wl=3)
# living room
a('rugar',5.0,2.7);a('de_sof',5.0,4.95,yaw=D,t=TL);c=a('de_cof',5.0,3.35);on(c,.12,.42,.05,'booken',15);on(c,-.18,.42,-.05,'de_va2',20,CR);a('de_arm',3.35,2.55,yaw=65,t=CO);a('de_arm',6.65,2.55,yaw=-65,t=CO);n=a('de_sid',6.55,4.95);on(n,0,.57,0,'de_tlp');a('de_flo',3.35,4.95);a('de_chd',5.27,2.38,C0-PC)
g=a('de_gra',5.0,-.78);a('grandp',7.55,.45,yaw=-150);a('de_pou',6.75,1.05,t=NV);s=a('de_shl',2.75,-.82);shelf(s,(('books','books2'),('de_vas','books'),('books2','booken'),('de_gaz',None)));a('de_urn',8.25,5.25);a('de_nes',2.15,1.35,yaw=W);a('de_rad',2.15,1.35,.53,W,'#5a3a28')
# radio lounge and bar
b=a('de_bar',8.42,-3.4,yaw=E);on(b,-.12,.61,-.02,'de_shk');on(b,.24,.61,-.02,'de_sip');[a('de_stl',7.45,-3.4+q,t='#c23a30') for q in(-.75,.75)];a('rugdr',4.9,-3.35)

a('de_cha',3.0,-2.35,yaw=125,t='#2b2d31');a('de_cha',3.0,-4.35,yaw=55,t='#2b2d31');n=a('de_sid',2.55,-3.35);on(n,0,.57,0,'de_tlp')
s=a('de_shl',8.42,-5.05,yaw=E);shelf(s,(('recds','books2'),('books','de_vas'),('booken','books2'),('de_va2',None)));a('de_flu',5.27,-3.44,C0-PC);a('de_scn',1.87,-4.95,1.75,W,wl=1);a('de_flo',2.25,-1.5);a('de_urn',2.35,-5.3)
# dining room
t=a('de_tab',-5.3,3.45);[a('de_din',-5.3+x,3.45+s*.74,yaw=D if s>0 else N,t=JD) for s in(-1,1) for x in(-.55,.55)];a('de_din',-6.75,3.45,yaw=W,t=JD);a('de_din',-3.85,3.45,yaw=E,t=JD);on(t,0,.76,0,'de_va2',0,CO);on(t,-.55,.76,.0,'candle');on(t,.55,.76,.0,'candle')
b=a('de_buf',-6.0,1.56);on(b,-.60,.89,0,'de_vas',0,TL);on(b,.60,.89,0,'de_tlp');on(b,0,.91,0,'de_clk');a('de_sun',-6.0,1.3,1.85,N,wl=0);a('rugar',-5.3,3.45);a('de_chd',-5.27,3.53,C0-PC);a('de_urn',-8.25,5.3);a('de_flo',-2.3,5.3)
# kitchen: cupboards along the back wall, the range on the left, a dinette under the window
ZB=-2.10;a('de_fri',-8.24,-1.98,yaw=N,t=EC);a('de_bas',-7.47,ZB,t=JD);a('de_snk',-6.61,ZB,t=JD);a('de_drw',-5.87,ZB,t=JD);a('de_ran',-3.35,-2.08,t=EC);a('de_bas',-2.42,ZB,t=JD);a('de_wal',-7.47,-2.4,1.82,N,JD,wl=0);a('de_wal',-2.52,-2.4,1.82,N,JD,wl=0);a('de_wck',-3.35,-2.4,1.95,N,CO,wl=0)
a('kettle',-3.70,-2.18,.92);a('toast',-7.55,ZB,.91);a('soapd',-6.25,-2.22,.92);a('jarp',-2.45,ZB,.91)
t=a('de_tb',-7.0,.10,yaw=N,t=CO);[a('de_tc',-7.0+x,.10+s*.62,yaw=D if s>0 else N,t='#c23a30') for x,s in((-.28,1),(.28,1),(-.28,-1),(.28,-1))];on(t,0,.76,0,'mlemb');a('de_pen',-7.0,.10,C0-.01);a('de_pen',-3.6,-.6,C0-.01)
a('trashp',-8.35,.95,t=None)
# furnace room, laundry, powder room
a('boilr',-7.9,-5.35);a('wheat1',-7.15,-5.35);a('wsoft',-8.35,-3.5,yaw=W);a('epanl',-8.66,-4.3,1.5,W,wl=1);a('usink',-6.15,-5.44);a('smokd',-7.2,-4.0,C0);a('broom',-8.45,-2.85);a('de_flu',-7.0,-3.3,C0)
a('washer',-5.20,-5.42);a('dryer',-4.52,-5.42);a('deterg',-5.2,-5.5,.86);a('lbask',-4.52,-5.42,.86);a('hamper',-3.80,-5.35);a('de_flu',-4.55,-3.9,C0);a('dryrk',-3.78,-3.7,yaw=E)
a('de_ped',-3.10,-4.0,yaw=W,t='#8fae9b');a('de_med',-3.38,-4.0,1.62,W,wl=1);a('toilet',-2.55,-5.32);a('tp',-1.95,-5.2);a('towbar',-3.38,-3.05,1.25,W,wl=1);a('bmat',-2.65,-4.0,yaw=W);a('de_flu',-2.6,-4.1,C0)
# landing
a('de_cha',-1.05,4.95,U,150,t='#2f6f6b');n=a('de_sid',.0,5.25,U);on(n,0,.57,0,'booken');a('prubber',1.35,5.3,U);a('rugdr1',-.1,3.4,U);a('de_pen',0,3.4,C1);a('de_pen',-.4,-4.3,C1);a('de_mir',-1.75,-4.9,U+1.65,W,wl=1);a('de_con',-1.55,-4.9,U,W);a('de_gaz',-1.55,-4.9,U+.83,W);a('de_scn',-1.75,1.6,U+1.75,W,wl=1)
# main bedroom
bed(-5.27,1.20,U,N,CO,None);a('rugar2',-5.27,4.0,U);a('de_chd',-5.27,3.48,C1-PC);a('de_div',-7.35,5.05,U,D,t=TL);v=a('de_ves',-2.12,4.75,U,E);a('de_pou',-3.0,4.75,U,t=CR);on(v,.45,.63,0,'perfum');on(v,-.45,.63,0,'jewel');d=a('de_tal',-8.38,1.75,U,W);on(d,0,1.22,-.1,'de_clk');a('de_flo',-8.3,5.3,U)
# dressing room
a('de_war',-3.15,-1.40,U,N);a('de_pou',-3.1,-.15,U,t=JD);a('de_hok',-1.87,.55,U+1.7,E,wl=3);a('de_flu',-3.1,-.3,C1)
# main bathroom
a('de_bth',-7.70,-1.29,U,t=EC);p=a('de_ped',-6.15,-1.45,U,t='#8fae9b');a('de_med',-6.15,-1.7,U+1.62,N,wl=0);a('de_ped',-5.35,-1.45,U,t='#8fae9b');a('de_med',-5.35,-1.7,U+1.62,N,wl=0);a('toilet',-8.22,.62,U,W);a('tp',-8.4,.10,U);a('towbar',-6.6,1.08,U+1.25,D,wl=2);a('bmat',-7.6,-.55,U);a('de_flu',-6.6,-.2,C1);a('de_pou',-5.05,.78,U,t=CO);a('hamper',-7.3,.80,U)
# second bedroom, its bath and closet
bed(-8.66,-3.7,U,W,NV,MP);a('de_drs',-6.2,-2.10,U,D,t=MP);on(len(L),.35,.86,0,'de_va2',0,GO);on(len(L)-1,-.35,.86,0,'de_bke');d=a('de_dsk',-5.15,-5.35,U,N,t=MP);on(d,-.05,.76,.02,'de_typ',0,JD);on(d,.52,.76,-.1,'de_fan',0,TL);a('de_tc',-5.2,-4.72,U,D,t='#c23a30');a('rugdr',-6.2,-3.75,U);a('de_flu',-6.4,-3.8,C1)
a('shower',-2.38,-5.24,U,N);a('de_ped',-3.80,-5.2,U,W,t='#d9a9a0');a('de_med',-4.08,-5.2,U+1.62,W,wl=1);a('toilet',-2.28,-3.85,U,E);a('tp',-2.05,-4.25,U);a('bmat',-3.05,-4.9,U);a('de_flu',-2.95,-4.4,C1);a('towbar',-3.0,-3.4,U+1.25,D,wl=2)
a('de_hok',-3.15,-1.82,U+1.7,D,wl=2);a('de_flu',-3.0,-2.55,C1);a('de_war',-3.1,-2.99,U,N)
# sun deck, terrace
[a('de_dck',x,-3.6,U,N,t=t_) for x,t_ in((4.4,CO),(6.2,TL))];a('de_dtb',5.3,-3.9,U,t=EC);a('de_dck',6.7,3.5,U,-150,t=CO);a('de_dck',4.7,3.9,U,160,t=TL);a('de_dtb',5.65,3.4,U,t=JD);a('de_urn',2.55,5.0,U);a('de_urn',8.0,-5.0,U);a('de_urn',2.55,1.6,U);a('de_shk',5.3,-3.9,U+.53)
t=a('de_tb',5.95,-7.55,yaw=W,t=JD);[a('de_tc',5.95+s*.62,-7.55,yaw=E if s>0 else W,t='#8fae9b') for s in(-1,1)];a('de_urn',6.55,-6.55);a('de_urn',2.35,-6.55)
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(hall='terbr',living='basketw',lounge='w_floor2',dining='basketw',kitchen='linol',mech='concr',laundry='linol',powder='check',landing='w_floor2',main='w_floor2',dress='w_floor2',mbath='check',two='w_floor2',bath2='penny',closet2='w_floor2',deck='terbr',terrace='terbr',porch='terbr').items():S[r+'.5']=[f,None]
P('hall','#e9dfc9');P('living','#e6dcc4');P('lounge','#c9b48e');S['lounge.3']=['burl',None];S['lounge.0']=['burl',None];P('dining','#dfe3d2');S['dining.0']=['wfans',None];P('kitchen',['vitro','#f0ebdd']);S['kitchen.2']=['paint','#cfdccb'];S['kitchen.1']=['paint','#cfdccb'];S['kitchen.3']=['paint','#cfdccb'];P('mech','#d9d6cc');P('laundry','#e2e6dc');P('powder',['vitro','#a9cbb4']);P('landing','#e9dfc9');P('main','#e8cfc0');S['main.0']=['wjazz',None];P('dress','#e8cfc0');P('mbath',['vitro','#a9cbb4']);P('two','#c8d6d8');P('bath2',['vitro','#d7a79c']);P('closet2','#e9e2d2')
S['ext.0']=['smooth','#f4f1e8'];S['ext.1']=['smooth','#cfe0d6'];S['ext.2']=['concr','#b9b6ae'];S['ext.3']=['smooth','#e9dcc8'];S['ext.4']=['paint','#3f8f86']
DK={(-7.0,-3.3),(-4.55,-3.9),(-3.1,-.3),(-3.0,-2.55),(-2.6,-4.1),(-2.95,-4.4)}
[r.append(1) for r in L if r[1]=='de_flu' and (r[3][0],r[3][2]) in DK]   # lit where little daylight comes
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_deco.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
# doors: python3 doorset.py deco (run after this script)
