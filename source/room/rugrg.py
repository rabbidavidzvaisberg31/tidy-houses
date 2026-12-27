"""Which color is a rug mostly? Writes it into site/mats.json ("rg": lightness, a, b in Oklab), so that a newly picked color can take its place. Rugs in black, white and gray have none: python3 rugrg.py"""
import json,glob,numpy as np;from PIL import Image
M1=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]);M2=np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
lab=lambda c:np.cbrt(np.maximum(c,0)@M1.T)@M2.T;rgb=lambda q:np.clip((q@np.linalg.inv(M2).T)**3@np.linalg.inv(M1).T,0,1)
def tex(t):
    f=glob.glob(f'site/mats/{t}_d.jpg')+glob.glob(f'site/fin/{t}_d.jpg');return (np.asarray(Image.open(f[0]).convert('RGB').resize((160,160),Image.BOX),float)/255)**2.2 if f else None
def main(t):   # the color that covers most of it, black outlines aside; shades of one hue count together
    q=lab(tex(t).reshape(-1,3));c=np.hypot(q[:,1],q[:,2]);q=q[~((q[:,0]<.30)&(c<.035))];c=np.hypot(q[:,1],q[:,2]);best=(0,None)
    if len(q)<2000:return None
    for z in q[np.random.default_rng(3).choice(len(q),160,replace=False)]:
        n=near(q,z)>.6
        if n.sum()>best[0]:best=(n.sum(),q[n].mean(0))
    return [round(float(v),4) for v in best[1]]
st=lambda a,b,x:(lambda e:e*e*(3-2*e))(np.clip((x-a)/(b-a),0,1))
def near(q,s):   # how much a color belongs to the one being changed: by hue, or for cream and gray by how alike they are
    c=np.hypot(q[...,1],q[...,2]);cs=float(np.hypot(s[1],s[2]))
    if cs<.07:return 1-st(.13,.30,np.sqrt((q[...,0]-s[0])**2+4*(q[...,1]-s[1])**2+4*(q[...,2]-s[2])**2))
    return (1-st(.45,.95,np.abs(np.angle(np.exp(1j*(np.arctan2(q[...,2],q[...,1])-np.arctan2(s[2],s[1])))))))*st(.25,.60,c/cs)
def new(q,s,t):   # the same sum as recolor() in rug.gdshaderinc
    w=near(q,s);cs,ct=np.hypot(*s[1:]),np.hypot(*t[1:]);d=t[0]-s[0];L=q[...,0]+d*w*((1-q[...,0])/(1-s[0]) if d>0 else q[...,0]/s[0]);ab=q[...,1:]
    if cs<.07:ab=ab+(np.array(t[1:])-np.array(s[1:]))*w[...,None]
    else:
        th=np.arctan2(t[2],t[1])-np.arctan2(s[2],s[1]);f=min(ct/cs,2.2);r=np.stack([ab[...,0]*np.cos(th)-ab[...,1]*np.sin(th),ab[...,0]*np.sin(th)+ab[...,1]*np.cos(th)],-1)*f;ab=ab+(r-ab)*w[...,None]
    return np.concatenate([L[...,None],ab*np.clip((1-L)/.14,0,1)[...,None]],-1)
if __name__=='__main__':
    M=json.load(open('site/mats.json'));C=json.load(open('site/catalog.json'));R={e['id'] for e in C if e['g']=='Rugs'};n=0
    for k,d in M.items():
        if k[:4]=='pic_' and any(x in R for x in(k[4:],k[4:]+'1')):
            d.pop('rg',None);g=main(d['t'])
            if g:d['rg']=g;n+=1
            else:print('no main color',k)
    json.dump(M,open('site/mats.json','w'),separators=(',',':'));print(n,'rugs')
