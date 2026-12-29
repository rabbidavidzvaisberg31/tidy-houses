"""Walls of cut turf for the far north farmhouse, own pictures: slanting blocks in courses with a flat strip between them, and flat strips only -> site/mats, finishes.json"""
exec('\n'.join(open('mats4.py').read().split('\n')[1:4]).split("M=json")[0]);from PIL import ImageDraw
NEW=['sodhb','sodst'];M=json.load(open('site/mats.json'));L=[f for f in json.load(open('site/finishes.json')) if f['id'] not in NEW];S=1024;y,x=np.mgrid[0:S,0:S]/S;g=np.random.RandomState(54)
def nz(s,k=1.,ax=(1,1)):a=gf(g.randn(S,S),(s*ax[0],s*ax[1]),mode='wrap');return a/a.std()*k
exec('\n'.join(l for i,l in enumerate(open('mats4.py').read().split('\n')) if 4<=i<=7))
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));C=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
E1,E2,E3,G1,G2,G3=C('#5b4732'),C('#7a6245'),C('#4a3a2b'),C('#737a3c'),C('#9c9550'),C('#5a6432')
wob=nz(30,.007)+nz(9,.003);wob2=nz(26,.007)+nz(8,.0032)
grain=nz(1.1,.05)+nz(3,.045)+nz(10,.05)
def tone(id_,seg):   # each block has its own earth
    r=np.random.RandomState(7+seg).rand(4096,3);k=r[id_%4096];return k
def paint(edge,idx,strip,seg):   # edge: 0 on a seam .. 1 in the middle of a block
    k=tone(idx,seg);a=k[...,0][...,None];b=k[...,1][...,None];earth=E1*(1-a)+E2*a;earth=earth*(1-.35*b)+E3*.35*b
    gr=G1*(1-b)+G2*b;tuft=nz(5,.16)+nz(1.6,.10)
    e=1-sm((edge-.10+tuft*.75)/.30)            # grass grows out of the seams
    moss=sm((nz(38,.5)+nz(12,.22)-.42)*1.6)*.55  # and in patches over the blocks
    e=np.clip(e+moss,0,1);dark=np.exp(-(edge/.045)**2)
    col=earth*(1-e[...,None]*.86)+gr*e[...,None]*.86;col=col*(1+grain[...,None]*1.3);col=col*(1-.62*dark[...,None])
    if strip is not None:s=strip[...,None];gg=G3*.5+G1*.5;col=col*(1-s*.75)+(gg*(1+grain[...,None]*1.6))*s*.75
    ht=sm(edge/.36)*.9+nz(2,.05)+nz(6,.07)+.16*e;return np.clip(col,0,1),ht
# slanting blocks: four courses in the picture, turned the other way in every second one
n=4;m=6;v=(y+wob)*n;c=np.floor(v).astype(int)%n;f=v-np.floor(v);sg=np.where(c%2==0,1.,-1.);st=.15;q=np.clip((f-st)/(1-st),0,1)
u=(x+wob2)*m+sg*q*1.02+np.array([0,.37,.11,.58])[c];i=np.floor(u).astype(int)%m;w=u-np.floor(u)
edge=np.minimum(np.minimum(w,1-w)*1.55,np.minimum(q,1-q)*1.25+.02);strip=sm((st*1.05-f)/.05)+sm((f-(1-.02))/.02)*.6;strip=np.clip(strip,0,1)
edge=np.where(f<st,np.minimum(f,st-f)*3.2+.10,edge);col,ht=paint(edge,c*31+i*7+3,strip,1)
save('sodhb','Turf blocks, slanted','Outside',col,gf(ht,1.0,mode='wrap'),.93+0*x,1.35,[],10,ks=.12,fab=.25)
# flat strips laid like planks
n=9;v=(y+wob)*n;c=np.floor(v).astype(int)%n;f=v-np.floor(v);u=(x+wob2)*2+np.random.RandomState(3).rand(n)[c];i=np.floor(u).astype(int)%2;w=u-np.floor(u)
edge=np.minimum(np.minimum(f,1-f)*1.1,np.minimum(w,1-w)*5);col,ht=paint(edge,c*17+i*5+1,None,2)
save('sodst','Turf in flat strips','Outside',col,gf(ht,1.0,mode='wrap'),.93+0*x,1.35,[],10,ks=.12,fab=.25)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
