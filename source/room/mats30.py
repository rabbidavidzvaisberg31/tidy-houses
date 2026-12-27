"""Two plain paints the boats use: sailcloth cream, and the navy blue of fenders and sail ties -> site/mats.json (kept if already there)"""
import json
p='site/mats.json';M=json.load(open(p))
for k,c,r in(('cream',[.80,.76,.68],.75),('mblue',[.05,.10,.20],.55)):M.setdefault(k,dict(c=c,r=r,m=0,fab=0,rep=1))
json.dump(M,open(p,'w'),separators=(',',':'))
