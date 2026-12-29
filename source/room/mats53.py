"""Rose cloth for the cottage: cabbage roses on cream, own drawing -> site/mats, finishes.json"""
import json
_s=open('mats28.py').read().split('\n');_i=next(i for i,l in enumerate(_s) if l.startswith('# ---------- cloth for suits'));exec('\n'.join(_s[1:_i]));_j=next(i for i,l in enumerate(_s) if l.startswith('def draw('));_k=next(i for i,l in enumerate(_s) if l.startswith('def small('));exec('\n'.join(_s[_j:_k]))
L=[f for f in json.load(open('site/finishes.json')) if f['id']!='chntz'];keep=list(L)
def rose(d,X,Y,r,a,C):   # rings of petals that close toward the heart, each edged a little lighter
    for k,(q,n,c,e) in enumerate(((1.,6,C[0],C[1]),(.78,5,C[1],C[2]),(.56,5,C[0],C[1]),(.38,4,C[1],C[2]),(.22,3,C[0],C[1]))):
        for i in range(n):
            b=a+k*.55+i*2*pi/n;o=r*q*.52;s=r*q*.58;x_,y_=X+o*np.cos(b),Y+o*np.sin(b);d.ellipse([x_-s,y_-s,x_+s,y_+s],fill=e);x_-=r*.045*np.cos(b);y_-=r*.045*np.sin(b);s*=.93;d.ellipse([x_-s,y_-s,x_+s,y_+s],fill=c)
    d.ellipse([X-r*.09,Y-r*.09,X+r*.09,Y+r*.09],fill=C[3])
PK=('#d98a94','#e6a9ae','#f3cfcf','#b85f70');DP=('#c4606f','#d98490','#ecb0b4','#96394c');CR_=('#eccfb8','#f3dfcd','#fbf1e6','#d3a58a')
def ch(d,Z,R=np.random.RandomState(1650)):
    P=pts(11,.235,R);Q=[q for q in pts(60,.10,R) if all(np.hypot(*(np.abs(q-p)-np.round(np.abs(q-p))))>.135 for p in P)]
    for i,q in enumerate(Q):
        X,Y=q*Z;a=R.rand()*6.3;wrap(d,Z,X,Y,150,lambda X,Y:([lf(d,X,Y,a+k,110,'#9db08a',.2) for k in(.5,2.7,4.6)],fl(d,X,Y,48,('#8ea6c4','#e9c9a0','#a9bcd4')[i%3],'#fdf3d8',5,a)))
    for i,q in enumerate(P):
        X,Y=q*Z;a=R.rand()*6.3;G=['#7f9a74','#9bb18b','#668464']
        wrap(d,Z,X,Y,470,lambda X,Y:([lf(d,X+90*np.cos(a+k),Y+90*np.sin(a+k),a+k,255,G[j%3],.27) for j,k in enumerate((.2,.75,2.2,2.8,4.1,4.7))],[rose(d,X+235*np.cos(a+k),Y+235*np.sin(a+k),62,a,C) for k,C in((1.5,PK),(3.5,CR_))]))
        wrap(d,Z,X,Y,300,lambda X,Y:rose(d,X,Y,178,a,(PK,DP,CR_,PK)[i%4]))
F('chntz','Cabbage roses',draw(ch,'#f8f1e2'),weave(4,.3),.66,['#ffffff','#dfe9f2','#f8e3c4','#e4ecd8'],1.6)
q=L.pop();i=next(i for i,f in enumerate(L) if f['id']=='bflor');L.insert(i+1,q)
json.dump(M,open('site/mats.json','w'),separators=(',',':'));json.dump(L,open('site/finishes.json','w'),separators=(',',':'));print(len(L))
