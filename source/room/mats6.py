"""Cut stone in courses, for churches, schools and mills -> site/mats, mats.json, finishes.json, fin"""
import re
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['ashlar']");exec(src);g=np.random.RandomState(11)
rows=[.0,.135,.25,.385,.50,.635,.75,.885,1.0];d=np.full((S,S),9.);tone=np.zeros((S,S));tilt=np.zeros((S,S))
for a,b in zip(rows[:-1],rows[1:]):   # courses of two heights, blocks of many lengths
    c=[g.rand()*.2]
    while c[-1]<c[0]+1-.13:c.append(c[-1]+g.uniform(.13,.27))
    c[-1]=c[0]+1
    m=(y>=a)&(y<b)
    for u,v in zip(c[:-1],c[1:]):
        X=(x-u)%1;k=m&(X<v-u);e=np.minimum(np.minimum(X,v-u-X),np.minimum(y-a,b-y));d=np.where(k,e,d);tone=np.where(k,g.uniform(-1,1),tone);tilt=np.where(k,(X-(v-u)/2)*g.uniform(-1,1)+(y-(a+b)/2)*g.uniform(-1,1),tilt)
w=d+nz(5,.0011);f=np.clip((w-.0032)/.0045,0,1);f=f*f*(3-2*f);rock=nz(26,.5)+nz(9,.35)+nz(3,.22)
al=(.80+.055*tone+.030*rock+nz(1.2,.012))*f+(.66+nz(1.6,.02))*(1-f);al-=.10*np.exp(-((w-.006)/.004)**2)
save('ashlar','Cut stone blocks','Outside',al,gf(f*.75+rock*.10*f+tilt*1.2*f,.9,mode='wrap'),.86+0*x,2.4,['#cfc4b2','#b9ab95','#a39a8b','#d9cdb4','#8f8a84','#c2a58a','#9aa3a3','#6f6a66'],5)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
