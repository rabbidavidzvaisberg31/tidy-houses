"""For the tent, own designs: canvas in sewn widths, and a gathered cotton lining -> site/mats, finishes.json"""
_v6=open('mats26.py').read().split('\n');i_=[k for k,l in enumerate(_v6) if l.startswith('# ---------- silk')][0];exec('\n'.join(_v6[1:i_]).replace("'silkp','rostr','ballo','cabsq','ciment','parst'","'tcanv','tfold'"))
R=np.random.RandomState(78);from scipy.ndimage import zoom
W3=lambda a:np.repeat(a[...,None],3,2)
# ---------- canvas: a coarse weave, two widths sewn together with a flat seam and two rows of stitches, soft slack between
k=200;wv=.5*np.sin(x*2*pi*k)*np.cos(y*pi*k*1.0)+.5*np.sin(y*2*pi*k);slub=nz(1.,1.,(1.2,40))+nz(1.,1.,(40,1.2));cl=nz(1.,1.,(60,60));u=(x*2)%1;d=np.abs(u-.5)/2   # half a meter from seam to seam
seam=np.clip(1-np.clip(d-.0085,0,1)/.0015,0,1);st=(np.abs(d-.0062)<.0011)*(((y*150)%1)<.62);sl=np.cos(u*2*pi)*.5+.5   # slack: the cloth sags away from the seam
A=np.array([.915,.895,.845])*(1+.016*wv+.018*slub+.022*cl)[...,None];A=A*(1-.07*seam)[...,None];A=A*(1-.16*st)[...,None];A=A*(1-.05*np.exp(-((d-.011)/.003)**2))[...,None]
save('tcanv','Tent canvas','Walls',np.clip(A,0,1),wv*.10+slub*.05+seam*1.3-st*.5+gf(cl,20,mode='wrap')*1.2,np.clip(.90+.02*cl,0,1),1.0,['#ffffff','#f2e6cc','#dccba2','#c3b48c','#a9a883','#8c9070','#6f7a68','#8b9aa6','#b98a68','#a8604a','#5b6470','#3f4238'],.8,ks=.2)
# ---------- lining: thin cotton gathered into soft upright folds
f=0*x
for n,a,p in((7,.5,.3),(11,.35,1.9),(17,.22,4.1),(26,.12,.7)):f=f+a*np.sin(2*pi*(n*x+.0)+p+.55*np.sin(2*pi*y+n))
wv=np.sin(x*2*pi*300)*np.sin(y*2*pi*300);A=np.array([.955,.945,.915])*(1+.075*gf(f,3,mode='wrap')+.008*wv)[...,None]
save('tfold','Gathered cotton lining','Walls',np.clip(A,0,1),gf(f,4,mode='wrap')*9+wv*.05,np.clip(.92+0*x,0,1),1.2,['#ffffff','#f6e8d2','#ead2c6','#dde4da','#d6e0e8','#e3cf9f','#c9b7a0','#b7674f','#7d8b74','#55697f'],1.6,ks=.2)
print(len(L));json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
