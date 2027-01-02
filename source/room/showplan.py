"""How the showroom is arranged: which house stands where, the hanging signs, and the plan on the board by the door (site/mats/pic_shop_d.jpg). Used by street_base.py."""
import math
W=19.5;HT=6.2
# section: its sign, its pair of stand columns (0 left .. 3 right, seen from the door), front or back half, houses. The order here is the order of the house list:
# the regions of the world by the alphabet, each with a sign of its own, then the kinds of homes that belong to no region
SECT=[('Africa',2,0,['riad','swah','cairo','oasis','djen','gonda','lagos']),
 ('Asia',1,0,['kyoto','tokyo','hanok','beij','singa','thai','havel','himal','tashk','hanoi','hoop']),
 ('Europe: cities',1,1,['andal','nasr','venez','dutch','cresc','paris','barca','vien','glas','bauh','cargo','sovi']),
 ('Europe: country',0,0,['villa','cotta','chalet','bavar','mill','dacha','torf','svalb','scot','castle','chato','bohem']),
 ('Latin America',3,1,['finca','palaf','pueb','haban','baire','haiti']),
 ('Middle East',2,0,['jer','jord','sanaa','levan','telav','persi','gyre']),
 ('North America: cities',2,1,['brown','sanfr','shot','montr','factory','pent']),
 ('North America: country',3,0,['vic','craft','prair','greek','farmh','neocl','neco','cape','colon','ranch','spanish','lodge']),
 ('Oceania',1,1,['queen','auck','sydn']),
 ('Cabins and camps',1,0,['treeh','wald','afram','tent']),
 ('Homes on wheels',0,1,['tiny','cabo','sheph','mobil','camper','van']),
 ('Modern and retro',0,1,['beach','calco','deco','eigh','splt']),
 ('One of a kind',2,1,['stak','onda','dome','earth','bunkr','lhouse','school','octa']),
 ('Community goods',3,1,['prk','grdn','club','libr','recre','marin'])]
BOATS=['hbot','yach','sailb']
XS=((-12.5,-16.9),(-3.7,-8.1),(3.7,8.1),(12.5,16.9));DZ=3.7;GAP=.9;Z0=-5.2;ROWS=lambda L:math.ceil(len(L)/2)
def stack(half,c,z):   # where the sections of one pair of columns begin, one behind the other; and the row behind the last of them
    o={}
    for n,k,b,L in SECT:
        if (k,b)==(c,half):o[n]=z;z-=DZ*ROWS(L)+GAP
    return o,z+GAP
ZS={};e0=[stack(0,c,Z0) for c in range(4)];[ZS.update(o) for o,_ in e0]
ZL=min(z for _,z in e0)+DZ-1.2   # the lounge begins behind the front half
LD=10.4;Z1=ZL-LD-1.6;PL_=(10.9,W-.2,ZL-16.4,ZL-1.6)   # the pool: x from, to, z back, front
e1=[stack(1,c,PL_[2]-2.6 if c==3 else Z1) for c in range(4)];[ZS.update(o) for o,_ in e1]
D=-(min(z for _,z in e1)+DZ)+3.4;assert D<84.5,D   # the level ground ends 86 m behind the door
def stands():
    for n,c,b,L in SECT:
        for i,h in enumerate(L):yield h,XS[c][i%2],ZS[n]-DZ*(i//2)
def signs():   # text, x, z
    return [(n,sum(XS[c])/2,ZS[n]+1.55) for n,c,b,L in SECT]+[('On the water',(PL_[0]+PL_[1])/2,PL_[3]+.3),('Coffee bar',-14.7,ZL-1.9)]
ROW=64   # each sign is a strip 1024 x 64 in the picture; the plan fills the square below
def paint(path):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1024,2048),(24,26,28));d=ImageDraw.Draw(im);F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',s);S=signs();assert len(S)*ROW<=1024
    for i,(t,_,_) in enumerate(S):
        f=F(50);w=d.textlength(t,font=f)
        d.text((512-w/2,i*ROW+6),t,font=f,fill=(250,244,232))
    y0=1024;d.rectangle((0,y0,1024,2048),fill=(246,241,230));ink=(36,33,30);k=min(590/(2*W),900/D);X=lambda x:36+(x+W)*k;Y=lambda z:y0+960+z*k   # the door at the bottom
    f=F(44);t='Showroom';d.text((662,y0+44),t,font=f,fill=ink)
    d.rectangle((X(-W),Y(-D),X(W),Y(0)),outline=ink,width=5);d.rectangle((X(-1.4),Y(0)-6,X(1.4),Y(0)+6),fill=(246,241,230))
    PAL=[(196,92,62),(58,110,140),(150,110,60),(94,128,84),(122,84,120),(204,150,60),(88,92,104),(108,150,90),(96,140,158),(176,72,110),(70,128,120),(150,120,150),(120,96,70),(176,120,70)];leg=[]
    for i,(n,c_,b,L) in enumerate(SECT):
        nr=ROWS(L);xs=XS[c_];a,c=min(xs)-1.5,max(xs)+1.5;zf=ZS[n]+1.5;zb=ZS[n]-DZ*(nr-1)-1.5;d.rounded_rectangle((X(a),Y(zb),X(c),Y(zf)),8,fill=PAL[i]);s=str(i+1);f=F(40);w=d.textlength(s,font=f);d.text(((X(a)+X(c))/2-w/2,(Y(zf)+Y(zb))/2-24),s,font=f,fill='white');leg.append((PAL[i],s,n))
    a,c,zb,zf=PL_;d.rounded_rectangle((X(a),Y(zb),X(c),Y(zf)),8,fill=(70,150,175));d.text(((X(a)+X(c))/2-20,(Y(zf)+Y(zb))/2-24),str(len(SECT)+1),font=F(36),fill='white');leg.append(((70,150,175),str(len(SECT)+1),'On the water'))
    d.rounded_rectangle((X(-17.5),Y(ZL-LD+.8),X(-11.8),Y(ZL-2.6)),8,fill=(92,60,44));d.text((X(-14.65)-11,(Y(ZL-LD+.8)+Y(ZL-2.6))/2-24),str(len(SECT)+2),font=F(36),fill='white');leg.append(((92,60,44),str(len(SECT)+2),'Coffee bar'))
    f=F(30)
    for i,(c,s,n) in enumerate(leg):
        y=y0+120+i*55;d.rounded_rectangle((662,y,712,y+44),8,fill=c);g=F(28);w=d.textlength(s,font=g);d.text((687-w/2,y+7),s,font=g,fill='white')
        d.text((726,y+8),n,font=F(24),fill=ink)
    d.ellipse((X(-2.6)-10,Y(-1.5)-10,X(-2.6)+10,Y(-1.5)+10),fill=(200,40,40));d.text((X(-2.6)+22,Y(-1.5)-16),'You are here',font=F(26),fill=(200,40,40))
    im.save(path,quality=90);return im
if __name__=='__main__':
    print('D',round(D,2),'ZL',ZL,'Z1',Z1,'pool',PL_);import sys;paint(sys.argv[1])
