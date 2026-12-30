"""How the showroom is arranged: which house stands where, the hanging signs, and the plan on the board by the door (site/mats/pic_shop_d.jpg). Used by street_base.py."""
import math
W=19.5;HT=6.2
# section: its sign, the two rows of stands it has (x), front or back half, houses
SECT=[('Classic American',(-3.7,-8.1),0,['vic','craft','prair','greek','farmh','neocl','neco','cape','colon','ranch','shot']),
 ('Modern and retro',(3.7,8.1),0,['beach','calco','bauh','deco','glas','eigh','seven','pomo','splt','cargo']),
 ('City homes',(-12.5,-16.9),0,['brown','sanfr','cresc','montr','venez','dutch','paris','barca','vien','factory','pent','sovi']),
 ('Around the world',(12.5,16.9),0,['villa','spanish','jer','riad','swah','kyoto','bavar','cotta','dacha','finca','palaf']),
 ('Castles and manors',(-3.7,-8.1),1,['castle','bohem','chato','tudor']),
 ('Small and on wheels',(3.7,8.1),1,['tiny','wald','cabo','sheph','mobil','camper','van','tent']),
 ('One of a kind',(-12.5,-16.9),1,['treeh','bunkr','octa','mill','school','lhouse']),
 ('Avant-garde',(-12.5,-16.9),4,['onda','dome','earth']),
 ('Snow country',(-3.7,-8.1),3,['lodge','chalet','himal','afram','torf','svalb']),
 ('Community goods',(12.5,16.9),2,['prk','grdn','club','libr','recre'])]
BOATS=['hbot','yach','sailb']
DZ=4.3;Z0=-5.2;NF=max(math.ceil(len(s[3])/2) for s in SECT if s[2]==0);ZL=Z0-DZ*(NF-1)-1.2   # the lounge begins behind the front half
LD=10.4;Z1=ZL-LD-1.6;NB=max(math.ceil(len(s[3])/2) for s in SECT if s[2]==1);PL_=(10.9,W-.2,ZL-16.4,ZL-1.6)   # the pool: x from, to, z back, front
CG=[s for s in SECT if s[2]==2][0]
Z2=PL_[2]-2.6;Z3=Z1-DZ*(math.ceil(len([s for s in SECT if s[0]=='Castles and manors'][0][3])/2)-1)-5.2   # a second section behind the castles
D=-min(Z1-DZ*(NB-1),Z3-DZ*(max(math.ceil(len(s[3])/2) for s in SECT if s[2]==3)-1),Z2-DZ*(math.ceil(len(CG[3])/2)-1))+3.4
Z4=Z1-DZ*(math.ceil(len([s for s in SECT if s[0]=='One of a kind'][0][3])/2)-1)-5.2   # and one behind those
ZS=(Z0,Z1,Z2,Z3,Z4);assert Z4-DZ*(math.ceil(len([s for s in SECT if s[2]==4][0][3])/2)-1)>-D+2.4
def stands():
    for n,xs,b,L in SECT:
        for i,h in enumerate(L):yield h,xs[i%2],ZS[b]-DZ*(i//2)
def signs():   # text, x, z
    return [(n,sum(xs)/2,ZS[b]+1.55) for n,xs,b,L in SECT]+[('On the water',(PL_[0]+PL_[1])/2,PL_[3]+.3),('Coffee bar',-14.7,ZL-1.9)]
ROW=84   # each sign is a strip 1024 x 84 in the picture; the plan fills the square below
def paint(path):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1024,2048),(24,26,28));d=ImageDraw.Draw(im);F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',s);S=signs();assert len(S)*ROW<=1024
    for i,(t,_,_) in enumerate(S):
        f=F(56);w=d.textlength(t,font=f)
        d.text((512-w/2,i*ROW+9),t,font=f,fill=(250,244,232))
    y0=1024;d.rectangle((0,y0,1024,2048),fill=(246,241,230));ink=(36,33,30);k=min(590/(2*W),900/D);X=lambda x:36+(x+W)*k;Y=lambda z:y0+960+z*k   # the door at the bottom
    f=F(44);t='Showroom';d.text((662,y0+44),t,font=f,fill=ink)
    d.rectangle((X(-W),Y(-D),X(W),Y(0)),outline=ink,width=5);d.rectangle((X(-1.4),Y(0)-6,X(1.4),Y(0)+6),fill=(246,241,230))
    PAL=[(196,92,62),(58,110,140),(150,110,60),(94,128,84),(122,84,120),(204,150,60),(88,92,104),(108,150,90),(96,140,158),(176,72,110)];leg=[]
    for i,(n,xs,b,L) in enumerate(SECT):
        nr=math.ceil(len(L)/2);a,c=min(xs)-1.5,max(xs)+1.5;zf=ZS[b]+1.5;zb=ZS[b]-DZ*(nr-1)-1.5;d.rounded_rectangle((X(a),Y(zb),X(c),Y(zf)),8,fill=PAL[i]);s=str(i+1);f=F(40);w=d.textlength(s,font=f);d.text(((X(a)+X(c))/2-w/2,(Y(zf)+Y(zb))/2-24),s,font=f,fill='white');leg.append((PAL[i],s,n))
    a,c,zb,zf=PL_;d.rounded_rectangle((X(a),Y(zb),X(c),Y(zf)),8,fill=(70,150,175));d.text(((X(a)+X(c))/2-20,(Y(zf)+Y(zb))/2-24),str(len(SECT)+1),font=F(36),fill='white');leg.append(((70,150,175),str(len(SECT)+1),'On the water'))
    d.rounded_rectangle((X(-17.5),Y(ZL-LD+.8),X(-11.8),Y(ZL-2.6)),8,fill=(92,60,44));d.text((X(-14.65)-11,(Y(ZL-LD+.8)+Y(ZL-2.6))/2-24),str(len(SECT)+2),font=F(36),fill='white');leg.append(((92,60,44),str(len(SECT)+2),'Coffee bar'))
    f=F(30)
    for i,(c,s,n) in enumerate(leg):
        y=y0+130+i*66;d.rounded_rectangle((662,y,712,y+46),8,fill=c);g=F(28);w=d.textlength(s,font=g);d.text((687-w/2,y+7),s,font=g,fill='white')
        d.text((728,y+6),n,font=F(27),fill=ink)
    d.ellipse((X(-2.6)-10,Y(-1.5)-10,X(-2.6)+10,Y(-1.5)+10),fill=(200,40,40));d.text((X(-2.6)+22,Y(-1.5)-16),'You are here',font=F(26),fill=(200,40,40))
    im.save(path,quality=90);return im
if __name__=='__main__':
    print('D',round(D,2),'NF',NF,'NB',NB,'ZL',ZL,'Z1',Z1,'pool',PL_,'Z2',Z2);import sys;paint(sys.argv[1])
