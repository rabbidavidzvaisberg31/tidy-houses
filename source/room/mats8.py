"""Field stones set in mortar, for lodges, chimneys and garden walls -> site/mats, mats.json, finishes.json, fin"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['fstone']");exec(src);g=np.random.RandomState(9)
from scipy.spatial import cKDTree
k=7;P=np.array([[(i+.5+.5*(j%2)+g.uniform(-.34,.34))/k,(j+.5+g.uniform(-.30,.30))/k*1.0] for j in range(k) for i in range(k)]);P=np.concatenate([P%1,g.rand(16,2)]);n=len(P);T=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);wx=x+nz(14,.006);wy=y+nz(14,.006)
q=np.stack([wx,wy*1.25],-1);T2=T*[1,1.25];d,i=cKDTree(T2).query(q.reshape(-1,2),k=3);a,b=T2[i[:,0]],T2[i[:,1]];e=((q.reshape(-1,2)-(a+b)/2)*(a-b)).sum(1)/np.linalg.norm(a-b,axis=1);c_=T2[i[:,2]];e2=((q.reshape(-1,2)-(a+c_)/2)*(a-c_)).sum(1)/np.linalg.norm(a-c_,axis=1);e=np.minimum(e,e2).reshape(S,S);id_=(i[:,0]%n).reshape(S,S)
tone=g.uniform(-1,1,n)[id_];warm=g.uniform(-1,1,n)[id_];w=e+nz(4,.0016);f=np.clip((w-.005)/.007,0,1);f=f*f*(3-2*f);dome=np.clip(1-np.exp(-np.clip(w-.004,0,1)/.022),0,1);rock=nz(22,.5)+nz(8,.4)+nz(2.6,.28)
v=(.66+.15*tone+.045*rock)*f+(.60+nz(1.5,.03))*(1-f);v-=.16*np.exp(-((w-.005)/.005)**2);al=np.stack([v*(1+.055*warm*f),v,v*(1-.085*warm*f)],-1)
save('fstone','Field stone','Outside',al,gf(dome*2.0+rock*.12*f,.9,mode='wrap'),.88+0*x,1.9,['#b3a895','#9a948a','#c4b08f','#8a8078','#a7a7a2','#7f8a86','#c9bda8','#6d655c'],5)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
