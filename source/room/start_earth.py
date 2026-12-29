"""Furnishes the house built into a hillside -> site/start_earth.json"""
from startlib import *
H=House('earth');a,on,w,c=H.a,H.on,H.w,H.c;M=H.M;I={q[0]:i for i,q in enumerate(H.R)}
WH='#f3eee2'
for q in H.R:H.S[q[0]+'.4']=['paint','#f7f3ea']
for k,v in dict(main=['w_oak',None],living=['w_oak',None],hall=['flagt',None],kitchen=['w_oak',None],two=['w_oak',None],gal=['flagt',None],dress=['w_oak',None],mbath=['pebble',None],lib=['w_oak',None],study=['w_oak',None],root=['flagt',None],mech=['concr',None],craft=['terra',None],bath=['pebble',None],laun=['flagt',None],porch=['flagt',None],terr=['flagt',None],sporch=['flagt',None]).items():H.S[k+'.5']=v
H.paint('main living hall kitchen two gal dress lib study craft mech laun root mbath bath',['smooth','#f8f1e2']);H.paint('root',['fstone',None])
H.S['ext.0']=['fstone',None];H.S['ext.1']=['plast','#e6dcc8'];H.S['ext.2']=['slate',None];H.S['ext.3']=['fstone',None];H.S['ext.4']=['paint','#3a3a38']
H.doors(('drwarc','#c89a6a'),('drgla','#4a4038'),('drpan','#ecd2ac'),extra={(3,16):('drgla','#4a4038'),(14,17):('drced','#c89a6a')})

SZ={e['id']:e['s'] for e in json.load(open('site/catalog.json'))};top=lambda:len(H.L);lit=lambda:H.L[-1].append(1);sin,cos,rad=math.sin,math.cos,math.radians
SAGE,CLAY,SAND,OAT,MOSS='#a9b08c','#b9805c','#d9c7a4','#eee5d3','#6f7a4e'
def L_(q,rr,ang,id,face=None,t=None):g=rad(ang);x,z=M.LX+rr*cos(g),M.LZ+rr*sin(g);fx,fz=face or (M.LX,M.LZ);return a(id,x,z,yaw=math.degrees(math.atan2(fx-x,fz-z)),t=t)
# ---- living room: the stove with its warm bench, a sofa across from it
i=I['living'];a('eh_stv',-8.38,2.32,yaw=W);lit();a('eh_rug',-6.35,2.55,yaw=W,t=OAT);b=a('lo_cof',-6.45,2.55,yaw=W);on(b,-.25,.435,.05,'eh_cut') if 0 else on(b,.18,.435,-.02,'books2');on(b,-.30,.435,.05,'candst');lit()
a('eh_sof',-4.85,2.55,yaw=E,t=OAT);a('eh_chr',-7.35,4.85,yaw=160,t=SAGE);a('eh_chr',-5.65,4.95,yaw=195,t=SAGE);a('lo_sid',-6.5,5.25);on(top(),0,.50,0,'plamp');lit()
a('eh_nic',-2.43,.75,yaw=E);a('moliv',-8.25,5.45);a('eh_bnc',-7.72,-.70,t=CLAY);w(i,0,-7.72,1.75,'a_woodrd') if 0 else w(i,0,-7.72,1.72,'tapes');a('ferns',-3.15,-.42);w(i,0,-3.10,1.95,'a_birchx' if 0 else 'a_olive') if 0 else None;a('drifl',-3.05,4.95);lit();a('ct_wood',-8.45,.72,yaw=W);c(i,-5.5,2.55,'eh_pnd')
# ---- entrance
i=I['hall'];a('dmat',M.CH,4.05,yaw=D);a('eh_bnc',-1.84,.70,yaw=W,t=SAGE);w(i,1,.70,1.62,'eh_peg');w(i,3,.45,1.55,'eh_soi');a('eh_drm',.82,-.42);on(top(),0,.48,0,'eh_cut') if 0 else on(top(),0,.48,0,'pterr');a('pfern',.72,4.05);a('shoer',.95,1.25,yaw=E);c(i,M.CH,2.6,'eh_pn2')
# ---- kitchen and dining
i=I['kitchen'];q=5.6-.34
for id,x in(('eh_bas',1.74),('eh_dra',2.49),('eh_snk',3.24),('eh_bas',4.14),('eh_dra',4.89)):b=a(id,x,q,yaw=D);on(b,0,.91,.02,{1.74:'pherb',4.14:'dryrk' if 0 else 'fbowl' if 0 else 'kettle' if 0 else 'cg_lem',4.89:'soapd' if 0 else 'jam'}[x]) if x in(1.74,4.14) else None
q=-1+.34;a('eh_ckt',5.70,q);on(top(),-.15,.918,.12,'kettle');w(i,0,5.70,2.10,'hoodp');b=a('eh_crn',6.615,q);on(b,-.20,.91,.0,'toast');a('fridge',1.74,-1+.41);b=a('eh_bas',2.67,q);on(b,-.12,.91,-.02,'coffm');on(b,.25,.91,0,'jam');w(i,0,2.67,1.45,'ctilf')
q=7.15-.34
for id,z in(('eh_bas',.12),('eh_bas',1.02),('eh_dra',1.77)):a(id,q,z,yaw=E)
on(top()-1,.0,.91,.02,'bread');on(top()-3,-.1,.91,.02,'grue3');w(i,3,.12,1.62,'eh_shf');w(i,3,1.42,1.62,'eh_shf')
t=a('eh_tab',4.0,2.25,yaw=W)
for z in(1.50,2.25,3.00):a('eh_dch',3.24,z,yaw=W);a('eh_dch',4.76,z,yaw=E)
on(t,0,.75,0,'fltuy');on(t,.55,.75,.05,'candst');lit();c(i,4.0,1.75,'eh_pn3');c(i,4.0,2.75,'eh_pn3');a('regis',2.2,.35);a('lo_sid',6.80,4.62);on(top(),0,.50,0,'pherb')
# ---- main bedroom
i=I['main'];a('eh_bed',-12.03,1.95,yaw=W,t=OAT);a('eh_rug',-10.95,1.95,yaw=W,t=SAND);a('eh_drm',-12.88,.52);on(top(),0,.48,0,'plamp');lit();a('eh_drm',-12.88,3.38);on(top(),0,.48,0,'plamp');lit();a('eh_drs',-9.16,1.55,yaw=E);on(top(),-.45,.80,0,'pterr');on(top()-1,.42,.80,0,'candst');w(i,3,1.55,1.46,'eh_mir');a('eh_chr',-9.75,3.45,yaw=215,t=CLAY);w(i,0,-10.75,1.60,'a_wheatr' if 0 else 'a_orchrd');c(i,-10.95,1.95,'eh_pn2')
# ---- dressing room and the bathroom behind it
i=I['dress'];a('eh_war',-10.66,-2.01,yaw=E);a('shoer',-13.02,-2.01,yaw=W);w(i,1,-2.01,1.55,'march') if 0 else w(i,1,-2.01,1.35,'eh_mir');c(i,-11.97,-2.0,'flush')
i=I['mbath'];a('eh_tub',-11.55,-5.36,t=None);a('eh_van',-10.19,-4.05,yaw=E);w(i,3,-4.05,1.62,'eh_mir');a('toilet',-12.85,-4.35,yaw=W);a('th_tow',-10.22,-5.45,yaw=E);a('bmat',-11.55,-4.55);on(0 if 0 else top()-4,0,.0,0,'x') if 0 else None;c(i,-11.3,-3.7,'flush')
# ---- guest bedroom
i=I['two'];a('eh_bed',8.44,2.15,yaw=W,t=SAGE);a('eh_rug',9.5,2.15,yaw=W,t=OAT);a('eh_drm',7.60,.72);on(top(),0,.48,0,'plamp');lit();a('eh_drm',7.60,3.58);on(top(),0,.48,0,'pterr');a('eh_drs',9.15,-.73);on(top(),.4,.80,0,'plamp');lit();a('eh_war',10.61,-.68);a('eh_chr',10.55,3.35,yaw=215,t=CLAY);w(i,0,9.15,1.55,'eh_mir');c(i,9.5,2.0,'eh_pn2')
# ---- the gallery
i=I['gal']
for wl,x,id in((0,-7.45,'a_stars'),(0,-6.1,'a_vetern'),(0,1.25,'a_wheat'),(0,3.68,'a_sunfl'),(0,6.2,'a_mongar'),(2,-7.85,'a_lgeorg'),(2,-2.8,'a_stoke'),(2,1.8,'a_adress'),(2,6.3,'a_wheatr')):w(i,wl,x,1.55,id)
a('eh_drm',-2.95,-2.62);on(top(),0,.48,0,'pfern');a('eh_drm',3.68,-2.62);on(top(),0,.48,0,'plamp');lit()
for x in(-5.4,-.5,4.2):c(i,x,-2.0,'flush')
for x in(-3.2,2.4,8.35):a('regis',x,-1.32)
# ---- the round library
i=I['lib']
for k,g in enumerate((147.5,188.5,229.5,270.5,311.5,352.5,33.5)):L_('lib',2.440,g,'eh_li2' if k%2 else 'eh_lib')
a('rugsh2' if 0 else 'eh_rug',M.LX,M.LZ-.15,t=MOSS);L_('lib',1.12,205,'eh_chr',face=(M.LX,M.LZ+1.2),t=CLAY);L_('lib',1.12,335,'eh_chr',face=(M.LX,M.LZ+1.2),t=CLAY);a('lo_sid',M.LX,M.LZ-1.05);on(top(),0,.50,0,'plamp');lit();a('regis',M.LX+1.75,M.LZ+.55)
# ---- study
i=I['study'];b=a('eh_dsk',-7.85,-3.42 if 0 else -5.52);on(b,-.55,.74,0,'plamp');lit();on(b,.05,.74,.05,'lap');on(b,.50,.74,-.02,'pterr');a('eh_dch',-7.85,-4.88,yaw=D);a('eh_nic',-9.60,-4.92,yaw=W);w(i,3,-4.6,1.55,'a_basket');a('eh_chr',-7.42,-3.62,yaw=235,t=SAGE);c(i,-8.3,-3.75,'flush')
# ---- root cellar
i=I['root'];a('gm_jars',-1.22,-5.05,yaw=W);a('gm_jars',.02,-5.74);a('gm_jars',1.14,-4.95,yaw=E);b=a('pcrate',.98,-3.62,yaw=E);on(b,-.1,.04,.0,'swpot');on(b,.08,.04,.05,'swpot');on(b,.05,.04,-.1,'swpot');a('gr_jug',-1.10,-3.95,yaw=W);c(i,0,-4.4,'flush')
# ---- mechanical room, pottery room, bathroom, mudroom
i=I['mech'];a('furn',1.98,-5.42);a('wheat2',2.92,-5.55);w(i,3,-4.35,1.5,'epanl');w(i,1,-3.9,1.4,'broom') if 0 else None;c(i,2.4,-4.3,'flush')
i=I['craft'];a('st_whl',4.55,-4.30,yaw=D);a('st_kil',5.42,-5.46);a('st_wdg',3.76,-5.30 if 0 else -4.9,yaw=W);b=a('usink',4.62,-5.60);w(i,3,-4.0,1.50,'eh_shf');w(i,1,-3.85,1.55,'eh_shf') if 0 else None;c(i,4.7,-3.7,'flush')
i=I['bath'];a('shower',6.52,-5.41);a('toilet',7.75,-5.55);a('eh_van',6.29,-3.75,yaw=W);w(i,1,-3.75,1.62,'eh_mir');a('th_tow',8.70,-4.3,yaw=E);a('bmat',7.1,-4.6);c(i,7.45,-3.75,'flush')
i=I['laun'];a('washer',9.42,-5.55);a('dryer',10.06,-5.55);on(top(),0,.85,0,'deterg');a('usink',10.80,-5.60);w(i,1,-3.75,1.62,'eh_peg');a('shoer',9.20,-3.75,yaw=W);a('hamper',11.05,-4.45,yaw=E);a('dmat',10.85,-2.15,yaw=E);a('pfern',9.45,-1.55) if 0 else a('eh_bnc',10.1,-1.42,yaw=D,t=MOSS);c(i,10.15,-3.4,'flush')
# ---- outside
a('pfern',-1.62,5.12);a('pfern',.62,5.12);a('lo_adi',2.35,6.85,t=None);a('lo_adi',4.05,6.85);a('lo_sid',3.2,6.75);a('moliv',6.65,7.80)
H.save()
