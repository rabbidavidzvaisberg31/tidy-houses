"""Thatch, for the windmill's cap and the cottage: combed reed, own design -> site/mats, finishes.json"""
import json
if any(f['id']=='thatch' for f in json.load(open('site/finishes.json'))):raise SystemExit('there already')
_s=open('mats22.py').read().split('\n');exec('\n'.join(_s[1:5]).replace("'linfo','slatv','clink','flagt','briar'","'thatch'").replace('1927','52').replace('RandomState(27)','RandomState(52)'))
big=nz(1.,1.,(70,50));wv=x+nz(1.,.0022,(60,26));st=nz(1.,1.,(26,1.0));s2=nz(1.,1.,(60,2.2));s3=nz(1.,1.,(9,1.1));sm=nz(1.,1.,(5,3))
nr=6;jg=nz(1.,.055,(1,5))[:1]+nz(1.,.035,(1,1.6))[:1];ph=(y*nr+jg)%1   # soft courses: the butts of one lift of reed lie over the next
edge=np.exp(-((1-ph)/.10));A=np.array([.56,.455,.315])*(1+.10*st+.075*s2+.07*s3+.04*sm+.06*big-.24*np.exp(-ph/.09)+.06*edge)[...,None]
g_=np.clip((nz(1.,1.,(80,80))-.7)/1.6,0,1)[...,None]*.35;A=A*(1-g_)+np.array([.47,.45,.36])*g_
save('thatch','Thatched reed','Outside',np.clip(A,0,1),gf(st*.75+s2*.5+s3*.45+ph*1.5,.7,mode='wrap'),.92+.02*st,1.7,['#ffffff','#d9cdb8','#b9ae9c','#e8cf9a'],2.2,ks=.15)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
