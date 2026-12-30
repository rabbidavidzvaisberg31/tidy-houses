"""For the house in the Himalaya and the courtyard house, own designs: flat stones laid dry in thin courses; golden sandstone in fine-jointed blocks -> site/mats, finishes.json"""
import json
if any(f['id']=='dryst' for f in json.load(open('site/finishes.json'))):raise SystemExit('there already')
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'dryst','gsand'").replace('1927','55').replace('RandomState(27)','RandomState(55)'))
def blocks(hs,wl,wh,pal,joint,sp=.08):   # courses of the heights hs (they add up to 1), stones between wl and wh wide: tone, distance to the nearest joint, a number for every stone
    A=np.ones(x.shape+(3,));G=np.zeros_like(x);I=np.zeros_like(x);y0=0.;wob=nz(1.,.0024,(40,60))+nz(1.,.0016,(5,16))*(len(hs)>5)
    for h in hs:
        w=[];s=0.
        while s<1-wl*.6:q=min(R.uniform(wl,wh),1-s);w.append(q);s+=q
        w=np.array(w)/sum(w);e=np.r_[0,np.cumsum(w)]+R.rand();yy=(y+wob-y0)%1;m=yy<h
        for a,b in zip(e[:-1],e[1:]):
            xx=(x+wob.T-a)%1;k=m&(xx<b-a);d=np.minimum(np.minimum(xx,b-a-xx),np.minimum(yy,h-yy));c=np.array(pal[R.randint(len(pal))])*R.uniform(1-sp,1+sp);A[k]=c;G[k]=d[k];I[k]=R.rand()
        y0+=h
    return A,np.clip((G-joint)/.0065,0,1),G,I
# ---------- dry-laid stone: thin flat pieces, no mortar, dark gaps
hs=[];
while sum(hs)<.97:hs.append(R.uniform(.040,.085))
hs=np.array(hs)/sum(hs);PAL=[(.60,.585,.55),(.54,.535,.52),(.65,.61,.54),(.50,.49,.47),(.61,.55,.48),(.57,.56,.55),(.46,.45,.44)]
A,e,G,I=blocks(hs,.06,.34,PAL,.0012,.13);b=nz(1.,1.,(3,16));f=nz(1.,1.,(1.4,7));q=nz(1.,1.,(30,30))
A=A*(1+.055*b+.045*f+.05*q)[...,None];ru=np.clip(nz(1.,1.,(14,20))-1.1,0,1)[...,None]*.5;A=A*(1-ru)+np.array([.55,.43,.30])*ru;A=A*(.46+.54*e)[...,None]
save('dryst','Dry-laid stone','Outside',np.clip(A*1.12,0,1),gf(e*1.7+I*.9*e+b*.22+f*.14,.8,mode='wrap'),.86+.03*b,1.7,['#ffffff','#d9cfc0','#c2c6c9','#e0cba8'],2.6,ks=.25)
# ---------- golden sandstone, sawn blocks with fine joints and the marks of the chisel
PAL=[(.86,.70,.44),(.82,.67,.44),(.87,.74,.52),(.79,.65,.45),(.86,.70,.46)]
A,e,G,I=blocks([.25]*4,.20,.42,PAL,.0011,.035);b=nz(1.,1.,(5,26));q=nz(1.,1.,(50,50));f=nz(1.,1.,(1,1));c=np.sin((x*150+y*46)*2*pi)*(I>.45)
A=A*(1+.030*b+.028*q+.016*f+.010*c)[...,None]*(.74+.26*e)[...,None]
save('gsand','Golden sandstone','Outside',np.clip(A*1.06,0,1),gf(e*.8+b*.08+c*.10+f*.05,.7,mode='wrap'),.80+.02*b,1.8,['#ffffff','#f2dcc0','#e8c9a8','#e6e0d2'],2.0,ks=.3)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
