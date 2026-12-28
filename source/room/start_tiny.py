"""Furnishes the tiny house -> site/start_tiny.json (things then settle onto whatever is under them)"""
import json,math
L=[];S={}
def a(id,x,z,y=0,yaw=0,t=None,wl=-1,p=0):
    r=math.radians(yaw);L.append([len(L)+1,id,t,[x,y,z],r,[0,math.sin(r/2),0,math.cos(r/2)],p,wl]);return len(L)
def on(h,lx,ly,lz,id,yaw=0,t=None):
    e=L[h-1];c,s=math.cos(e[4]),math.sin(e[4]);return a(id,e[3][0]+lx*c+lz*s,e[3][2]-lx*s+lz*c,e[3][1]+ly+.01,math.degrees(e[4])+yaw,t)
N,W,D,E=0,90,180,-90   # facing away from the back wall, the left wall, the front wall, the right wall
SG='#7f9a86';BL='#6f93a5';CR='#ece7da';RU='#c9775a';YE='#d8b45f';U=2.4
# living room: a daybed under one window, a table that folds away under the other, a stove in the corner
s=a('ct_sofa',-1.07,2.56,yaw=W,t=SG);a('pillin',-1.15,1.92,.5,78,RU);a('pillin',-1.13,3.18,.5,100,YE)
a('ct_stov',-1.28,3.90,yaw=W);a('ct_rug',.12,2.75,yaw=W);a('dmat',.8,3.86)
t=a('ct_fold',1.11,1.86,yaw=D,t=CR);a('ct_chr',.95,1.33,yaw=N,t=BL);a('ct_chr',.95,2.40,yaw=D,t=BL);on(t,.14,.745,.12,'ct_jarf');on(t,.30,.745,-.14,'ct_matb',90)
b=a('ct_bnch',1.28,3.36,yaw=E,t=CR);on(b,-.25,.065,.02,'boots');on(b,.24,.065,.02,'basket')
a('ct_enam',.75,1.86,3.7,t=BL);a('fan3' if 0 else 'ct_enam',-.45,2.75,3.7,t=BL)
# kitchen, under the loft: everything along one wall
f=a('ct_frig',1.20,.60,yaw=E,t=CR);w=a('ct_drw',1.20,.105,yaw=E,t=BL);k=a('ct_sink',1.20,-.505,yaw=E,t=BL);r=a('ct_rang',1.21,-1.14,yaw=E,t=CR)
a('ct_plat',1.5,-1.27,1.62,E,CR,3);on(f,.0,.85,.0,'ct_bred',t=SG);on(w,-.08,.905,-.12,'ct_crok');on(w,.10,.905,.06,'mug');on(r,0,.92,.12,'kettle')
a('flush',.35,-.45,2.2);a('rugs1' if 0 else 'ct_rug',.45,-.55,yaw=W)
# under the steps: what a small house has to hide
T_=[a(i,-1.152,.46-.48*n,yaw=W) for n,i in enumerate(('ts_dr1','ts_dr2','ts_cu1','ts_cu2','ts_cu3'))]
def inn(k,lx,ly,lz,id,yaw=0,t=None):u=on(T_[k],lx,ly-.01,lz,id,yaw,t);L[u-1][6]=T_[k];return u
inn(0,0,.031,-.02,'jeans',0,BL);inn(1,0,.041,-.02,'throw',90,SG);inn(1,0,.361,.05,'tee',0,RU);inn(1,0,.405,.05,'tee',0,CR)
inn(2,0,.014,.04,'basket');inn(2,0,.508,.04,'sweat',0,YE);inn(2,0,.581,.04,'sweat',0,BL)
inn(3,-.08,.014,.12,'flour');inn(3,.10,.014,.10,'jarl');[inn(3,x,.368,.14,i) for x,i in((-.13,'jarp'),(0,'jarc'),(.13,'jarr'))];inn(3,-.10,.728,.10,'pasta');inn(3,.02,.728,.10,'pasta',12);inn(3,.13,.728,.10,'honey');inn(3,0,1.088,.05,'th_gor');inn(3,.14,1.088,.09,'tunac')
inn(4,0,.014,.02,'suitcase',90) if 0 else inn(4,0,.014,.0,'basket');inn(4,0,1.628,.0,'throw',90,RU)
PIN=[r[0] for r in L if r[1][:3]=='ts_']
# bathroom and the little room for the machines
a('ct_shwr',-.07,-3.78,yaw=N,t=CR);a('ct_toil',-1.17,-3.90,yaw=N);a('ct_basn',-1.30,-3.02,yaw=W,t=SG);a('mirr',-1.5,-2.42,1.55,W,wl=1) if 0 else None
h=a('ct_shlf',.21,-2.92,yaw=E,t=CR);[on(h,0,y,.01,i,0,c) for y,i,c in((.09,'basket',None),(.40,'towel',SG),(.71,'towel',CR),(1.02,'towelr',RU),(1.33,'ct_jarf',None))]
a('ct_pegr',-1.0,-4.2,1.45,N,CR,0) if 0 else a('towbar',-1.12,-4.2,1.25,N,wl=0);a('flush',-.75,-2.95,2.2);a('tp',-.72,-3.98)
q=a('rv_fur',.80,-3.63,yaw=W);on(q,.24,.33,0,'rv_wh');on(q,-.30,.33,0,'rv_pmp',yaw=90);a('rv_bat',1.32,-2.84,yaw=E);a('my_pan',1.5,-2.84,1.40,E,wl=3);a('smokd',.95,-2.6,2.2);a('exting',1.36,-3.60,yaw=E);a('broom',.60,-2.72,yaw=W);a('flush',.98,-3.0,2.2)
# loft
b=a('ct_bed',0,-2.98,U,N,t=SG);on(b,.35,.47,-1.08,'ct_lamp',t=RU);on(b,-.4,.47,-1.08,'books',12)
a('ct_wall',1.5,-1.74,U+.95,E,CR,3);a('ct_stol',.95,-1.74,U,t=BL);a('ct_crat',1.28,.42,U,E);a('ct_quil',.98,-.55,U,E) if 0 else None;a('ct_ladd',.30,.1,U) if 0 else None;a('ct_rug',.25,-.75,U,W)
a('ct_strg',0,-4.2,U+1.62,N,wl=0);a('ct_lant',1.5,-2.32,U+1.25,E,wl=3);a('ct_quil',-1.18,-2.1,U,W)
NR0=len(L)
# porch
a('ct_camp',-.35,5.35,yaw=-8,t=RU);a('ct_camp',-1.08,5.30,yaw=14,t=SG);a('ct_wood',-1.28,4.56);a('ct_wbox',-.57,4.34,.62,N,CR,0);a('ct_lant',1.42,4.34,1.75,N,wl=0) if 0 else a('ct_lant',.2,4.34,1.80,N,wl=0);a('dmat',.8,4.72)
NR1=len(L)
for r in L:
    if r[0] in PIN:r+=[0,None,0,1]   # built in: they open, but do not slide about
    if r[1] in('ct_lamp','ct_strg','flush') and r[3][2]<-1:r.append(1)   # lamps on in the back rooms
H9={0:0,1:90,2:180,3:-90}
def dr(id,x,z,w,t='#ffffff'):a(id,x,z,yaw=H9[w],wl=w,t=t)
dr('drgla',.8,4.2,2,'#6f93a5');dr('drlou',-.25,-1.9,0,'#ece7da');dr('drlou',.95,-1.9,0,'#ece7da')
def P(r,c,ws=(0,1,2,3)):
    for w in ws:S[f'{r}.{w}']=['paint',c] if isinstance(c,str) else c
for r,f in dict(living='widep',kitchen='widep',bath='hexa',mech='rubber',loft='widep').items():S[r+'.5']=[f,None];S[r+'.4']=['shiplap','#f3efe6']
for r in('living','kitchen','loft'):P(r,['shiplap','#f3efe6'])
P('bath',['shiplap','#dfe6df']);P('mech','#e8e4da');S['loft.0']=['shiplap','#9db0a4'];S['kitchen.3']=['subway',None]
S['porch.5']=['cedar',None];S['porch.4']=['cedar',None]
S['ext.0']=['shakes','#d9c4a0'];S['ext.0']=['clap','#5f7f8c'];S['ext.1']=['shakes','#d8c3a0'];S['ext.2']=['rubber' if 0 else 'concr','#4c5557'];S['ext.3']=['paint','#3a3f40'];S['ext.4']=['paint','#f4f0e6']
json.dump(dict(i=L,s=S,l=dict(t=.3,b=0,w=0,k=1),settle=True),open('site/start_tiny.json','w'));C={e['id'] for e in json.load(open('site/catalog.json'))};K_=json.load(open('site/mats.json'));print(len(L),{x[1] for x in L}-C,{v[0] for v in S.values()}-set(K_)-{'paint'})
