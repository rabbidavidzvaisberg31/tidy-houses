"""For the Jerusalem stone house, own designs: golden limestone blocks dressed by hand with a smooth edge round each, and big worn slabs of cream and rose stone -> site/mats, finishes.json"""
_v6=open('mats26.py').read().split('\n');i_=[k for k,l in enumerate(_v6) if l.startswith('# ---------- silk')][0];exec('\n'.join(_v6[1:i_]).replace("'silkp','rostr','ballo','cabsq','ciment','parst'","'jersb','jersl'"))
from scipy.ndimage import gaussian_filter as gf_
Rn=np.random.RandomState(129);yy,xx=np.mgrid[0:S,0:S]/S
def nn(s):q=gf_(Rn.normal(0,1,(S,S)),s,mode='wrap');return q/q.std()
# ---------- blocks in rows of different heights, each with a smooth border and a face pecked by the point
rows=np.array([.125,.105,.14,.115,.13,.12,.14,.125]);rows/=rows.sum();top=np.r_[0,np.cumsum(rows)];e=np.full((S,S),1.);tn=np.zeros((S,S,3));pk=np.zeros((S,S))
G_=np.array([[.87,.76,.57],[.90,.81,.65],[.85,.72,.52],[.92,.84,.70],[.88,.74,.60],[.84,.74,.58]])
for r in range(len(rows)):
    k=[5,4,5,4,5,4,4,5][r];w=Rn.uniform(.75,1.3,k);w/=w.sum();off=Rn.rand();ed=np.r_[0,np.cumsum(w)];m=(yy>=top[r])&(yy<top[r+1]);u=(xx-off)%1
    for j in range(k):
        q=m&(u>=ed[j])&(u<ed[j+1]);d=np.minimum(np.minimum(u-ed[j],ed[j+1]-u),np.minimum(yy-top[r],top[r+1]-yy));e=np.where(q,d,e);tn[q]=G_[Rn.randint(len(G_))]+Rn.uniform(-.03,.03);pk[q]=Rn.uniform(.75,1.15)
ed_=e+.0010*nn(4);st=np.clip((ed_-.0026)/.0022,0,1);face=np.clip((ed_-.0125)/.005,0,1)
dots=np.clip(nn(2.1),-1.6,1.6)*.5+np.clip(nn(1.1),-1.5,1.5)*.3;stri=np.sin((xx*1.0+yy*.55)*2*pi*0+0)*0
h=st*.55+face*(.34+.20*dots)*pk+.03*nn(6)*st
C=tn*(1+.035*nn(22)+.02*nn(5))[...,None]*(1+.055*dots*face)[...,None]*(1-.035*(1-face)*st*0)[...,None];jo=np.array([.83,.77,.66])*(1+.03*nn(3))[...,None]*.90
save('jersb','Golden limestone blocks','Outside',np.clip(C*st[...,None]+jo*(1-st)[...,None],0,1),gf_(h,.7,mode='wrap')*1.25,.86+0*xx,2.35,['#ffffff','#fff1dc','#f3e3cf','#f1d9c8','#e4e2dc'],5,ks=.14)
# ---------- floor of big worn slabs, cream and rose, close joints
R2=np.random.RandomState(7);n=4;e=np.full((S,S),1.);tn=np.zeros((S,S,3));P=np.array([[.86,.77,.65],[.88,.80,.70],[.83,.68,.58],[.85,.73,.62],[.89,.83,.74]])
for r in range(n):
    k=[3,4,3,4][r];w=R2.uniform(.85,1.2,k);w/=w.sum();off=R2.rand();ed=np.r_[0,np.cumsum(w)];m=(yy>=r/n)&(yy<(r+1)/n);u=(xx-off)%1
    for j in range(k):q=m&(u>=ed[j])&(u<ed[j+1]);d=np.minimum(np.minimum(u-ed[j],ed[j+1]-u),np.minimum(yy-r/n,(r+1)/n-yy));e=np.where(q,d,e);tn[q]=P[R2.randint(5)]+R2.uniform(-.02,.02)
st=np.clip((e+.0006*nn(3)-.0018)/.0022,0,1);v=np.abs(nn(16)+.5*nn(5));vein=np.exp(-(v/.05)**2)*.05
C=tn*(1+.03*nn(30)+.018*nn(8)-vein)[...,None];save('jersl','Worn stone slabs, cream and rose','Stone' if any(q['g']=='Stone' for q in L) else L[-1]['g'],np.clip(C*st[...,None]+np.array([.60,.53,.45])*(1-st)[...,None],0,1),gf_(st*.4+.05*nn(20),1,mode='wrap'),.42+.12*np.clip(nn(14),-1,1)*.5+.3*(1-st),1.9,['#ffffff','#f3dccb','#e6ddd0','#d8d4cc'],4,ks=.4)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
