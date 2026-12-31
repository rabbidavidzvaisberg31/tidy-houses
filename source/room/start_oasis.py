"""Furnishes the earthen oasis house -> site/start_oasis.json"""
from startlib import *
H=House('oasis');a,on,w,c=H.a,H.on,H.w,H.c;I={q[0]:i for i,q in enumerate(H.R)};Y1,Y2,Y3=H.M.Y1,H.M.Y2,H.M.Y3;top=lambda:len(H.L);lit=lambda:H.L[-1].append(1)
def fill(k,rows):[on(k,*r[:4],*(r[4:] or (0,None))) for r in rows]
def shelf(x,z,yaw,rows):k=a('oa_shl',x,z,yaw=yaw);fill(k,rows)
RD,OC,CR,GN,BL,PL='#b5533a','#c98a3a','#e9dcc0','#5f7a5a','#466a80','#8a4a5c'
W_='#fbf5e8'
for q in H.R[:20]:H.paint(q[0],['plast',W_])
for k,v in dict(main='#f3e2cc',lib='#f6ead2',two='#f3e4d6',three='#eef0e2',guest='#f6e6cc',store='#ecdcc0',mech='#ece4d2',bathm='#eef2ea',bathu='#eef2ea',bathg='#eef2ea').items():H.paint(k,['plast',v])
FL=dict(entry=['limest','#e6cfa0'],stair=['limest','#e6cfa0'],store=['concr','#e0c8a0'],mech=['concr',None],bathg=['hexa','#f0eee0'],bathm=['hexa','#f0eee0'],bathu=['hexa','#f0eee0'],lane=['limest','#d9bd8c'],back=['limest','#d9bd8c'])
for q in H.R:H.S[q[0]+'.5']=FL.get(q[0],['terra','#e6c09a'])
H.ceil(' '.join(q[0] for q in H.R[:20]),['plast','#efe0c2'])
H.S.update({'ext.0':['plast','#e0b27c'],'ext.1':['plast','#f6efe0'],'ext.2':['plast','#dcc094'],'ext.3':['limest','#dcc094'],'ext.4':['paint','#8a6a48'],'ext.6':['concr',None]})
# ---- street level: the entry, stores, tools, pumps, laundry
r=I['entry'];a('dmat',.6,1.92);a('oa_mt2',1.62,-1.86,t=RD);k=a('oa_che',-.92,1.45,yaw=W);on(k,-.25,.555,0,'oa_tlm');lit();on(k,.26,.555,0,'oa_bas');w(r,3,-.30,1.60,'hooks');a('shoer',3.0,-.30,yaw=E);a('ri_ja2',2.95,2.05);a('rugj2',.7,.1);w(r,0,1.6,1.75,'jo_try');c(r,.75,.2,'oa_pn2')
r=I['stair'];a('ri_ja2',5.10,1.98);w(r,2,4.2,1.85,'ri_sco');lit()
r=I['store'];shelf(-5.20,-1.55,W,[(-.22,.125,0,'pcrate'),(.24,.125,0,'gr_bas'),(-.22,.625,0,'gr_bas'),(.24,.625,0,'je_olw'),(-.20,1.125,0,'toolb'),(.24,1.125,0,'pcrate2')]);shelf(-5.20,-.55,W,[(-.22,.125,0,'pcrate2'),(.24,.125,0,'pcrate'),(0,.625,0,'gr_bas'),(.22,1.125,0,'gr_bas'),(-.22,1.125,0,'je_oil')])
a('ri_jar',-5.08,.45);a('ri_jar',-5.05,1.15);a('ri_ja2',-4.55,.62);a('obench',-2.6,2.0,yaw=D);a('bikea',-3.95,1.35,yaw=90);a('laddr',-1.62,1.95,yaw=D) ;a('broom',-4.75,2.12,yaw=D);c(r,-3.4,0,'oa_pn2');a('eg_man',-3.1,-2.05)
r=I['mech'];a('boilr',-4.80,-4.93);a('jo_tnk',-4.86,-3.35,yaw=W);a('ptank',-3.60,-4.98);w(r,0,-2.75,1.50,'epanl');a('usink',-1.68,-4.75,yaw=E);a('broom2',-1.55,-3.6,yaw=E);c(r,-3.2,-3.8,'ky_bul')
r=I['bathg'];a('ri_shw',-.70,-4.80);a('ri_toi',2.15,-4.96);a('ri_wsh',2.86,-2.93,yaw=E);k=a('washer',2.84,-3.78,yaw=E);on(k,0,.85,0,'deterg');k=a('dryer',2.84,-4.42,yaw=E);on(k,0,.85,0,'gr_bas');a('bmat',2.2,-2.95,yaw=90);w(r,2,1.0,1.35,'towbar');a('wbasket',.35,-2.62);c(r,1.0,-3.8,'ri_cei')
# ---- the white hall and its alcove
H.y=Y1;r=I['hall'];a('oa_mat',2.77,1.15,yaw=E,t=RD);a('rugj2',1.55,1.15,yaw=90);k=a('oa_low',1.62,1.15);on(k,0,.342,0,'oa_tea',90);k=a('oa_che',-.42,-1.98);on(k,-.22,.555,0,'oa_tlm');lit();on(k,.25,.555,0,'eg_jug',90);w(r,0,-.40,1.75,'ri_mir');w(r,3,1.15,1.75,'oa_bow');a('ri_puf',1.55,2.02,t=OC)
a('ri_ja2',2.95,-1.98);a('ri_jar',2.45,-1.95);a('oa_mt2',-.42,1.86,yaw=D,t=OC);[(w(r,s,x,2.0,'ri_sco'),lit()) for s,x in((0,2.2),(2,2.45),(3,-1.75))];c(r,-.55,0,'eg_lan')
H.y=Y1+.30;r=I['alc'];[a('oa_mat',-4.98,z,yaw=W,t=GN) for z in(-1.04,1.04)];a('oa_mt2',-3.80,-1.87,t=GN);a('oa_mt2',-3.80,1.87,yaw=D,t=GN);a('rugj',-3.35,0,yaw=90);k=a('oa_low',-3.75,0);on(k,-.12,.342,.10,'oa_dat');on(k,.20,.342,-.15,'oa_tlm');lit();w(r,1,0,1.55,'oa_mir');c(r,-3.75,0,'oa_pn2');[a('ri_pil',-2.55,z,t=OC) for z in(-.75,.75)]
H.y=Y1;r=I['stair1'];a('ri_ja2',5.10,1.98);w(r,2,4.2,1.85,'ri_sco');lit()
r=I['main'];a('oa_bed',2.12,-4.18,yaw=E,t=RD);k=a('ri_nst',2.90,-2.96,yaw=E);on(k,0,.62,0,'oa_tlm');lit();a('oa_cup',-.94,-4.62,yaw=W);k=a('ri_sid',.78,-5.02);on(k,0,.60,0,'ct_jarf');a('rugj2',.45,-3.9,yaw=90);a('ri_puf',.05,-4.75,t=RD);w(r,3,-4.18,1.75,'ri_wov');c(r,.6,-3.9,'oa_pn2');k=top()
r=I['bathm'];a('ri_tub',-4.94,-3.9,yaw=90);a('ri_wsh',-3.40,-4.98);a('ri_toi',-1.95,-4.96);a('bmat',-3.4,-4.25);a('ri_stn',-4.94,-2.72,yaw=W) ;w(r,2,-3.0,1.35,'towbar');a('wbasket',-2.65,-5.08);a('paloe',-4.94,-5.05);c(r,-3.3,-3.7,'ri_cei')
r=I['sit'];k=a('oa_din',.10,4.85);on(k,0,.75,0,'oa_dat');on(k,.55,.75,-.1,'eg_jug',20);on(k,-.5,.75,.05,'oa_tlm');lit();[a('je_cha',.10+x,4.85+s*.72,yaw=N if s<0 else D) for s in(-1,1) for x in(-.48,.48)];c(r,.10,4.85,'oa_pn2')
a('oa_mat',4.98,4.85,yaw=E,t=BL);k=a('oa_low',3.85,4.85);on(k,0,.342,.05,'oa_tea',90);a('rugj2',3.75,4.85,yaw=90);a('oa_cha',2.75,5.40,yaw=100,t=BL);a('oa_cha',2.75,4.30,yaw=80,t=BL);c(r,3.85,4.85,'oa_pn2');shelf(2.25,2.62,N,[(-.22,.125,0,'gr_bas'),(.24,.125,0,'gr_bas'),(-.25,.625,0,'ct_jarf'),(.18,.625,0,'jo_tea'),(-.2,1.125,0,'ri_sug'),(.22,1.125,0,'oa_tlm')]);a('psnake',5.10,2.75);w(r,0,4.1,1.6,'ri_pan')
r=I['guest'];a('oa_bed',-4.34,4.55,yaw=W,t=OC);k=a('ri_nst',-5.12,3.42,yaw=W);on(k,0,.62,0,'oa_tlm');lit();a('oa_cup',-4.05,2.73);a('oa_cha',-1.95,5.35,yaw=215,t=OC);a('rugj2',-2.6,4.55,yaw=90);k=a('ri_puf',-1.75,4.35,t=OC);w(r,1,4.55,1.65,'ri_pla');c(r,-2.9,4.2,'oa_pn2')
# ---- the third level: books, the loft window, bedrooms
H.y=Y2;r=I['stair2'];a('ri_ja2',5.10,1.98);w(r,3,1.7,1.85,'ri_sco');lit()
r=I['lib'];OB=iter(['ri_box','je_olw','oa_tlm','books','oa_dat','ri_box','je_olw','books2']*2)
for n_,x in enumerate((2.50,1.19,-.12,-1.43)):   # four tall bookcases, each shelf in two halves: rows of books, stacks, a small thing here and there
    k=a('ri_bks',x,-2.62,yaw=D)
    for m_,y in enumerate((.082,.462,.842,1.222,1.602)):
        for s_ in(0,1):
            u=.31*(2*s_-1);q_=(n_*3+m_*2+s_)%5
            if q_==2:on(k,u,y,0,next(OB))
            else:[on(k,u+v,y,0,i_) for v,i_ in {0:((-.13,'bookr'),(.13,'bookr2')),1:((-.12,'bookr2'),),3:((.12,'bookr'),),4:((-.13,'bookr2'),(.13,'books'))}[q_]]
a('ri_des',.05,-4.96);a('je_cha',.05,-4.35,yaw=D);k=a('oa_mt2',-4.98,-4.35,yaw=W,t=PL);a('oa_cha',-2.55,-4.55,yaw=-60,t=PL);k=a('ri_stl',-3.75,-4.45);on(k,0,.46,0,'oa_tlm');lit();k=a('ri_sid',2.35,-5.02);on(k,0,.60,0,'globew');a('rugj',-.2,-3.95);a('rugj2',-3.9,-4.3,yaw=90);[c(r,x,-3.9,'oa_pn2') for x in(1.6,-1.0,-3.8)];a('psnake',-5.10,-2.75)
r=I['gal'];a('oa_mat',-4.98,0,yaw=W,t=OC);k=a('oa_low',-3.55,.0);on(k,0,.342,0,'je_bkg');[a('ri_puf',-2.45,z,t=OC) for z in(-.65,.65)];a('rugj',-3.5,0,yaw=90) ;w(r,1,0,1.55,'ri_wov');k=a('oa_bas',-1.85,2.0,yaw=D);a('psnake',-5.10,1.95);c(r,-3.5,0,'oa_pn2')
r=I['three'];a('oa_be1',-4.34,5.28,yaw=W,t=GN);k=a('ri_nst',-5.12,4.38,yaw=W);on(k,0,.62,0,'oa_tlm');lit();a('oa_cup',-5.11,3.15,yaw=W);a('ri_des',-1.68,4.75,yaw=E);a('je_cha',-2.35,4.75,yaw=W);a('rugj2',-3.2,4.1);k=a('toych',-2.15,2.70);on(k,0,.46,0,'bear');w(r,3,4.75,1.75,'ri_pn2');c(r,-3.3,4.2,'oa_pn2')
r=I['bathu'];a('ri_shw',-.72,4.60,yaw=W);a('ri_toi',-.10,5.66,yaw=D);a('ri_wsh',.78,4.55,yaw=E);a('bmat',.18,4.55,yaw=90);a('wbasket',.80,5.55,yaw=E);c(r,0,4.3,'ri_cei')
r=I['two'];a('oa_be1',4.34,5.28,yaw=E,t=BL);k=a('ri_nst',5.12,4.38,yaw=E);on(k,0,.62,0,'oa_tlm');lit();a('oa_cup',1.49,4.35,yaw=W);a('oa_cha',1.75,5.55,yaw=140,t=BL);k=a('toych',4.90,2.72);on(k,0,.46,0,'gr_bas');a('rugj2',2.9,4.3,yaw=90);w(r,0,2.4,1.6,'ri_stm');c(r,3.1,4.3,'oa_pn2')
# ---- the roof: kitchen and terraces
H.y=Y3;r=I['stair3'];w(r,3,1.7,1.80,'ri_sco');lit()
r=I['kitchen'];a('ri_rng',-4.70,-4.93);lit();w(r,0,-4.70,1.98,'ri_hod');a('ri_snk',-3.0,-5.0);k=a('lo_bas',-2.15,-4.96);on(k,0,.90,0,'ri_spc');a('ri_fri',-1.35,-4.92);a('oa_cup',-1.95,-2.68,yaw=D);k=a('lo_bas',-5.05,-3.65,yaw=W);on(k,0,.90,0,'eg_jug',90);k=a('lo_bas',-5.05,-3.03,yaw=W);on(k,0,.90,0,'jo_tea')
k=a('oa_din',1.15,-3.52);on(k,-.45,.75,0,'oa_dat');on(k,.40,.75,0,'eg_kos');[a('je_cha',1.15+x,-3.52+s*.72,yaw=N if s<0 else D) for s in(-1,1) for x in(-.45,.45)];c(r,1.15,-3.5,'oa_pn2');c(r,-3.2,-3.8,'oa_pn2')
r=I['tera'];a('je_lin',-3.4,1.55);a('ri_ja2',-1.62,-1.9);a('oa_bas',-5.0,-1.75,yaw=W);a('ri_jar',-5.02,.2)
r=I['terb'];a('oa_mat',-4.98,4.75,yaw=W,t=RD);a('oa_mt2',-3.9,5.60,yaw=D,t=RD);k=a('oa_low',-3.7,4.55);on(k,0,.342,0,'oa_tea');a('rugj',-3.6,4.5);a('je_sol',4.35,4.95,yaw=D);a('jo_tnk',4.85,3.25,yaw=E);a('lounger',1.5,4.9,yaw=D);a('polive',-.4,5.45);a('ri_ja2',.25,5.55);a('ri_puf',-2.6,4.0,t=RD)
H.y=0;r=I['lane'];a('ri_ja2',3.25,5.66)
H.doors(('drwsix','#8a6a48'),('drwfou','#8a6a48'),('drwfou','#a07c54'))
H.save()
