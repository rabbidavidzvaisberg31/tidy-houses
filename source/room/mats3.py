"""Outdoor finishes made from textures that are already there -> site/mats.json, site/finishes.json, site/fin"""
import json,numpy as np;from PIL import Image
M=json.load(open('site/mats.json'));L=[f for f in json.load(open('site/finishes.json')) if f['id'] not in('cedar','silverd','turf')]
def add(id,n,g,t,rep,c,after,flip=0,**k):
    M[id]=dict(t=t,rep=rep,fab=k.pop('fab',0),c=c,r=k.pop('r',1),m=0,fin=1,**k);a=np.asarray(Image.open(f'site/mats/{t}_d.jpg').convert('RGB').resize((256,256))).astype(float)/255;b=np.clip(a**2.2*np.array(c),0,1)**(1/2.2);im=Image.fromarray((b*255).astype('u1'));z=Image.open('site/fin/darkpl.jpg').size;im.resize(z).save(f'site/fin/{id}.jpg',quality=86);h='#%02x%02x%02x'%tuple(int(v*255) for v in b.mean((0,1)));i=max([j for j,f in enumerate(L) if f['id']==after]+[-1]);L.insert(i+1,dict(id=id,n=n,g=g,a=h))
add('cedar','Cedar decking','Wood','darkpl',2.2,[2.3,3.1,3.0],'darkpl',ks=.5)
add('silverd','Weathered decking','Wood','greywash' if M['greywash'].get('t')=='greywash' else M['greywash']['t'],1.6,[.72,.73,.74],'cedar',ks=.4)
add('turf','Lawn','Carpet','shag',.7,[.30,.62,.16],'shag',fab=.4,ks=.1)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
