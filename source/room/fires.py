"""which things burn, and where their flames stand; also a light for lamps that had none. Runs at the end of meta.py on the list of things.
fl=[kind,[[x,y,z,width,height],...]]  kind 1 candles, 2 a fire of wood, coal or gas, 3 glowing coals or a fire behind a pane; for 2 also how much of the glowing model stays as embers"""
import numpy as np,itemview as I
FIRE=dict(cd_fir=1.3,ar_stv=1.2,ph_fir=1.2,og_man=1.,du_hrt=1.3,ec_ing=1.5,firepl=1.1,wfire=.9,firep=1.5,moven=.8,dfire=1.4,gfirb=2.0,go_fir=1.6,lo_fir=2.0,nz_fir=1.3,nz_fi2=1.0,nz_cop=.7,lo_fi2=1.8,gr_man=1.3,sy_man=.9,ab_fir=1.6,ab_fi2=1.0,ab_khe=1.4,gr_khe=1.3,gw_fir=1.1,gw_inl=1.1,pm_fir=1.1,no_fir=.9,pr_fir=1.1,ky_iro=.8,bs_man=.7,ri_fir=.7,pe_fir=.7,cg_fpt=.8,tu_fir=1.,th_stv=.8,th_cfr=1.2,sv_fir=1.,eh_stv=1.1,sf_man=1.,cs_fir=1.2,ca_fir=1.3,ps_fir=1.1,sp_fir=.9,ch_ket=.7,tiki7=1.65,wd_hrt=1.2,on_fir=1.3)
COAL=dict(ng_stv=.3,ba_rng=.5,ba_gri=.7,nz_rng=.5,sn_tan=.35,et_brz=.3,dj_tea=.12,dj_sto=.33,tf_frg=.5,da_stv=.4,da_kam=.45,vstove=.35,gw_ran=.4,ct_stov=1.2,no_htr=.5,ky_hib=.3,vn_stv=.7,ri_bra=.35,cg_stv=.6,lh_stv=.8,hl_stv=.8,ch_stv=.35,cf_fog=.45,pl_stv=.4,sw_cof=.25,cp_tri=.5,je_htr=.5,wstov=.8,pbell=.6,heater=1.1)
CAND=dict(du_chd=2.2,candle=.25,candst=.25,brcan=.7,ccsti=.35,bdayc=.3,brlan=.35,wolan=.3,lantn=.3,diya=.6,chan2=2.4,ironc=2.4,ironc2=3.,irons=.6,ironf=1.3,go_chn=2.6,go_chs=1.8,go_lan=1.2,go_scn=.9,go_fla=1.3,go_can=.6,gr_chd=2.3,gr_sco=.9,gr_cst=.4,gr_hal=1.5,gw_cst=.25,pm_cdl=.25,no_gas=1.,no_gaw=.8,no_sco=.7,no_lmp=1.2,pr_cdl=.4,ri_cnd=.4,tu_chd=2.,tu_ch2=1.5,tu_sco=.8,tu_can=.45,th_scn=.7,th_lnt=.5,sv_cnd=.25,sv_fnd=.15,cs_chd=1.5,ps_chd=1.5,ps_sco=.8,tn_lan=.45,hj_can=.5,hj_cas=.5,hj_ca2=.5,hj_hav=.45,hj_mem=.2,hj_ha1=.7,hj_ha7=.7,hj_ha2=.7,hj_ha3=.7,hj_ha4=.7,hj_ha5=.6)
AT=dict(candle=[(0,.052,0)],candst=[(-.001,.216,-.001)],brcan=[(.103,.432,0),(.052,.437,-.09),(0,.483,-.001),(-.103,.432,0),(-.053,.438,.089),(-.053,.437,-.089),(.052,.437,.09)],ccsti=[(-.07,.419,0),(.07,.479,0)],bdayc=[(.06,.238,0),(.037,.238,.047),(-.013,.238,.058),(-.054,.238,.026),(-.054,.238,-.026),(-.013,.238,-.058),(.037,.238,-.047)],brlan=[(0,.105,0)],wolan=[(0,.20,0)])   # where nothing in the model glows
HT=dict(bdayc=.026,brlan=.035,wolan=.045)
OTHER=dict(mstar=(0,.9),khood=(1,.6),cg_hod=(1,.6),sv_hud=(1,.6),sl_hod=(1,.6))   # lamps that only looked lit
# lights inside things, which come on with the door and never go out while it is open (or that always burn): strength, and how blue
INNER=dict(ko_ven=.3,mr_ice=.28,mr_cou=.28,ko_sho=.25)
def glow(i):
    m=I.mesh(i).p;q=[a for k in('glow','neon') for a in m.get(k,[])];P=[];F=[];n=0
    for a in q:P.append(a[0]);n+=len(a[0])
    return (np.concatenate(P) if P else None),q
def comps(P,d=.022):   # flames that stand apart
    from scipy.cluster.hierarchy import fcluster,linkage
    if len(P)<3:return [P]
    c=fcluster(linkage(P*[1,.25,1],'single'),d,'distance');return [P[c==k] for k in np.unique(c)]
def run(K):
    R=lambda L:[round(float(x),4) for x in L];import opener;N={e['id']:e['n'].lower() for e in K};L_={e['id']:e['l'] for e in K if e.get('l')}
    for e in K:
        i=e['id'];e.pop('fl',None);e.pop('il',None)
        if i in INNER or i.endswith('_o') and (i[:-2] in opener.LITOV or any(u in N.get(i[:-2],'') for u in('fridge','refrig','freezer'))):
            Q=I.mesh(i).p.get('neon') or I.mesh(i).p.get('glow')
            if Q:P=np.concatenate([a[0] for a in Q]);P=P[P[:,1]>P[:,1].max()-.07] if i!='ko_ven' else P*0+[-.1,1.3,.1];b=(P.min(0)+P.max(0))/2;e['il']=R([b[0],P[:,1].min()-.03,b[2]+.02])+[INNER.get(i,.26),0 if i[:-2] in opener.LITOV and i!='ys_wal_o' or i[:-2] in opener.OLDF else 1]
        if i in OTHER:
            P,_=glow(i);b=(P.min(0)+P.max(0))/2;k,s=OTHER[i]
            if k==1:b[1]=P[:,1].min()-.004
            e['l']=R(b)+[k,s]
        elif i=='lantw':e['l']=[0,-.1051,.17,0,.9]
        elif i in CAND:
            if i in AT:h=HT.get(i,.042);fl=[R(p)+[round(h*.55,4),h] for p in AT[i]]
            else:
                P,_=glow(i);fl=[]
                for q in comps(P):
                    lo,hi=q.min(0),q.max(0);c=(lo+hi)/2;h=max((hi-lo)[1]*1.35,.03);fl.append(R([c[0],lo[1]-.002,c[2],h*.55,h]))
            b=np.array([f[:3] for f in fl]);b=(b.min(0)+b.max(0))/2;l=e.get('l') if i not in AT else None;e['l']=(l[:3] if l else R(b+[0,.03,0]))+[0,CAND[i]];e['fl']=[1,fl]
        elif i in FIRE or i in COAL:
            P,_=glow(i);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;s=hi-lo
            if i in COAL:e['fl']=[3,[]]
            else:
                w,h=s[0]*1.15,s[1]*1.55
                if i=='wfire':h=s[1]*1.15;w=s[0]*1.02
                if i=='ch_ket':w,h=.24,.20
                if i=='moven':w,h=.36,.17
                if i=='tiki7':w,h=.11,.24
                y=lo[1]+(0 if s[1]>.12 else -.01);d=min(.05,s[2]*.25)
                fl=[R([c[0],y,c[2]-d,w,h]),R([c[0]+w*.06,y,c[2]+d,w*.86,h*.82])]
                if s[2]>.25 and s[0]<.6:fl.append(R([c[0]-w*.12,y,c[2]+d*2,w*.6,h*.6]))   # a fire seen from every side
                e['fl']=[2,fl,round(float(lo[1]+s[1]*.34),4)]
            l=e.get('l');e['l']=(l[:3] if l else R([c[0],hi[1]+.03,hi[2]+.05]))+[0,FIRE.get(i,COAL.get(i))]
if __name__=='__main__':
    import json;K=json.load(open('site/catalog.json'));run(K);json.dump(K,open('site/catalog.json','w'),ensure_ascii=False,separators=(',',':'));print({e['id']:len(e['fl'][1]) for e in K if e.get('fl')})
