"""For the coral-stone town house, own designs: palm thatch, rough coral stone with lime between, mangrove-pole ceiling, a carved band of rosettes, block-printed cotton -> site/mats, finishes.json"""
_v6=open('mats26.py').read().split('\n');i_=[k for k,l in enumerate(_v6) if l.startswith('# ---------- silk')][0];exec('\n'.join(_v6[1:i_]).replace("'silkp','rostr','ballo','cabsq','ciment','parst'","'thatc','coral','mpole'"))
from scipy.ndimage import gaussian_filter as gf_
Rn=np.random.RandomState(128);yy,xx=np.mgrid[0:S,0:S]/S
# ---------- palm thatch: rows of folded leaves, each hanging over the one below
def tile1(k,sg):   # noise along x that repeats
    v=gf_(Rn.normal(0,1,k),sg,mode='wrap');v/=v.std()+1e-9;return np.interp(np.arange(S)*k/S,np.arange(k+1),np.r_[v,v[0]])
al_=np.full((S,S),.46);ht_=np.zeros((S,S));n=6
for r in range(n):
    fine,mid=tile1(S,.7),tile1(S,3.);edge=.10*tile1(S,1.2)*.35+.05*tile1(S,8.)*.5;f=(yy*n-r)%n   # 0 at the top of this row, 1 at its lower edge
    low=1.12+edge[None,:];ins=f<low;t=np.clip(f/low,0,1);shift=(Rn.randint(0,S)+(f*9*np.sin(xx*2*pi*5+r)).astype(int)+np.arange(S)[None,:])%S
    tone=.70+.085*fine[shift]+.05*mid[shift]-.20*(1-t)**3*(f<1.2)-.12*np.clip((t-.93)/.07,0,1);top=(ht_<=.5+.5*t)|(r==0)
    m=ins&(f<1.0+edge[None,:]);al_=np.where(m,tone,al_);ht_=np.where(m,.35+.5*t+.10*fine[shift],ht_)
save('thatc','Palm thatch','Outside',np.clip(al_,0,1),gf_(ht_,.7,mode='wrap'),.92+0*xx,1.7,['#d9c49c','#c7ac7c','#b9a488','#a08f78','#8f8a80'],7,ks=.12)
# ---------- coral stone: rough pale blocks, pitted, lime between them
P_=Rn.rand(46,2);D_=[]
for ox in(-1,0,1):
    for oy in(-1,0,1):D_.append(P_+[ox,oy])
A_=np.concatenate(D_);from scipy.spatial import cKDTree
wx_=xx+.012*gf_(Rn.normal(0,1,(S,S)),18,mode='wrap')*18;wy_=yy+.012*gf_(Rn.normal(0,1,(S,S)),18,mode='wrap')*18;d_,i_=cKDTree(A_*[1,1.45]).query(np.c_[wx_.ravel(),wy_.ravel()*1.45],k=2);gap=(d_[:,1]-d_[:,0]).reshape(S,S);id_=(i_[:,0]%46).reshape(S,S);tn=Rn.uniform(-1,1,46)[id_]
def nn(s):q=gf_(Rn.normal(0,1,(S,S)),s,mode='wrap');return q/q.std()
pit=np.clip(nn(2.2)-1.0,0,2)+np.clip(nn(5)-1.3,0,2)*.7;st=np.clip((gap-.016)/.02,0,1);C1,C2=np.array([.80,.74,.65]),np.array([.90,.88,.83]);col=(C1+.055*tn[...,None]*np.array([1,.95,.8])+.02*nn(9)[...,None])*(1-.30*np.clip(pit,0,1))[...,None];col=col*st[...,None]+(C2+.012*nn(3)[...,None])*(1-st[...,None])
save('coral','Coral stone and lime','Outside',np.clip(col,0,1),gf_(st*.6-.45*np.clip(pit,0,1.4)*st+.05*nn(2),.8,mode='wrap'),.9+0*xx,1.9,['#ffffff','#efe2cc','#e2d2c4','#d6dcd8'],5,ks=.15)
# ---------- ceiling of close mangrove poles with lime between
n=9;u=(xx*n+.05*np.sin(yy*2*pi+np.floor(xx*n)*2.1))%1;k_=np.floor(xx*n+.05*np.sin(yy*2*pi+np.floor(xx*n)*2.1)).astype(int)%n;w=Rn.uniform(.27,.34,n)[k_];d=np.abs(u-.5);on=d<w;h=np.sqrt(np.clip(1-(d/w)**2,0,1));bark=nn(1.6)*.03+gf_(Rn.normal(0,1,(S,S)),(26,1.2),mode='wrap')*1.1*.10
C3=np.array([.34,.20,.13]);tn=Rn.uniform(-.05,.05,n)[k_];col=np.where(on[...,None],(C3+tn[...,None]*.8+bark[...,None])*(.45+.55*h)[...,None],np.array([.90,.87,.80])*(.78+.22*np.clip((d-w)/.10,0,1))[...,None])
save('mpole','Ceiling of mangrove poles','Outside' if 0 else 'Wall panels' if any(q['g']=='Wall panels' for q in L) else 'Wood',np.clip(col,0,1),gf_(np.where(on,h,0),1,mode='wrap')*2.2,.8+0*xx,1.35,['#ffffff','#e9d2b8','#d8c8c0'],4,ks=.3)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
