from e1h import sub
sub('house.py',[
("    key=lambda r,w:f'ext.{w-20}' if w>=20 else f'{RMS[r][0]}.{w}'","    key=lambda r,w:f'ext.{w-20}' if w>=20 else 'ext.0' if w<4 and VIC else f'{RMS[r][0]}.{w}'\n    RG={}\n    if not VIC and OUT:outside(RG)"),
("glass=GLASS,xd=XD","rail=[(mt,*[t[k] for k in 'PNF']) for (r,w,mt),t in ((k,v.parts()[0]) for k,v in RG.items() if v.p and k[1]!=8)],glass=GLASS,xd=XD"),
("    for i in range(3):K.B(g(9,5),'white',st[1]-st[0],.05,.32,((st[0]+st[1])/2,-.16*(i+1)+.02,z0-.16-.3*i),r=.008,seg=.4)","    for i in range(2):y=-.15*(i+1);K.B(g(9,5),'white',st[1]-st[0],.05,.34,((st[0]+st[1])/2,y-.025,z0-.19-.3*i),r=.008,seg=.4);K.B(g(9,5),'white',st[1]-st[0]-.04,.45+y-.03,.30,((st[0]+st[1])/2,(y-.48)/2-.01,z0-.19-.3*i),r=.004,seg=.4)"),
])
sub('street.py',[
("FRONT=dict(beach=(-3.9,8.9)","FRONT=dict(beach=(-5.42,8.9)"),
("(-3.9,-.15*(i+1),8.98+.30*i));B('stonec',1.8,.15,.04,(-3.9,-.15*(i+1)+.07,8.82+.30*i))","(-5.42,-.15*(i+1)-.025,8.98+.30*i));B('stonec',1.74,.45-.15*(i+1),.32,(-5.42,(-.15*(i+1)-.48)/2,8.97+.30*i))"),
("for k in range(5):   # planter and","for mt,P,N,F in pickle.load(open(S+'ext_beach.pkl','rb'))['rail']:verts(mt,P,N,F,'')\nfor k in range(5):   # planter and"),
("for h,rs_ in dict(beach=[(-8.2,9.2,-8.7,5.95)],vic=[(-6.7,6.7,-11.6,6.6)],craft=[(-7.4,10.4,-9.5,5.3)],villa=[(-7.2,7.2,-9.4,2.5),(-7.2,-2.7,2.4,5.3),(2.9,7.2,2.4,7.2)],show=","""# what a walker meets, in house terms. body: walls to the sky; low: rails, posts and low walls [x0,x1,z0,z1,from,to]; flat: floors [x0,x1,z0,z1]; step: [x0,x1,z0,z1, height at z0, height at z1]
A=99
WK=dict(
 beach=dict(body=[(-8.14,9.14,-5.34,4.34),(-2.9,9.14,4.3,5.94)],flat=[(-8.1,-2.9,4.3,8.82),(-8.1,9.1,-8.62,-5.3)],step=[(-6.32,-4.52,8.8,9.5,0,-.45),(4.6,6.6,-9.3,-8.6,-.45,0)],
  low=[(-8.1,4.6,-8.6,-8.48,0,1.05),(6.6,9.1,-8.6,-8.48,0,1.05),(-8.1,-7.98,-8.6,-5.3,0,1.05),(8.98,9.1,-8.6,-5.3,0,1.05),(-8.1,-7.94,4.3,8.8,0,.47),(-8.1,-6.2,8.64,8.8,0,.47),(-4.65,-2.9,8.64,8.8,0,.47),(-3.06,-2.9,5.98,8.8,0,.47),(.1,5.1,6.1,6.6,-.45,.05),(9.34,9.46,6.94,7.06,-.45,3)],path=[(-5.42,8.3),(-3.75,5.02)]),
 vic=dict(body=[(-6.14,6.14,-5.14,5.14),(-5.34,-2.46,5.1,7.04)],flat=[(-2.46,6.2,5.1,7.42),(-6.6,6.6,-10.62,-5.1)],step=[(-.75,.95,7.40,8.32,0,-.75),(-.95,.95,-11.52,-10.6,-.75,0)],
  low=[(-2.46,-.80,7.18,7.32,0,2.8),(1.0,6.14,7.18,7.32,0,2.8),(5.92,6.06,5.1,7.32,0,2.8),(-6.6,-.82,-10.6,-10.36,0,.5),(.82,6.6,-10.6,-10.36,0,.5),(-6.6,-6.36,-10.6,-5.1,0,.5),(6.36,6.6,-10.6,-5.1,0,.5),(-1.2,-.98,-11.6,-10.6,-.75,-.08),(.98,1.2,-11.6,-10.6,-.75,-.08)],path=[(.1,7.0),(.02,6.3)]),
 craft=dict(body=[(-6.64,3.74,-5.14,5.14),(3.7,9.74,-1.14,5.14)],flat=[(-6.64,.9,5.1,7.64),(-3.42,3.76,-8.52,-5.1)],step=[(-2.15,-.65,7.62,8.54,0,-.75),(-.8,1.0,-9.44,-8.5,-.75,0)],
  low=[(-6.7,-2.19,7.14,7.7,0,2.6),(-.61,.96,7.14,7.7,0,2.6),(-6.6,-6.44,5.1,7.7,0,2.6),(.70,.88,5.1,7.7,0,2.6),(-2.46,-2.16,7.6,8.65,-.75,-.2),(-.64,-.34,7.6,8.65,-.75,-.2),(-3.4,-.8,-8.48,-8.36,0,1.05),(1.0,3.74,-8.48,-8.36,0,1.05),(-3.4,-3.26,-8.5,-5.1,0,1.05),(3.6,3.74,-8.5,-5.1,0,1.05),(-7.2,-6.5,1.9,3.5,-.75,9)],path=[(-1.4,7.2),(-1.42,6.2)]),
 villa=dict(body=[(-6.64,6.64,-5.14,2.34),(-6.64,-2.76,2.3,6.34),(3.96,6.64,2.3,7.34)],flat=[(-2.76,3.96,2.3,6.74),(-6.66,6.66,-8.74,-5.1)],step=[(-.34,1.54,6.7,7.34,0,-.45),(-1.2,1.2,-9.34,-8.7,-.45,0)],
  low=[(-2.76,-.34,6.5,6.74,0,3),(1.54,3.96,6.5,6.74,0,3)]+[(x-.17,x+.17,-8.70,-8.36,0,3) for x in np.linspace(-6.47,6.47,6)],path=[(.6,6.2),(.65,3.6)]))
FLR=[];PATH={};DRS={}
def spot(h,x,z,y=0):
    X,Z,a,_=H[h];p=rot(a)@[x,0,z]+[X,0,Z];return [round(float(p[0]),3),round(y+GY[h],3),round(float(p[2]),3)]
for h,k in WK.items():
    X,Z,a,_=H[h];T=[X,Z,a*pi/180];SOL+=[['r',*T,*b] for b in k['body']]+[['r',*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['low']]
    FLR+=[[*T,*b,GY[h],GY[h]] for b in k['flat']]+[[*T,*b[:4],b[4]+GY[h],b[5]+GY[h]] for b in k['step']];PATH[h]=[spot(h,*FRONT[h],-GY[h])]+[spot(h,*p) for p in k['path']]
    d=pickle.load(open(S+f'ext_{h}.pkl','rb'));L=[]   # every way in from outside
    for q in d['doors']:
        A_,B_=d['rooms'][q['a']],d['rooms'][q['b']]
        if not B_[-1] or A_[-1]:A_,B_=B_,A_;w=q['wb']
        else:w=q['wa']
        if not B_[-1] or A_[-1] or abs(B_[6])>.1:continue
        nx,nz=((0,-1),(-1,0),(0,1),(1,0))[w];m=(q['p']+q['q'])/2;at_z=(A_[4],A_[2],A_[5],A_[3])[w];x,z=(m,at_z) if w in(0,2) else (at_z,m);r=a*pi/180
        L.append(dict(p=spot(h,x+nx*.14,z+nz*.14),n=A_[1],i=[A_[0],round(x-nx*.95,2),round(z-nz*.95,2),round(float(np.arctan2(nx,nz)),3)],f=int(B_[0] in('porch','patio','court') and A_[0] in('hall','living','foyer'))))
    DRS[h]=sorted(L,key=lambda d:-d['f'])
for h,rs_ in dict(show="""),
("    for r in rs_:SOL.append(['r',x,z,a*pi/180,*r])","    for r in rs_:SOL.append(['r',x,z,a*pi/180,*r])\nDRS['show']=[];PATH['show']=[spot('show',*FRONT['show'],-GY['show'])]"),
("sol=SOL,ground","sol=SOL,floor=FLR,ground"),
("door=DOOR[h],lab","door=DOOR[h],y=GY[h],path=PATH[h],doors=DRS[h],lab"),
# planted beds round the houses instead of a bare strip
("flat('grav',edge,.035,.035)","flat('bed',edge,.035,.035)"),
("bed('vic',2.2,6.4,6.0);","for h in('beach','vic','craft','villa'):   # low plants all round, clear of steps, paths and doors\n    g=EDGE[h][0].buffer(.12,join_style=2).exterior;clear=unary_union([pv.buffer(.25)]+[Polygon([np.array(spot(h,x_,z_))[[0,2]] for x_,z_ in((s[0]-.35,s[2]-.6),(s[1]+.35,s[2]-.6),(s[1]+.35,s[3]+.6),(s[0]-.35,s[3]+.6))]) for s in WK_STEP[h]])\n    for i,t in enumerate(np.arange(.3,g.length,.62)):\n        p=g.interpolate(t+rnd.uniform(-.12,.12))\n        if clear.contains(p) or rnd.random()<.12:continue\n        r=rnd.uniform(.17,.30);leaves(('leafB','leafB','leafG','leafF')[int(rnd.integers(4))],(p.x,r*.75,p.y),(r,r*.85,r),18,.12,h='')\nbed('vic',2.2,6.4,6.0) if 0 else 0;"),
("EDGE={}   #","WK_STEP=dict(beach=[(-6.32,-4.52,8.8,9.5),(4.6,6.6,-9.3,-8.6)],vic=[(-1.0,1.2,7.4,8.4),(-1.3,1.3,-11.6,-10.6)],craft=[(-2.5,-.3,7.6,8.6),(-.8,1.0,-9.44,-8.5)],villa=[(-.4,1.6,6.7,7.3),(-1.2,1.2,-9.3,-8.7)])\nEDGE={}   #"),
])
sub('godot/street.gd',[('"leafP":','"leafG": [[0.070, 0.130, 0.055], [0.200, 0.270, 0.120]], "leafP":')])
