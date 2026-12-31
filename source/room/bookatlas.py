"""All the titles in the game. python3 bookatlas.py -> site/mats/pic_titles_d.jpg (every letter once), site/mats/titles.bin (where each letter goes, and the order of the books), site/books.json (what the game says about a book).
Words come from books/*.txt: world.txt and OLD below are real old books (no scripture, no prayer books); made*.txt, sets*.txt are invented for the game; real.txt are real works in many volumes."""
import json,os,re,struct,sys,unicodedata,zlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='/home/user/realroom/'
FONTS=["EBGaramond","PlayfairDisplay","Cinzel","LibreBaskerville","LibreCaslonText","Limelight-Regular","JosefinSans","IMFeDPsc28P","BodoniModa","CormorantGaramond","GildaDisplay-Regular"]
CAPS=(2,5,6);NICE=[0,3,1,4,10,9,7,8,2,6,0,5]
EM,RH,BL,PAD,AW=36,58,41,8,2048   # letters stand 36 high in rows of 58, base line at 41
SC,LC,LN,AX=128,32,5,32   # cells along a back; cells in a line of a label, lines; cells of a volume number
OLD=[x.split('|') for x in open(R+'books/old.txt').read().strip().split('\n')]
rows=lambda f:[x.split('|') for x in unicodedata.normalize('NFC',open(R+'books/'+f).read()).strip().split('\n') if x and x[0]!='#']
KID={x.strip() for x in open(R+'books/kids.txt').read().split('\n') if x.strip()}
SCR=[('arab',0x600,0x6ff),('hebr',0x590,0x5ff),('deva',0x900,0x97f),('beng',0x980,0x9ff),('taml',0xb80,0xbff),('mlym',0xd00,0xd7f),('telu',0xc00,0xc7f),('thai',0xe00,0xe7f),('armn',0x530,0x58f),('geor',0x10a0,0x10ff),('kore',0xac00,0xd7af),('jpan',0x3040,0x30ff)]
def script(s):
    for k,a,b in SCR:
        if any(a<=ord(c)<=b for c in s):return k
    if any(0x4e00<=ord(c)<=0x9fff for c in s):return 'hant'
    return 'latn' if any(0x370<=ord(c)<=0x52f for c in s) else ''
WHOLE=('arab','hebr','deva','beng','taml','mlym','telu','thai');TALL=('hant','jpan','kore')
_f={};_c={}
def font(k,s=EM*2):
    if (k,s) not in _f:
        f=ImageFont.truetype(f'{R}fontsrc/{FONTS[k] if isinstance(k,int) else "w_"+k}.ttf',s)
        try:f.set_variation_by_axes([(700 if a['name']!=b'Optical Size' and a['maximum']>200 else a['minimum']+4) if a['maximum']>200 else a['default'] for a in f.get_variation_axes()])
        except Exception:pass
        _f[k,s]=f
    return _f[k,s]
def has(k,s):
    if k not in _c:
        from fontTools.ttLib import TTFont;_c[k]=set(TTFont(f'{R}fontsrc/{FONTS[k] if isinstance(k,int) else "w_"+k}.ttf').getBestCmap())
    return all(ord(c) in _c[k] for c in s if c!=' ')
G={};PIC=[]   # (font, letter or whole word) -> number; its picture, ink from the pen, forward step, all at EM
def glyph(k,ch):
    if (k,ch) in G:return G[k,ch]
    f=font(k);q=2
    if k in TALL:   # stands upright on the back, so it lies on its side here
        im=Image.new('L',(EM*q+24,EM*q+24),0);b=f.getbbox(ch);dx=-(b[0]+b[2])/2+(EM*.14*q if ch in 'っゃゅょ' else 0);dy=-(b[1]+b[3])/2-(EM*.12*q if ch in 'っゃゅょ' else 0)
        ImageDraw.Draw(im).text((im.width/2+dx,im.height/2+dy),ch,font=f,fill=255);im=im.rotate(90);bb=im.getbbox();im=im.crop((bb[0],0,bb[2],im.height));off=(bb[0]-12)/q;adv=EM*1.04;top=BL-EM*.36-im.height/q/2
    else:
        b=f.getbbox(ch,anchor='ls');w,h=b[2]-b[0],b[3]-b[1];im=Image.new('L',(int(w)+4,RH*q),0);d=ImageDraw.Draw(im);d.text((2-b[0],BL*q),ch,font=f,fill=255,anchor='ls');off=(b[0]-2)/q;adv=f.getlength(ch)/q;top=0
        if b[1]<-(BL-1)*q or b[3]>(RH-BL-1)*q:   # tall scripts are made to fit their row
            z=min((BL-1)*q/max(-b[1],1),(RH-BL-1)*q/max(b[3],1));s=int(EM*2*z);f=font(k,s);b=f.getbbox(ch,anchor='ls');im=Image.new('L',(int(b[2]-b[0])+4,RH*q),0);ImageDraw.Draw(im).text((2-b[0],BL*q),ch,font=f,fill=255,anchor='ls');off=(b[0]-2)/q;adv=f.getlength(ch)/q
    w=max(1,round(im.width/q));h=max(1,round(im.height/q));im=im.resize((w,h),Image.LANCZOS);PIC.append((im,int(round(top))));G[k,ch]=(len(PIC)-1,off,adv,w);return G[k,ch]
def run(k,s):   # -> [(number, x of the picture, its width)], whole length, all at EM
    out=[];x=0.;
    if k in WHOLE:n,o,a,w=glyph(k,s);return [(n,0.,w)],w
    if k in TALL:
        for c in s:
            if c!=' ':n,o,a,w=glyph(k,c);out.append((n,x+o,w))
            x+=EM*(1.04 if c!=' ' else .5)
        return out,x
    f=font(k)
    for i,c in enumerate(s):
        if c!=' ':n,o,a,w=glyph(k,c);out.append((n,f.getlength(s[:i+1])/2-f.getlength(c)/2+o,w))
    return out,f.getlength(s)/2
def cells(N,cw,put,small):   # put: [(number, x, width, scale)] left to right in the measure of the back -> two texels a cell
    seg=[(-1e9,-1,0,1.)]   # from here on: this letter (or nothing), its x, scale
    for j,(n,x,w,z) in enumerate(put):
        e0=put[j-1][1]+put[j-1][2]*put[j-1][3] if j else -1e9
        if x-e0>cw*1.05+2.4:
            if j:seg.append((e0+1.2,-1,0,1.))
            seg.append((x-1.2,n,x,z))
        else:seg.append(((e0+x)/2,n,x,z))
    if put:seg.append((put[-1][1]+put[-1][2]*put[-1][3]+1.2,-1,0,1.))
    out=np.zeros((N*2,4),np.uint8);S=np.array([s[0] for s in seg])
    def tx(s,c0):
        if s[1]<0:return 0,63
        u,r=POS[s[1]];v=round((u+(c0-s[2])/s[3])*16);assert 0<=v<65536,(v,s);return v,r|(128 if (s[1],s[2]) in small else 0)
    bad=0
    for c in range(N):
        a,b=c*cw,(c+1)*cw;i=np.searchsorted(S,a+1e-6,'right')-1;ins=[j for j in range(i+1,len(seg)) if S[j]<b-1e-6]
        if len(ins)>1:bad+=1;ins=ins[-1:] if ins[-1]-i<3 else [ins[len(ins)//2]]
        j=ins[0] if ins else i;p=(S[j]-a)/cw if ins else 1.;v1,r1=tx(seg[i],a);v2,r2=tx(seg[j],a);out[c*2]=(v1>>8,v1&255,v2>>8,v2&255);out[c*2+1]=(r1,r2,round(p*255),255)
    return out,bad
def shows(t,k):return t.upper() if k in CAPS else t
def pickfont(t,a,k):
    s=script(t)
    if s:return s
    return k if has(k,shows(t,k)) else 'latn'
def afont(a,k):
    s=script(a)
    if s:return s
    k=k if k not in(5,7) and k not in TALL+WHOLE else 0
    return k if has(k,a.upper()) else 'latn'
def auth(a):s=script(a);return a.upper() if s in('','latn') else a
Q=lambda v,k:int(np.clip(round(v*k),0,255))
def strip(i,t,a,k,vol):   # title and author along a back 512 x 48 -> the record
    k=pickfont(t,a,k);T=shows(t,k);r,w=run(k,T);a_=run(afont(a,k),auth(a)) if a and not vol else None;n0,n1=18,512-18;end=116 if vol else 0;sa=0
    hb=36 if k in TALL else 33
    while 1:
        sa=min(19.,150*EM/a_[1]) if a_ else 0
        if a_ and sa<14:sa=14. if a_[1]*14/EM<190 else 0
        if a_ is None:sa=0
        room=n1-n0-end-(a_[1]*sa/EM+22 if sa else 0);s=min(hb,room*EM/w)
        if s<19 and sa:a_=None;continue
        break
    if s<14.5:print('long',t,round(s,1))
    wa=a_[1]*sa/EM if sa else 0;x0=n0+(wa+22 if sa and i%3==1 else 0);x=x0+(room-w*s/EM)*(.5 if i%2 or vol else .3);put=[(n,x+o*s/EM,q,s/EM) for n,o,q in r];sm=set()
    if sa:
        y=n0 if i%3==1 else n1-wa;A=[(n,y+o*sa/EM,q,sa/EM) for n,o,q in a_[0]];sm={(n,p) for n,p,_,_ in A};put=A+put if i%3==1 else put+A
    put.sort(key=lambda p:p[1]);c,b=cells(SC,512/SC,put,sm);mid=.36 if k in TALL else .33 if T.upper()==T or k in WHOLE else .28;h=np.zeros((2,4),np.uint8);h[0]=(Q(EM/s,64),Q(24+s*mid,4),Q(EM/sa,64) if sa else 0,Q(24+sa*(.36 if afont(a,k) in TALL else .34),4) if sa else 0);h[1]=(i%5,0,0,255);return np.concatenate([h,c]),b
def wrap(t):   # a short title in up to four lines, evenly filled; a soft hyphen may break a word
    W=t.split(' ');P=[]
    for w in W:
        q=w.split('\u00ad');P+=[(x+('-' if j<len(q)-1 else ''),j>0) for j,x in enumerate(q)]
    best=None
    def go(i,L):
        nonlocal best
        if i==len(P):
            m=max(len(x) for x in L);c=m*(1+.0) if len(L)<5 else 99;c=max(m*10.4,len(L)*22.)+.01*sum((m-len(x))**2 for x in L)
            if best is None or c<best[0]:best=(c,L)
            return
        w,j=P[i]
        if len(L)<4:go(i+1,L+[w])
        if L:
            if j:go(i+1,L[:-1]+[L[-1][:-1]+w])
            elif not L[-1].endswith('-') or '\u00ad' not in t:go(i+1,L[:-1]+[L[-1]+' '+w])
    go(0,[]);return best[1]
def label(i,t,a,k,vol):   # across a thick back 128 x 144
    L=wrap(t);k=pickfont(t.replace('\u00ad',''),a,k);k=k if k!=5 else 1;rs=[run(k,shows(x,k)) for x in L];foot=vol or bool(a);sty=i%3;top=22 if sty==2 else 13 if sty else 16;bot=144-(13 if sty else 16);H=bot-top-(21 if foot else 0);lh=min(H/len(L),38);s=min(35,112*EM/max(w for _,w in rs),lh*.98)
    if s<17:print('wide',t,round(s,1))
    lh=min(lh,s*1.22);top+=(H-lh*len(L))/2;put=[];b=0;rec=[]
    for j,(r,w) in enumerate(rs):x=64-w*s/EM/2;c,q=cells(LC,128/LC,sorted([(n,x+o*s/EM,g,s/EM) for n,o,g in r],key=lambda p:p[1]),set());rec.append(c);b+=q
    while len(rec)<LN-1:rec.append(cells(LC,4,[],set())[0])
    sa=0
    if a and not vol:
        r,w=run(afont(a,k),auth(a));sa=min(17,112*EM/w)
        if sa<13:r,w=run(afont(a,k),auth(a).split()[-1]);sa=min(17,112*EM/w)
        x=64-w*sa/EM/2;A=[(n,x+o*sa/EM,g,sa/EM) for n,o,g in r];c,q=cells(LC,4,A,{(n,p) for n,p,_,_ in A});rec.append(c);b+=q
    else:rec.append(cells(LC,4,[],set())[0])
    h=np.zeros((3,4),np.uint8);h[0]=(Q(EM/s,64),Q(lh/2+s*(.33 if k in CAPS or not k in range(11) else .27),4),Q(EM/sa,64) if sa else 0,Q(10+sa*.34,4));h[1]=(Q(top,2),Q(lh,2),len(L),Q(bot-20,1));h[2]=(sty,0,0,255);return np.concatenate([h,*rec]),b
def roman(n):
    o=''
    for v,a in((100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v:o+=a;n-=v
    return o
AUX=[('v',n) for n in range(1,201)]+[('y',n) for n in range(1801,2001)]+[('e',n) for n in range(26)]   # number 1, 2, 3 ... in the order list; 0 is a book on its own
CV=[0,7,9];CZ=23.   # lettering of the books put together from halves: three faces, one size
def parts():
    P={}
    for x in open(R+'books/parts.txt').read().strip().split('\n'):
        if x[0]=='[':k=x[1:-1];P[k]=[]
        else:P[k]+=[x] if k=='frame' else x.split()
    return P
def halves(rng):   # -> [(first half in lines, second half)]: none twice, all of them fit to be read
    P=parts();A=[(('The',w),t) for w in P['who'] for t in P['thing'] if t.lower()+'’s'!=w.lower()];B=[(tuple(f.split('|')[0].split('/')),m) for f in P['frame'] for m in P['many'] if not(m=='Bagpipes' and 'of' not in f)]
    for v in P['verb']:
        v,_,w=v.partition('=');w=(w or v).replace('_',' ')
        for b in P['beast']:
            t=w+(' an' if b[0] in 'AEIOU' else ' a');q=t.split(' ');B.append((('How to',t) if len(t)<11 else ('How to',q[0],' '.join(q[1:])),b))
    rng.shuffle(A);rng.shuffle(B);A=[(tuple(a),b) for a,b in A];B=[(tuple(a),b) for a,b in B];out=[];ia=ib=0;last=[]
    while ia<len(A) and ib<len(B):   # one of each in turn, and nothing said twice close together
        for L in(A,B):
            i=ia if L is A else ib;j=next((q for q in range(i,min(i+80,len(L))) if not({L[q][0][-1],L[q][1]}&set(last))),i);L[i],L[j]=L[j],L[i];x=L[i];out.append(x);last=(last+[x[0][-1],x[1]])[-24:]
            if L is A:ia+=1
            else:ib+=1
    for L in(A[ia:],B[ib:]):out+=L
    return out
def segs(sets,rng):   # rows of eight volumes: first a row of every work, then the next rows
    R_=[[(w,vs[j]) for j in range(0,len(vs)-7,8)] for w,vs in sets];out=[]
    for j in range(max(map(len,R_))):q=[r[j] for r in R_ if len(r)>j];rng.shuffle(q);out+=[(int(w),int(v)) for w,v in q]
    return out
def main():
    global POS
    rng=np.random.default_rng(159);W=[];kind=[]   # every work: title, who, about
    MADE='Invented for this game'
    world=[(t,a,n) for t,a,n in rows('world.txt')];old=[(t,a,n) for t,a,n in OLD];made=[(r[0],r[1]) for i in range(1,6) for r in rows(f'made{i}.txt') if len(r)>1 and r[1]]
    short=lambda t:not script(t) and max(len(x) for x in t.replace('-',' ').split())<=10 and max(len(x) for x in wrap(t))<=10 and len(t)<=30
    real={t for t,_,_ in world+old};names={r[1] for r in rows('real.txt')};one=[(t,a,n) for t,a,n in old+world]+[(t,a,MADE) for t,a in made];seen=set();S1=[];L1=[];KS=[];KL=[]
    can=[i for i,(t,a,n) in enumerate(one) if short(t)];pr=sum(one[i][2]!=MADE for i in can);rng.shuffle(can);lab=set(sorted(can,key=lambda i:one[i][2]==MADE)[:130]);lab|=set([i for i in can if i not in lab][:240])
    for i,(t,a,n) in enumerate(one):
        assert t.lower() not in seen,t;seen.add(t.lower());W.append([t,a,n]);kid=t in KID;(( KL if kid else L1) if i in lab else (KS if kid else S1)).append(i)
    miss=KID-{t for t,_,_ in one};assert not miss,miss
    def vols(k,first=1,n=0):return list(range(1,(n or 24)+1)) if k=='v' else list(range(201+(first-1801),201+(first-1801)+(n or 50))) if k=='y' else list(range(401,427))
    SS=[];SL=[];SV=[];strips=S1+KS;labels=L1+KL
    for r in rows('sets.txt'):W.append([r[0],r[1],MADE]);SS.append((len(W)-1,vols(r[2],int(rng.integers(1802,1860)),0 if r[2]!='y' else 96)));strips.append(len(W)-1)
    q=rows('sets2.txt');ys=[r for r in q if r[2]=='y'];vs=[r for r in q if r[2]!='y' and r[2]=='v'];forV={r[0] for r in ys[:13]+vs[:9]}
    for r in q:W.append([r[0].replace('-pedia','\u00adpedia'),r[1],MADE]);SV.append((len(W)-1,vols(r[2],1801+int(rng.integers(0,40)),0 if r[2]!='y' else 104)));labels.append(len(W)-1)
    for r in rows('real.txt'):
        W.append([r[0].replace('-','\u00ad'),r[3],r[4]]);n=int(r[2])
        if n>=8:SV.append((len(W)-1,vols('v',1,n)));labels.append(len(W)-1)
    for r in rows('real.txt'):   # works in a few volumes stand alone
        if int(r[2])<8:w=next(i for i,q in enumerate(W) if q[2]==r[4] and q[0]==r[0].replace('-','\u00ad'));L1.insert(0,w);labels.insert(0,w)
    HV=halves(rng);cS=HV[1::3][:3400];cL=[h for j,h in enumerate(HV) if j%3!=1][:5800];P=parts();AU=[];q=set()
    while len(AU)<150:
        n=str(rng.choice(P['first']))+' '+str(rng.choice(P['last']))
        if n not in q:q.add(n);AU.append(n)
    ha=sorted({' '.join(a) for a,_ in HV});hb=sorted({b for _,b in HV});hl=sorted({x for a,b in HV for x in(*a,b)})
    # letters
    for ph in(0,1):   # first round finds out which letters are needed
        if ph:
            o=sorted(range(len(PIC)),key=lambda i:(-PIC[i][0].width));POS=[None]*len(PIC);free=[];
            for i in o:
                w=PIC[i][0].width+2*PAD
                for r in free:
                    if r[1]+w<=AW:break
                else:r=[len(free),PAD];free.append(r)
                POS[i]=(r[1]+PAD,r[0]);r[1]+=w
            assert len(free)<62,len(free);H=len(free)*RH;H+=-H%4;at=Image.new('L',(AW,H),0)
            for i,(im,y) in enumerate(PIC):at.paste(im,(POS[i][0],POS[i][1]*RH+y))
        else:POS=[(16,0)]*100000
        bad=0;recS=[];recL=[];f=0
        for j,w in enumerate(strips):t,a,n=W[w];r,b=strip(j,t,a,NICE[(j*5+w)%12],j>=len(S1)+len(KS));bad+=b;recS.append(r)
        for j,w in enumerate(labels):t,a,n=W[w];r,b=label(j,t,a,NICE[(j*5+w)%12],j>=len(L1)+len(KL));bad+=b;recL.append(r)
        CA=[];CB=[];CU=[];CL=[];CM=[];wA={};wB={};wU=[]   # halves along the back (from the left, 64 cells), writers (32 cells, 17 high), lines across a label, writers across it
        def half(s,k,z,n,mid=0.):
            r,w=run(k,s);x=mid-w*z/2 if mid else 0;c,b=cells(n,4,[(g,x+o*z,q,z) for g,o,q in r],set());return c,w*z,b
        for v,k in enumerate(CV):
            for x in ha:c,w,b=half(x,k,CZ/EM,64);CA.append(c);wA[x,v]=w;bad+=b;print('TOO LONG',x) if w>=254 and ph else 0
            for x in hb:c,w,b=half(x,k,CZ/EM,64);CB.append(c);wB[x,v]=w;bad+=b
            for x in hl:
                z=116*EM/run(k,x)[1]/19.5;print("TOO WIDE",x,round(z,2)) if z<1 and ph else 0;c,w,b=half(x,k,19.5/EM,32,64.);CL.append(c);bad+=b
        for x in AU:
            z=16/EM;c,w,b=half(x.upper(),0,z,48);CU.append(c);wU.append(w);bad+=b;y=x.split()[1].upper();c,w,b=half(y,0,13.5/EM,32,64.);CM.append(c);bad+=b;print("WIDE NAME",y) if w>126 and ph else 0
        XS=[];XL=[]
        for k,n in AUX:
            s=f'VOL. {n}' if k=='v' else str(n) if k=='y' else chr(65+n);z=20/EM;r,w=run(0,s);x=110-w*z;c,b=cells(AX,4,[(g,x+o*z,q,z) for g,o,q in r],set());XS.append(c);bad+=b
            s=roman(n) if k=='v' else s;z=min(19/EM,112/run(0,s)[1]);r,w=run(0,s);z=19/EM;x=64-w*z/2;c,b=cells(AX,4,[(g,x+o*z,q,z) for g,o,q in r],set());XL.append(c);bad+=b
    print(len(PIC),'letters,',H,'high;',len(S1),len(KS),'titles along,',len(L1),len(KL),'across;',len(SS),len(SL),len(SV),'series; crowded cells',bad)
    si={w:j for j,w in enumerate(strips)};li={w:j for j,w in enumerate(labels)};D=[];head={};n=0;rng.shuffle(S1);rng.shuffle(L1);ia={x:j for j,x in enumerate(ha)};ib={x:j for j,x in enumerate(hb)};il={x:j for j,x in enumerate(hl)}
    O=dict(S=[(w,0) for w in S1],L=[(w,0) for w in L1],V=segs(SV,rng),K=[(w,0) for w in KS],J=[(w,0) for w in KL],U=segs(SS,rng));real_={w for w,_ in SV if W[w][2]!=MADE};O['V'].sort(key=lambda r:0 if r[0] in real_ and r[1]==1 else 1);v=O['V'];nr=sum(r[0] in real_ and r[1]==1 for r in v);O['V']=[x for j in range(nr) for x in(v[j],v[nr+2*j],v[nr+2*j+1])]+v[3*nr:]
    CS=[(j%3,ia[' '.join(a)],ib[b],int(rng.integers(150))) for j,(a,b) in enumerate(cS)];CLb=[(j%3,[il[x] for x in(*a,b)],int(rng.integers(150))) for j,(a,b) in enumerate(cL)]
    def add(k,x):
        nonlocal n;x=np.asarray(x,np.uint8).reshape(-1,4);head[k]=n;D.append(x);n+=len(x)
    add('s',np.concatenate(recS));add('l',np.concatenate(recL));add('xs',np.concatenate(XS));add('xl',np.concatenate(XL))
    for k,x in(('ca',CA),('cb',CB),('cu',CU),('cl',CL),('cm',CM)):add(k,np.concatenate(x))
    def pack(*f):   # (value, bits) ... from the top, 64 bits in two texels
        v=0
        for a,b in f:assert 0<=a<1<<b,(a,b);v=v<<b|a
        return [v>>56&255,v>>48&255,v>>40&255,v>>32&255,v>>24&255,v>>16&255,v>>8&255,v&255]
    for k,q in O.items():
        ix=si if k in 'SKU' else li;e=[pack((0,1),(ix[w],15),(v,16),(0,32)) for w,v in q]
        if k=='S':
            for v,a,b,u in CS:
                s1=wA[ha[a],v]+CZ*.27;t=s1+wB[hb[b],v];room=476-t;w=wU[u];au=1 if w+20<room else 0;x0=18+(476-t-(w+20 if au else 0))*.35;e.append(pack((1,1),(v,2),(a,10),(b,10),(u if au else 1023,10),(round(x0),9),(round(s1),9),(round(494-w) if au else 511,9),(0,4)))
        if k=='L':
            for v,q_,u in CLb:q_=q_+[1023]*(4-len(q_));e.append(pack((1,1),(v,2),*[(x,10) for x in q_],(u,10),(0,11)))
        add('q_'+k,e);head[k]=[head.pop('q_'+k),len(e)];head['q'+k]=[len(e),len(q)];E=[tuple(x) for x in e];assert len(set(E))==len(E),k
    head['nh']=[len(ha),len(hb),len(hl)]
    X=np.concatenate(D);X=np.concatenate([X,np.zeros((-len(X)%2048,4),np.uint8)]);head['h']=len(X)//2048;import titles;head['n']=titles.counts();j=json.dumps(head,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    open(R+'site/mats/titles.bin','wb').write(zlib.compress(struct.pack('<I',len(j))+j+X.tobytes(),9));at.save(R+'site/mats/pic_titles_d.jpg',quality=86)
    p=R+'site/books.json';of=json.load(open(p)).get('of',{}) if os.path.exists(p) else {};json.dump(dict(w=[[t.replace('\u00ad',''),a,n] for t,a,n in W],**{k:[list(map(int,r)) for r in q] for k,q in O.items()},ha=ha,hb=hb,hl=hl,au=AU,cs=[list(map(int,(a,b,u))) for _,a,b,u in CS],cl=[[*map(int,q),int(u)] for _,q,u in CLb],of=of),open(p,'w'),separators=(',',':'),ensure_ascii=False)
    print({k:head['q'+k] for k in O},'KB:',[os.path.getsize(R+'site/'+f)//1024 for f in('mats/titles.bin','mats/pic_titles_d.jpg','books.json')],'rows',head['h'])
if __name__=='__main__':main()
