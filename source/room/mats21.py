"""For the house of shipping containers, own designs: painted corrugated steel, pressed strand board, birch plywood sheets, old painted planks of every color, checker plate; two rugs -> site/mats, finishes.json"""
src=open('mats4.py').read().split('n=8;f=(y*n)%1')[0].replace("NEW=['clap','fscale','shakes','rslate','rtile','wdamask','wvine','wregal','stucco']","NEW=['corrug','strand','plyb','reclw','chkpl']");exec(src);g=np.random.RandomState(2012)
from PIL import Image,ImageDraw,ImageFilter
_m=open('mats12.py').read();exec("pi=np.pi;"+_m.split("pi=np.pi;")[1].split("# ---------- laurel stripes")[0]);exec('def picz'+_m.split('def picz')[1].split('# ---------- rugs')[0]);R=np.random.RandomState(12)
import json as _j;_K=_j.load(open('site/mats.json'))
# ---------- corrugated steel: flat ridges and flat valleys with slanted sides, a little dust and a few scratches
n=6;u=(x*n)%1;s=.12;h=np.clip((u-.22)/s,0,1)-np.clip((u-.66)/s,0,1);d_=nz(2,1.,(60,3));al=.90-.13*np.exp(-((u-.22)/.035)**2)-.16*np.exp(-((u-.78)/.035)**2)-.05*(1-h)+.022*d_+.018*nz(1,1.,(40,40))+nz(1.2,.006);sc=nz(1.,1.,(2,26))>3.05;al=np.where(sc,al*.86,al)
save('corrug','Corrugated steel','Outside',np.clip(al,0,1),gf(h*4.2,1.6,mode='wrap'),.46+.06*nz(1,1.,(30,30)),1.62,['#d9562f','#1f7f86','#e0a52c','#3a5f94','#7d9a4a','#f1efe8','#5a5f63','#a83a30','#d98aa0','#2c3036'],2.3,ks=.5)
# ---------- strand board: flat chips of wood pressed every which way
Zq=al.shape[0];im=Image.new('RGB',(Zq,Zq),(196,156,104));D=ImageDraw.Draw(im);hm=Image.new('L',(Zq,Zq),90);Dh=ImageDraw.Draw(hm)
for i in range(5200):
    X,Y=R.uniform(0,Zq,2);a=R.uniform(0,pi);l,w=R.uniform(.022,.060)*Zq,R.uniform(.004,.013)*Zq;c,s_=np.cos(a),np.sin(a);t=R.uniform(-1,1);k=(int(199+34*t),int(158+34*t),int(103+30*t+R.uniform(-6,6)));q=[(l*(1+R.uniform(-.2,.2)),w),(l,-w*R.uniform(.6,1.2)),(-l*(1+R.uniform(-.2,.2)),-w),(-l,w*R.uniform(.6,1.2))];H_=int(R.uniform(60,190))
    for ox in(-Zq,0,Zq):
        for oy in(-Zq,0,Zq):
            if -90<X+ox<Zq+90 and -90<Y+oy<Zq+90:P=[(X+ox+u_*c-v_*s_,Y+oy+u_*s_+v_*c) for u_,v_ in q];D.polygon(P,fill=k,outline=tuple(int(v*.88) for v in k));Dh.polygon(P,fill=H_)
A=np.asarray(im,float)/255*(1+nz(1.,.03,(3,3))[...,None]);save('strand','Strand board','Wood',np.clip(A,0,1),gf(np.asarray(hm,float)/255.*1.2,1.,mode='wrap'),.62+nz(4,.04),1.25,None,1.0,ks=.3)
# ---------- birch plywood: two big sheets across, pale grain that wanders, a dark line and small screws at the joints
Y2=y*1.;w1=.010*np.sin(2*pi*(y*2+.6*np.sin(2*pi*x)))+.006*np.sin(2*pi*(y*5+x*2));fx=(x*2)%1;sh=np.floor(x*2);gr=np.sin(2*pi*((x*2+w1*3+sh*.37)*9))*.5+.5;fine=nz(1.,1.,(26,1.2));al=.0+gr**3*.035;jn=np.minimum(fx,1-fx)<.0045;jy=np.minimum(y,1-y)<.0026
A=np.array([.86,.745,.575])[None,None]*(1-al[...,None]*np.array([1,1.25,1.6])+.020*fine[...,None]+(.018*np.where(sh==0,1,-1))[...,None]);sr=np.zeros_like(x)>1
for cx in(.018,.482,.518,.982):
    for k in range(6):sr|=((x-cx)**2+(y-(k+.5)/6)**2)<.0036**2
dk=jn|jy;A=np.where(dk[...,None],A*.42,A);A=np.where(sr[...,None],.40,A);save('plyb','Birch plywood sheets','Wood',np.clip(A,0,1),gf(np.where(dk,-1.6,0.)+np.where(sr,-.7,0.)+fine*.05,.8,mode='wrap'),np.where(sr,.35,.55)+nz(4,.03),2.44,['#ffffff','#e9d3b4','#c9a27a','#f3ece0'],1.1,ks=.35)
# ---------- old boards with what is left of their paint
nb=9;row=np.floor(y*nb).astype(int);fy=(y*nb)%1;off=R.rand(nb);PAL=[(.36,.52,.53),(.80,.76,.66),(.55,.40,.28),(.70,.33,.22),(.45,.34,.26),(.82,.66,.32),(.62,.50,.38),(.34,.42,.50),(.88,.85,.78),(.50,.56,.42),(.40,.29,.21)];ends=[np.sort((off[r]+np.array([0,.42+.16*R.rand()]))%1) for r in range(nb)]
A=np.zeros(x.shape+(3,));jn=np.minimum(fy,1-fy)<.018;ro_=np.zeros_like(x)
wood=np.array([.60,.46,.33]);gra=nz(1.,1.,(.8,34));wear=nz(1.,1.,(5,60))*.7+nz(1.,1.,(2,14))*.5
last=-1
for r in range(nb):
    m0=row==r;e=ends[r];seg=((x>=e[0])&(x<e[1]))
    for k,mm in enumerate((m0&seg,m0&~seg)):
        i=R.randint(len(PAL))
        while i==last:i=R.randint(len(PAL))
        last=i;c=np.array(PAL[i]);bare=(wear>R.uniform(.35,1.5))[...,None];v=np.where(bare,wood*R.uniform(.75,1.05),c);A=np.where(mm[...,None],v,A)
    for q in e:jn=jn|(m0&(np.abs(((x-q+.5)%1)-.5)<.0022))
nl=np.zeros_like(x)>1
for r in range(nb):
    for q in ends[r]:
        for s_ in(-.012,.012):
            for t_ in(.27,.73):nl|=((((x-q-s_+.5)%1)-.5)**2+(y-(r+t_)/nb)**2)<.0021**2
A=A*(1+.075*gra[...,None]+nz(1.2,.015)[...,None]);A=np.where(jn[...,None],.10,A);A=np.where(nl[...,None],.16,A);save('reclw','Old painted boards','Wood',np.clip(A,0,1),gf(np.where(jn,-2.2,0.)+gra*.10+np.where(nl,-.6,0),.8,mode='wrap'),.72+nz(3,.05),1.45,None,1.2,ks=.25)
# ---------- plain pale grain for small boards and crates, to be colored; not offered as a finish
w1=.05*np.sin(2*pi*x)+.02*np.sin(2*pi*(2*x+.3))+.5*nz(1.,.02,(3,40));gr=np.sin(2*pi*(y*17+w1*6))*.5+.5;f1=nz(1.,1.,(.7,40));al=.955-.075*gr**2.5+.022*f1+.012*nz(1.,1.,(30,60));save('grainw','-','Wood',np.clip(al,0,1),gf(f1*.10-gr*.12,.7,mode='wrap'),.66+.03*f1,1.0,None,1.0,ks=.3);L.pop();M['grainw']['fin']=0
# ---------- checker plate: raised bars in pairs, turned by turns
n=14;cx,cy_=np.floor(x*n).astype(int),np.floor(y*n).astype(int);fx,fy=(x*n)%1-.5,(y*n)%1-.5;K=(cx+cy_)%2;p=np.where(K==0,(fx+fy),(fx-fy))*.7071;q=np.where(K==0,(fx-fy),(fx+fy))*.7071;bar=np.clip(1.25-np.sqrt((p/.40)**2+(q/.095)**2),0,1);bar=np.clip(bar*3,0,1);al=.70+.16*bar+.035*nz(1.,1.,(30,2))+nz(1,.012);save('chkpl','Steel checker plate','Outside',np.clip(al,0,1),gf(bar*2.2,1.,mode='wrap'),.38-.12*bar+.05*nz(1.,1.,(20,20)),.62,['#aeb2b4','#6a6e71','#3a3d40','#c9b27a'],1.8,ks=.8)
# ---------- rugs
def rug(c):
    im=Image.new('RGB',(2400,1600),hx(c));return im,ImageDraw.Draw(im)
# old jeans: patches of every blue, sewn with light thread, a few pockets
im,D=rug('#33496a');BL=['#2b3d5c','#3f5a80','#58779c','#7f9bb8','#a9bfd2','#22304a','#4b688f','#c6d3dd'];cw,ch=200,200
for i in range(12):
    for j in range(8):
        c=BL[R.randint(len(BL))];X,Y=i*cw,j*ch;D.rectangle([X,Y,X+cw,Y+ch],fill=hx(c))
        if (i*5+j*3)%11==0:D.polygon([(X+34,Y+30),(X+166,Y+30),(X+166,Y+140),(X+100,Y+172),(X+34,Y+140)],fill=hx(BL[(i+j)%len(BL)]),outline=hx('#d9a24a'));[D.line([(X+40+o,Y+60),(X+100,Y+86),(X+160-o,Y+60)],fill=hx('#d9a24a'),width=3) for o in(0,8)]
for i in range(13):
    for k in range(0,1600,22):[D.line([(i*cw+o,k),(i*cw+o,k+13)],fill=hx('#e6d3a8'),width=3) for o in(-9,9)]
for j in range(9):
    for k in range(0,2400,22):[D.line([(k,j*ch+o),(k+13,j*ch+o)],fill=hx('#e6d3a8'),width=3) for o in(-9,9)]
D.rectangle([0,0,2399,1599],outline=hx('#22304a'),width=26);A=np.asarray(im,float);tw=((np.add.outer(np.arange(1600),np.arange(2400))//3)%2*2-1)*4.;im=Image.fromarray(np.clip(A+tw[...,None]+R.normal(0,5,A.shape[:2])[...,None],0,255).astype('u1'));picz('rugdn',im,1152,768)
# rag rug: narrow uneven stripes woven from worn-out shirts
im,D=rug('#d8cdb8');PL_=['#c8553d','#e0a03a','#2f7f86','#d8cdb8','#7a9a5a','#3a5f94','#efe6d3','#b8607a','#5a5f63','#e6c27a','#8f3f2a','#9fc2c2'];X=0;last=0
while X<2400:
    i=R.randint(len(PL_));i=i if i!=last else (i+1)%len(PL_);last=i;w=int(R.uniform(14,52));c=hx(PL_[i])
    for yy in range(0,1600,20):k=1+R.uniform(-.14,.12);D.rectangle([X,yy,X+w,yy+20],fill=tuple(int(min(255,v*k)) for v in c))
    X+=w
A=np.asarray(im,float);wv=np.sin(np.arange(1600)/20*2*pi)*7;im=Image.fromarray(np.clip(A+wv[:,None,None]+R.normal(0,6,A.shape[:2])[...,None],0,255).astype('u1'));picz('rugrg',im,1152,768)
print(len(L))
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'))
