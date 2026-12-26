"""Furnishes the Barcelona apartment house: three homes, a workshop, a roof to walk on -> site/start_barca.json (things then settle onto whatever is under them)"""
import json,math,barca
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
GN='#5f7a6c';RD='#8a3f3a';OC='#c39a4a';BL='#2f4a5c';CR='#d9cdb6';PL='#7a5a78';TC='#b9694f';WM='#d9b48a';DK='#8a5f45';U,V,RY=barca.U,barca.V,barca.RY;C0=barca.HA;C1=U+barca.HA;C2=V+barca.HC;PC=.06
def shelf(h,rows):
    for y,l in zip((.145,.535,.925,1.315),rows):
        for i,o in enumerate(l):on(h,(-.32,.0,.32)[i],y,.0,o)
def dish(x,z,y,yaw):   # plates, bowls and mugs on the two planks
    r=math.radians(yaw);a('bc_wsh',x,z,y,yaw,wl={0:0,90:1,180:2,-90:3}[yaw])
    for lx,ly,i in((-.30,.0,'plates'),(.02,.0,'bowls'),(.30,.0,'jarp'),(-.26,-.32,'jarc'),(-.02,-.32,'mug'),(.14,-.32,'mug'),(.28,-.32,'glass')):a(i,x+lx*math.cos(r)+.12*math.sin(r),z-lx*math.sin(r)+.12*math.cos(r),y+ly+.012,yaw)
def kitch(wx,z,y,t,yaw=E,wl=3):   # a run of cupboards down a side wall, from the refrigerator on
    s=1 if yaw==E else -1;x=wx-s*.31;a('fridge',wx-s*.43,z,y,yaw);a('bc_bas',x,z+.76,y,yaw,t);a('bc_snk',x,z+1.51,y,yaw,t);a('bc_drw',x,z+2.21,y,yaw,t);a('krange',wx-s*.36,z+2.84,y,yaw);dish(wx,z+1.51,y+2.02,yaw);a('soapd',wx-s*.12,z+1.86,y+.92,yaw);a('kettle',wx-s*.36,z+2.70,y+.93,yaw);a('ct_bred',x,z+.72,y+.91,yaw);a('hoodk',wx,z+2.84,y+2.05,yaw,wl=wl)
def chairs(x,z,y,yaw,dx,off,t):
    r=math.radians(yaw)
    for s in(-1,1):
        for k in dx:a('bc_din',x+k*math.cos(r)+s*off*math.sin(r),z-k*math.sin(r)+s*off*math.cos(r),y,yaw+(180 if s>0 else 0),t)
def bed(x,z,y,yaw,t,nt,lt,gap=1.06):   # a bed with its head to the wall, a stand and a lamp on either side
    r=math.radians(yaw);a('bc_bed',x+1.075*math.sin(r),z+1.075*math.cos(r),y,yaw,t)
    for s in(-1,1):n=a('bc_nig',x+s*gap*math.cos(r)+.23*math.sin(r),z-s*gap*math.sin(r)+.23*math.cos(r),y,yaw,nt);on(n,0,.60,0,'bc_tlp');
# the lobby
a('bc_lan',0,4.3,C0);a('bc_lan',-.55,-4.4,C0);a('bc_con',-1.56,.9,yaw=W);a('bc_mir',-1.75,.9,1.72,W,wl=1);a('bc_vas',-1.52,.62,.87);a('bc_bwl',-1.52,1.15,.87);a('bc_umb',-1.50,2.35);a('bc_hok',-1.75,-1.1,1.72,W,wl=1);a('bc_pln',-1.14,-5.1);a('bc_til',1.75,5.0,1.65,E,wl=3);a('dmat',0,5.35);a('rugs1',0,3.5,yaw=W);a('exting',1.45,-5.3,yaw=E);a('bc_scn',-1.75,-3.0,1.9,W,wl=1)
# garden apartment
a('rugpb',-7.05,3.95,yaw=W);a('bc_sof',-8.18,3.95,yaw=W,t=GN);t=a('bc_cof',-7.05,3.95,yaw=W);on(t,.25,.43,.02,'booken',12);on(t,-.28,.43,0,'bc_bwl');a('bc_arm',-5.70,4.75,yaw=-115,t=OC);a('bc_arm',-5.70,3.15,yaw=-70,t=OC);a('bc_flo',-8.30,2.55,yaw=-30);a('bc_pla',-8.35,5.35);a('pfern',-8.35,5.35,.93)
s=a('bc_shl',-5.05,-1.01);shelf(s,(('books','books2','books'),('books2','bc_va2','books'),('booken','bc_vas','books2'),('books2','books','bc_frm')));a('piano',-8.24,.02,yaw=W);a('pstool',-7.45,.02)
t=a('bc_tb4',-4.85,1.75);chairs(-4.85,1.75,0,0,(0,),.66,RD);chairs(-4.85,1.75,0,90,(0,),.70,RD);on(t,0,.76,0,'mlemb');kitch(-1.87,-.72,0,GN);a('bc_cha',-6.9,3.9,C0-PC);a('bc_pen',-4.85,1.75,C0-.02);a('bc_flu',-2.95,.8,C0-.01);a('bc_clk',-1.87,4.85,1.8,E,wl=3)
bed(-4.9,-3.50,0,E,PL,None,None);a('bc_war',-8.35,-2.02,yaw=W);d=a('bc_drs',-8.40,-5.05,yaw=W);on(d,-.35,.91,0,'bc_vas');on(d,.32,.91,0,'bc_frm');a('rugrm',-7.1,-3.5);a('bc_pen',-7.0,-3.5,C0)
a('tub',-3.35,-5.33);a('bc_van',-4.51,-2.95,yaw=W);a('bc_mir',-4.78,-2.95,1.72,W,wl=1);a('toilet',-2.24,-3.35,yaw=E);a('tp',-2.05,-3.75);a('bmat',-3.35,-4.6);a('towbar',-1.87,-2.2,1.25,E,wl=3);a('bc_flu',-3.35,-3.4,C0);a('hamper',-4.5,-1.70,yaw=W)
# the workshop
t=a('bc_tab',5.4,2.35);on(t,-.70,.76,.1,'paints',20);on(t,.55,.76,0,'bc_va2',0,GN);on(t,.15,.76,-.2,'bc_vas');on(t,-.15,.76,.2,'jars');[a('bc_stl',5.4+x,2.35+s*.80) for x,s in((-.5,1),(.5,1),(0,-1))]
a('easel',7.6,4.55,yaw=-150);a('easel',3.0,.60,yaw=60);s=a('bc_shl',3.4,-2.02);shelf(s,(('books','books2','jars'),('bc_vas','bc_va2','books'),('jarc','paints','bc_bwl'),('books2','bc_mcl','books')));s=a('bc_shl',4.6,-2.02);shelf(s,(('books2','books','books'),('bc_va2','books','bc_vas'),('books','jars','books2'),('booken','bc_bwl','books')))
d=a('bc_dsk',8.30,1.72,yaw=E);on(d,.10,.76,.12,'booken');on(d,.36,.99,-.21,'bc_vas');a('bc_din',7.65,1.72,yaw=W,t=GN);a('bc_buf',7.1,-1.94);a('bc_snl',7.1,-1.94,.95,yaw=20);a('bc_til',5.9,-2.2,2.05,N,wl=0);a('bc_pln',2.35,5.25);a('bc_arm',3.95,4.95,yaw=165,t=TC);[a('bc_lan',x,2.4,C0) for x in(3.7,5.4,7.1)];a('bc_flu',5.2,-.6,C0);a('bc_scr',2.55,-.95,yaw=70,t=GN)
# boiler room and laundry for the whole house
a('boilr',4.90,-5.38);a('wheat1',4.35,-5.36);a('epanl',3.1,-2.32,1.5,D,wl=2);a('usink',6.25,-5.44);a('washer',7.10,-5.42);a('dryer',7.75,-5.42);a('deterg',7.10,-5.5,.86);a('lbask',7.75,-5.42,.86);a('wsoft',2.95,-5.42);a('smokd',5.2,-4.0,C0);a('broom',2.2,-5.45);a('bc_flu',3.6,-4.0,C0);a('bc_flu',6.8,-4.0,C0);a('radc',8.45,-3.4,yaw=E);a('hamper',8.25,-2.65,yaw=E)
# first landing
a('bc_arm',-.05,4.95,U,D,t=RD);a('bc_pla',-1.42,5.35,U);a('pfern',-1.42,5.35,U+.93);a('bc_lan',0,3.55,C1);a('bc_lan',0,-4.0,C1);a('rugs1',0,3.45,U,W);a('bc_til',-1.75,-5.15,U+1.7,W,wl=1);a('bc_umb',1.48,5.40,U);a('bc_scn',1.75,-3.05,U+1.9,E,wl=3)
# the big apartment: salon and dining room
a('rugpr',-6.65,3.25,U,W);a('bc_sof',-8.18,2.40,U,W,t=RD);t=a('bc_cof',-6.95,2.75,U,W);on(t,.0,.43,0,'bc_vas');on(t,-.32,.43,.05,'booken',8);a('bc_arm',-6.75,1.20,U,8,t=OC);a('bc_arm',-5.55,2.05,U,-78,t=OC);a('bc_flo',-8.30,1.10,U,20);a('grandp',-3.35,4.75,U,D);a('pstool',-3.35,3.62,U);a('bc_pla',-8.35,5.35,U);a('pfern',-8.35,5.35,U+.93)
s=a('bc_shl',-2.75,-.21,U);shelf(s,(('books','books2','books'),('books2','books','bc_vas'),('booken','bc_va2','books'),('books2','bc_mcl','books')));c=a('bc_con',-7.5,-.20,U);on(c,0,.87,0,'bc_mcl');a('bc_mir',-7.5,-.4,U+1.75,N,wl=0);a('bc_dsk',-2.24,1.45,U,E);a('bc_din',-2.95,1.45,U,W,t=GN);a('bc_scn',-1.87,2.55,U+1.85,E,wl=3);a('bc_cha',-5.27,2.68,C1-PC)
t=a('bc_tab',-5.27,-3.12,U);chairs(-5.27,-3.12,U,0,(-.58,.58),.72,GN);chairs(-5.27,-3.12,U,90,(0,),1.22,GN);on(t,0,.76,0,'mlemb');[on(t,x,.76,z,'teas3') for x in(-.58,.58) for z in(-.3,.3)];a('bc_cha',-5.27,-3.12,C1-PC);b=a('bc_buf',-3.05,-.79,U,D);on(b,-.55,.95,0,'bc_va2',0,BL);on(b,.5,.95,0,'gobl');on(b,0,.95,0,'teas1');a('bc_vit',-7.55,-0.92,U,D);v=len(L)
for x,y,i in((-.2,.64,'plates'),(.2,.64,'bowls'),(-.2,1.04,'teas2'),(.02,1.04,'teas2'),(.22,1.04,'teas1'),(-.15,1.44,'bc_vas'),(.2,1.44,'glass')):on(v,x,y,0,i)
a('rugpb',-5.27,-3.12,U);a('bc_pla',-2.2,-5.40,U);a('v5',-2.2,-5.40,U+.93)
# bedroom, dressing room, bathroom
bed(4.70,1.20,U,N,BL,None,None);d=a('bc_drs',8.40,2.02,U,E);on(d,.30,.91,0,'bc_vas');on(d,-.32,.91,0,'bc_frm');a('bc_scr',7.95,5.00,U,-30);a('bc_arm',2.6,5.0,U,150,t=PL);a('bc_sid',3.45,5.30,U);a('bc_tlp',3.45,5.30,U+.59);a('rugpr',5.0,3.95,U);a('bc_cha',5.2,3.7,C1-PC);a('bc_mir',1.87,4.55,U+1.7,W,wl=1);a('bc_pla',8.35,2.92,U);a('v5',8.35,2.92,U+.93)
a('bc_war',2.62,-1.57,U);a('bc_war',3.98,-.15,U,E,t=WM);a('bc_hok',1.87,-.30,U+1.7,W,wl=1);a('bc_nig',2.10,.70,U,W);a('bc_flu',3.0,-.3,C1);a('hamper',2.12,-.60,U,W)
a('tub',8.22,-.55,U,E);a('bc_van',4.69,-.75,U,W);a('bc_mir',4.42,-.75,U+1.72,W,wl=1);a('toilet',6.20,-1.54,U);a('tp',6.62,-1.72,U);a('bmat',7.45,-.55,U,W);a('shower',4.95,.55,U,W);a('towbar',8.0,1.08,U+1.25,D,wl=2);a('bc_flu',6.4,-.4,C1);a('bc_scn',4.42,-1.45,U+1.8,W,wl=1)
# the big kitchen
Z=-5.45;a('fridge',2.35,-5.33,U);[a(i,x,Z,U,0,BL) for i,x in(('bc_bas',3.06),('bc_snk',3.81),('bc_drw',4.51),('bc_drw',5.90),('bc_bas',6.45))];a('krange',5.15,-5.40,U);a('kettle',5.0,-5.40,U+.93);a('hoodk',5.15,-5.76,U+2.05,N,wl=0);a('soapd',4.18,-5.62,U+.92);a('ct_bred',6.45,-5.5,U+.91);a('pherb',5.90,-5.55,U+.91);a('spices',3.06,-5.6,U+.91)
i=a('bc_isl',4.30,-3.72,U);on(i,-.35,.93,0,'plates');on(i,.35,.93,0,'bc_bwl');[a('bc_stl',4.30+x,-3.05,U) for x in(-.38,.38)];dish(3.3,-2.02,U+1.85,D);t=a('bc_tb4',7.50,-3.70,U);chairs(7.50,-3.70,U,0,(0,),.66,OC);chairs(7.50,-3.70,U,90,(0,),.70,OC);on(t,0,.76,0,'v5');a('bc_vit',6.35,-2.42,U,D);v=len(L)
for x,y,i in((-.2,.64,'jarp'),(0,.64,'jarc'),(.2,.64,'jarr'),(-.2,1.04,'bowls'),(.2,1.04,'plates'),(-.15,1.44,'jars'),(.15,1.44,'pasta')):on(v,x,y,0,i)
a('bc_pen',4.30,-3.72,C1);a('bc_pen',7.50,-3.70,C1);a('bc_clk',1.87,-2.8,U+1.9,W,wl=1);a('bc_flu',2.6,-3.6,C1)
# second landing
a('bc_arm',-.95,5.10,V,160,t=GN);a('bc_sid',-.05,5.30,V);a('bc_vas',-.05,5.30,V+.59);a('prubber',1.25,5.25,V);a('bc_lan',0,3.6,C2);a('bc_lan',0,-4.2,C2);a('bc_hok',-1.75,-4.6,V+1.7,W,wl=1);a('bc_til',1.75,4.9,V+1.65,E,wl=3);a('rugs1',0,3.7,V,W)
# top apartment
a('rugpb',-6.95,3.65,V,W);a('bc_sof',-8.18,2.40,V,W,t=BL);t=a('bc_cof',-7.0,2.60,V,W);on(t,.2,.43,0,'booken');on(t,-.25,.43,0,'bc_bwl');a('bc_arm',-5.75,3.35,V,-100,t=TC);a('bc_arm',-5.75,2.0,V,-80,t=TC);a('bc_flo',-8.3,1.15,V,20);a('pmonst',-8.2,5.2,V);b=a('bc_buf',-2.14,1.55,V,E);on(b,0,.95,0,'oldtv');a('bc_dsk',-3.5,5.30,V,D);a('bc_din',-3.5,4.62,V,N,t=RD)
s=a('bc_shl',-8.47,-.95,V,W);shelf(s,(('books','books2','books'),('books2','books','bc_vas'),('booken','bc_va2','books'),('books2','globew','books')));t=a('bc_tab',-6.6,-3.45,V);chairs(-6.6,-3.45,V,0,(-.58,.58),.72,OC);on(t,0,.76,0,'v5');on(t,-.55,.76,.1,'teas2');on(t,.5,.76,-.1,'teas2');kitch(-1.87,-5.30,V,CR);i=a('bc_isl',-3.95,-3.75,V,E);on(i,.3,.93,0,'plates');[a('bc_stl',-4.62,-3.75+z,V) for z in(-.38,.38)]
a('bc_cha',-6.9,2.8,C2-PC);a('bc_pen',-6.6,-3.45,C2);a('bc_pen',-3.95,-3.75,C2);a('bc_flu',-3.0,.5,C2);a('bc_clk',-1.87,-.6,V+1.8,E,wl=3)
bed(4.78,-1.2,V,N,GN,None,None);a('rugrm',5.0,1.6,V);d=a('bc_drs',8.40,2.02,V,E);on(d,-.3,.91,0,'bc_mcl');on(d,.33,.91,0,'bc_frm');a('bc_arm',7.6,4.9,V,-150,t=RD);a('bc_flo',8.3,5.35,V,-120);a('bc_con',5.2,5.56,V,D);a('pfiddle',2.3,5.25,V);a('bc_cha',5.0,2.4,C2-PC);a('bc_til',1.87,1.0,V+1.6,W,wl=1);a('bc_scn',1.87,2.45,V+1.75,W,wl=1)
a('bc_war',2.62,-5.43,V);a('bc_war',4.09,-3.2,V,E,t=WM);a('bc_hok',1.87,-2.9,V+1.65,W,wl=1);a('bc_nig',2.10,-3.9,V,W);a('bc_flu',3.1,-3.4,C2)
a('tub',6.8,-5.33,V);a('bc_van',4.79,-3.3,V,W);a('bc_mir',4.52,-3.3,V+1.70,W,wl=1);a('toilet',8.30,-2.20,V,E);a('tp',8.5,-1.75,V);a('shower',5.05,-5.23,V);a('bmat',6.8,-4.55,V);a('towbar',7.9,-1.32,V+1.25,D,wl=2);a('bc_flu',6.6,-3.4,C2)
# the roof
a('bc_ch1',-7.35,-4.45,RY);a('bc_ch3',-6.35,-4.85,RY);a('bc_ch2',7.25,-4.55,RY);a('bc_ch3',7.35,4.35,RY);a('bc_ch2',-7.45,4.45,RY);a('bc_ch1',3.35,-4.75,RY);a('bc_bnc',-4.5,-3.95,RY,0);a('bc_fnt',-4.5,-.35,RY);a('bc_bnc',-4.5,3.95,RY,D)
a('bc_prg',5.6,.35,RY);a('bc_gtb',5.6,.35,RY);[a('bc_gch',5.6+.78*math.sin(q),.35+.78*math.cos(q),RY,math.degrees(q)+180) for q in(0,2.09,4.19)];a('bc_bwl',5.6,.35,RY+.75);a('bc_pln',3.65,3.9,RY);a('bc_pln',-1.4,4.6,RY);a('bc_pln',-1.4,-4.6,RY);a('bc_snl',-7.0,1.75,RY,-60);a('bc_pln',7.6,-1.6,RY);a('bc_gch',1.25,4.6,RY,D)
a('dmat',0,6.55)
LIT={'bc_flu','bc_lan'}
for r in L:
    if r[1] in LIT:r+=[1]   # lamps on where little daylight comes
H9={0:0,1:90,2:180,3:-90};Rm=[r[2:6] for r in barca.PLAN['rooms']]
for A,B,lo,hi,h in barca.PLAN['doors']:
    x0,x1,z0,z1=Rm[A];X0,X1,Z0,Z1=Rm[B];y=barca.PLAN['rooms'][A][8];w=3 if abs(x1-X0)<.25 else 1 if abs(x0-X1)<.25 else 2 if abs(z1-Z0)<.25 else 0;at={0:z0,1:x0,2:z1,3:x1}[w];c=(lo+hi)/2;k='drglaw' if hi-lo>1.25 else 'drgla' if B in(3,11,17) else 'drpan';a(k,*((c,at) if w in(0,2) else (at,c)),y,H9[w],wl=w,t='#6e4a34')
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(lobby='whipt',one='w_floor3',onebed='w_floor3',onebath='ripple',atelier='terraz',mech='terra',hallb='whipt',salon='versail',dining='hexwood',main='versail',dress='hexwood',mbath='ripple',kitchen='whipt',hallc='whipt',three='w_floor2',threebed='w_floor2',threecl='w_floor2',threebath='ripple',roof='terra').items():S[r+'.5']=[f,None]
S['onebath.5']=['ripple','#8fa3b4'];S['mbath.5']=['ripple','#a9bcae'];S['threebath.5']=['ripple','#c9c3b0']
for r,c in dict(lobby='#cbd6c8',one='#e8dfc9',onebed='#d9c3bd',atelier='#efe9da',mech='#dcd6c6',hallb='#cbd6c8',salon='#dfe3d0',dining='#c9b48a',dress='#e6d6cc',kitchen='#e9e0c8',hallc='#cbd6c8',three='#e6ddd0',threebed='#c8d4cf',threecl='#e4ddcf').items():P(r,c)
P('main',['wlily',None]);P('onebath',['trencw','#b9ccd3']);P('mbath',['trencw',None]);P('threebath',['trencw','#e9dcc0']);S['mbath.3']=['trencc',None];S['kitchen.0']=['trencw','#f4f1e8'];S['lobby.0']=['trencc',None];S['threebath.0']=['trencc',None]
S['porch.5']=['limest',None];S['ext.0']=['pecked','#ecdfc4'];S['ext.1']=['trencc',None];S['ext.2']=['terra',None];S['ext.3']=['pecked','#d8c8a6'];S['ext.4']=['paint','#d8cdb6']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_barca.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
