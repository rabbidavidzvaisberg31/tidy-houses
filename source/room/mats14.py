"""For the postmodern house of 1986, own designs: glass block, a tile grid with candy squares, paper of loose shapes, a speckled counter, dash carpet, two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['gblok','tgrid','wconf','lamin','dashc']");exec(src);g=np.random.RandomState(86)
from PIL import Image,ImageDraw
exec(open('mats12.py').read().split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0].join(["pi=np.pi;",""]));R=np.random.RandomState(9);exec('def picz'+open('mats12.py').read().split('def picz')[1].split('# ---------- rugs')[0])
CC=['#e9786a','#2a8c8c','#f0c24a','#4a62c0','#b9a2dc','#f2a6ae','#8fd0b6','#2f3034']
def shape(D,k,x_,y_,s,a,c,Z,w=None,wrap=1):   # one loose shape, repeated over the tile's edges
    ca,sa=np.cos(a),np.sin(a);tr=lambda P,ox,oy:[((x_+ox+(p*ca-q*sa)*s)*Z,(y_+oy+(p*sa+q*ca)*s)*Z) for p,q in P];w=max(1,int((w or s*.16)*Z))
    for ox in((-1,0,1) if wrap else (0,)):
        for oy in((-1,0,1) if wrap else (0,)):
            if k=='tri':D.polygon(tr([(-.5,.4),(.5,.4),(0,-.5)],ox,oy),fill=c)
            elif k=='zig':D.line(tr([(-1+.33*i,(.22 if i%2 else -.22)) for i in range(7)],ox,oy),fill=c,width=w,joint='curve')
            elif k=='half':D.polygon(tr([(.5*np.cos(t),.5*np.sin(t)) for t in np.linspace(0,pi,30)],ox,oy),fill=c)
            elif k=='bar':D.polygon(tr([(-.6,-.10),(.6,-.10),(.6,.10),(-.6,.10)],ox,oy),fill=c)
            elif k=='dot':D.ellipse([(x_+ox-s*.3)*Z,(y_+oy-s*.3)*Z,(x_+ox+s*.3)*Z,(y_+oy+s*.3)*Z],fill=c)
            elif k=='ring':D.line(tr([(.4*np.cos(t),.4*np.sin(t)) for t in np.linspace(0,2*pi,40)],ox,oy),fill=c,width=w,joint='curve')
            elif k=='grid':[D.polygon(tr([(i*.25-.5,j*.25-.5),(i*.25-.25,j*.25-.5),(i*.25-.25,j*.25-.25),(i*.25-.5,j*.25-.25)],ox,oy),fill=c) for i in range(4) for j in range(4) if (i+j)%2]
def scatter(D,n,s0,s1,gap,ks,cs,Z,box=None):   # shapes set down one by one wherever there is room
    P=[];t=0
    while len(P)<n and t<40000:
        t+=1;s=s0+(s1-s0)*R.rand();p=R.rand(2)
        if box:p=np.array([box[0]+p[0]*(box[2]-box[0]),box[1]+p[1]*(box[3]-box[1])])
        ok=True
        for q,r in P:
            d=np.abs(p-q);d=np.minimum(d,1-d) if not box else d
            if np.hypot(*d)<(s+r)*.62+gap:ok=False;break
        if ok:P.append((p,s))
    for i,(p,s) in enumerate(P):shape(D,ks[i%len(ks)],p[0],p[1],s,R.rand()*2*pi,hx(cs[R.randint(len(cs))]),Z,wrap=not box)
# ---------- glass block: thick panes with a soft wave, pale joints
n=5;u,v=(x*n)%1,(y*n)%1;e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));k=np.floor(x*n)+7*np.floor(y*n);wv=np.sin((u*2.2+.35*np.sin(v*7+k))*2*pi)*.5+np.sin((v*1.7+.3*np.sin(u*6+k*2))*2*pi)*.5;j=e<.030;br=np.clip((e-.03)/.05,0,1)
base=np.stack([.70+.10*wv,.86+.07*wv,.86+.07*wv],-1)*(.80+.20*br)[...,None];rim=np.exp(-((e-.075)/.018)**2)[...,None]*.16;A=np.where(j[...,None],np.array([.93,.93,.91]),np.clip(base+rim,0,1))*grain()
save('gblok','Glass block','Tile',A,gf(np.where(j,.2,br*.8+.10*wv),1.1,mode='wrap'),np.where(j,.85,.10),1.0,['#ffffff','#f6cfd2','#cfe3f6','#f6e6bd'],4)
# ---------- white tile with dark joints, a colored square here and there
im,D=new((36,37,40));n=8;cs=dict([((1,1),0),((5,2),1),((2,6),2),((6,5),4),((3,3),6),((7,7),5),((0,4),3)])
for i in range(n):
    for q in range(n):c=hx(CC[cs[(i,q)]]) if (i,q) in cs else tuple(int(246-5*g.rand()) for _ in range(3));D.rectangle([(i/n+.0045)*Z,(q/n+.0045)*Z,((i+1)/n-.0045)*Z,((q+1)/n-.0045)*Z],fill=c)
u,v=(x*n)%1,(y*n)%1;e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));save('tgrid','White grid with candy squares','Tile',arr(im)*grain(),gf(np.clip(e/.05,0,1),.8,mode='wrap'),np.where(e<.036,.8,.10),1.0,None,4)
# ---------- wallpaper of loose shapes
im,D=new(hx('#f6f1ea'));scatter(D,46,.055,.115,.016,['tri','zig','half','ring','bar','dot','grid','zig'],['#e9786a','#2a8c8c','#f0c24a','#b9a2dc','#f2a6ae','#8fd0b6','#6f86d0','#3a3a40'],Z)
save('wconf','Loose shapes','Wallpaper',arr(im)*grain(),gf(0*x,1),.88+0*x,1.1,None,3)
# ---------- counter with small flecks
im,D=new((250,250,248));scatter(D,420,.010,.026,.002,['tri','bar','dot','bar'],CC,Z)
save('lamin','Speckled counter','Stone',arr(im),gf(0*x,1),.22+0*x,.8,['#ffffff','#f6cfd2','#cdeee0','#f8e6b0','#d9ccf2'],3)
# ---------- carpet woven with short dashes, in a color you choose
im,D=new((205,205,205));scatter(D,260,.022,.034,.006,['bar'],['#ffffff','#8a8a8a','#ffffff','#6f6f6f'],Z);t=arr(im).mean(-1)
save('dashc','Dash carpet','Carpet',np.clip(t*(1+nz(.9,.05)+nz(2.5,.03)),0,1),gf(g.rand(S,S),.9,mode='wrap')*3,.96+0*x,1.4,['#d98a90','#4f8f8f','#8f7fb8','#c9a24a','#6f7fae','#5a5a62','#c9c2b8'],3,fab=1)
# ---------- rugs
def rug(bg,A_=1.5):im=Image.new('RGB',(int(1600*A_),1600),hx(bg));return im,ImageDraw.Draw(im)
im,D=rug('#f3ede2');H=1600;A_=1.5;rc=lambda a,b,c,d,f:D.rectangle([a*H,b*H,c*H,d*H],fill=hx(f))
rc(0,0,.52,.44,'#f2a6ae');rc(.52,0,A_,.30,'#8fd0b6');rc(1.10,.30,A_,1,'#b9a2dc');rc(0,.72,.70,1,'#f0c24a')
for i in range(12):
    for q in range(3):
        if (i+q)%2:rc(.70+.0333*i,.90+.0333*q,.7333+.0333*i,.9333+.0333*q,'#2f3034')
D.pieslice([.28*H,.20*H,.96*H,.88*H],180,360,fill=hx('#2a8c8c'));D.pieslice([.44*H,.36*H,.80*H,.72*H],180,360,fill=hx('#f3ede2'));D.ellipse([.98*H,.40*H,1.32*H,.74*H],fill=hx('#e9786a'));D.ellipse([1.08*H,.50*H,1.22*H,.64*H],fill=hx('#f3ede2'));D.polygon([(.06*H,.66*H),(.30*H,.66*H),(.18*H,.40*H)],fill=hx('#4a62c0'))
D.line([((.60+.07*i)*H,(.13+(.045 if i%2 else -.045))*H) for i in range(12)],fill=hx('#2f3034'),width=int(.022*H),joint='curve')
for i in range(5):rc(1.18+.05*i,.80,1.205+.05*i,.94,'#2f3034')
for i in range(4):
    for q in range(3):D.ellipse([(.08+.07*i-.013)*H,(.10+.07*q-.013)*H,(.08+.07*i+.013)*H,(.10+.07*q+.013)*H],fill=hx('#f3ede2'))
D.rectangle([0,0,A_*H-1,H-1],outline=hx('#2f3034'),width=int(.018*H));picz('rugcf',im,1152,768)
im,D=rug('#2f3034',1.);H=1600;c=.5
for i,q in enumerate(('#e9786a','#8fd0b6','#f0c24a','#b9a2dc','#2a8c8c','#f2a6ae')):D.pieslice([.03*H,.03*H,.97*H,.97*H],i*60,i*60+60,fill=hx(q))
for r,q in((.33,'#2f3034'),(.315,'#f3ede2')):D.ellipse([(c-r)*H,(c-r)*H,(c+r)*H,(c+r)*H],fill=hx(q))
for i in range(16):
    for q in range(16):
        a,b=.5+(i-7.5)*.04,.5+(q-7.5)*.04
        if (i+q)%2 and np.hypot(a-.5,b-.5)<.285:D.rectangle([(a-.02)*H,(b-.02)*H,(a+.02)*H,(b+.02)*H],fill=hx('#2f3034'))
D.ellipse([.36*H,.36*H,.64*H,.64*H],fill=hx('#f0c24a'));D.pieslice([.40*H,.40*H,.60*H,.60*H],20,200,fill=hx('#e9786a'))
picz('rugpz',im,768,768)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
