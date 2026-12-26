"""Round logs laid one on another, for lodges and cabins -> site/mats, mats.json, finishes.json, fin"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['logs']");exec(src);g=np.random.RandomState(5)
n=8;row=np.floor(y*n).astype(int)%n;v=(y*n)%1;c=v*2-1;h=np.sqrt(np.clip(1-(c/.93)**2,0,1));h=np.where(np.abs(c)<.93,h,0);tone=g.uniform(-1,1,n)[row]
def grain(sx,sy,a):   # long streaks along the logs
    q=gf(g.randn(S,S),(sy,sx),mode='wrap');return q/q.std()*a
gr=grain(60,1.1,.022)+grain(110,3.,.030)+grain(25,.7,.012);al=.62+.05*tone+gr
for k in range(26):   # knots, and long cracks where the logs dried
    i=g.randint(n);cx,cy=g.rand(),(i+g.uniform(.3,.7))/n;r=g.uniform(.006,.012);dx=(x-cx+.5)%1-.5;dy=(y-cy+.5)%1-.5;d=np.hypot(dx/1.5,dy)/r;al-=.20*np.exp(-d**2)+.05*np.exp(-((d-1.6)/.4)**2)
crack=np.zeros((S,S))
for i in range(n):
    for k in range(g.randint(1,4)):
        cx,l,cy=g.rand(),g.uniform(.12,.35),(i+g.uniform(.25,.75))/n;dx=(x-cx+.5)%1-.5;dy=y-cy-.0025*np.sin(dx*40+k);crack=np.maximum(crack,np.exp(-(dy/.0013)**2)*np.clip(1-(dx/l*2)**2,0,1))
al=al*(1-.55*crack);al=al*(.42+.58*np.clip(h*1.35,0,1));al=np.where(np.abs(c)>=.93,.52+nz(1.4,.03),al)   # a pale line of chinking between two logs
save('logs','Round logs','Outside',al,gf(h*4.2-crack*.35+gr*3,.8,mode='wrap'),.72+0*x,1.92,['#a9743f','#8a5a30','#c79a63','#6b4527','#d2b184','#7d6a55','#4c3626','#9a8f80'],5)
M['pine']=dict(t='oak',rep=1.1,fab=0,c=[.82,.64,.44],r=1,m=0)   # round timbers indoors
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
