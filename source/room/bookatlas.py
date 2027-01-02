"""All the titles in the game, a set for every region (REG; index.html LG says which house reads which). python3 bookatlas.py [set ...] -> site/mats/pic_titles_<set>_d.jpg (every letter once), site/mats/titles_<set>.bin (where each letter goes, and the order of the books), site/books_<set>.json (what the game says about a book).
books/lang/*.txt: f beginnings and n subjects that fit together in any pairing (=English where it differs), a writers, then real old books.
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
SCR=[('arab',0x600,0x6ff),('hebr',0x590,0x5ff),('deva',0x900,0x97f),('beng',0x980,0x9ff),('taml',0xb80,0xbff),('mlym',0xd00,0xd7f),('telu',0xc00,0xc7f),('thai',0xe00,0xe7f),('armn',0x530,0x58f),('ethi',0x1200,0x139f),('geor',0x10a0,0x10ff),('kore',0xac00,0xd7af),('jpan',0x3040,0x30ff)]
FORCE={}   # words that need the letters of one country
def script(s):
    if s in FORCE:return FORCE[s]
    for k,a,b in SCR:
        if any(a<=ord(c)<=b for c in s):return k
    if any(0x4e00<=ord(c)<=0x9fff for c in s):return 'hant'
    return 'latn' if any(0x370<=ord(c)<=0x52f for c in s) else ''
WHOLE=('arab','hebr','deva','beng','taml','mlym','telu','thai','ethi');TALL=('hant','jpan','kore')
_f={};_c={}
def font(k,s=EM*2):
    if (k,s) not in _f:
        f=ImageFont.truetype(f'{R}fontsrc/{FONTS[k] if isinstance(k,int) else "w_"+k.rstrip("-")}.ttf',s)
        try:f.set_variation_by_axes([(700 if a['name']!=b'Optical Size' and a['maximum']>200 else a['minimum']+4) if a['maximum']>200 else a['default'] for a in f.get_variation_axes()])
        except Exception:pass
        _f[k,s]=f
    return _f[k,s]
def has(k,s):
    if k not in _c:
        from fontTools.ttLib import TTFont;_c[k]=set(TTFont(f'{R}fontsrc/{FONTS[k] if isinstance(k,int) else "w_"+k.rstrip("-")}.ttf').getBestCmap())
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
        u,r=POS[s[1]];v=max(0,round((u+(c0-s[2])/s[3])*16));assert v<65536,(v,s);return v,r|(128 if (s[1],s[2]) in small else 0)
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
    k=pickfont(t.replace('\u00ad',''),a,k);k=k if k!=5 else 1;k=k+'-' if k in TALL else k;L=wrap(t) if k!='jpan-' else [t[j:j+5] for j in range(0,len(t),5)];rs=[run(k,shows(x,k)) for x in L];foot=vol or bool(a);sty=i%3;top=22 if sty==2 else 13 if sty else 16;bot=144-(13 if sty else 16);H=bot-top-(21 if foot else 0);lh=min(H/len(L),38);s=min(35,112*EM/max(w for _,w in rs),lh*.98)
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
AUX0=[('v',n) for n in range(1,201)]+[('y',n) for n in range(1801,2001)]+[('e',n) for n in range(26)]   # number 1, 2, 3 ... in the order list; 0 is a book on its own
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
REG=dict(world=0,en=0,ar=['ar'],arfr=['ar','fr'],jer=['he','ar'],he=['he','|','en','de'],uz=['uz','ru'],fa=['fa'],es=['es'],ca=['ca','es'],sw=['sw','ar','|','en'],ja=['ja'],ko=['ko'],zh=['zh'],am=['am'],hi=['hi'],hiur=['hi','ur'],gulf=['ar','en','hi','ur','ml'],de=['de'],cs=['cs','de','|','fr','it','es','nl','ru','uk'],frx=['fr','|','it','es','de','nl'],fr=['fr'],fren=['fr','en'],nl=['nl','|','en'],it=['it'],ruuk=['ru','uk'],nb=['nb'],isl=['is'],alps=['de','fr','it'],pt=['pt'],sg=['en','zh','ms','ta'],lag=['en','|','pt'],vi=['vi'],th=['th'],story=['de','fr','en'])
SETS=dict(cs=(84,12),frx=(104,15),fren=(14,4),nl=(14,3),it=(9,3),es=(10,3))   # how many series of 72 volumes: thick ones, thin ones
MADE='Invented for this game'
JOIN=dict(ja='',zh='')
def lang(c):
    d=dict(f=[],n=[],a=[],old=[],rev=0)
    for l in unicodedata.normalize('NFC',open(f'{R}books/lang/{c}.txt').read()).strip().split('\n'):
        if l[:5]=='name ':d['name']=l[5:]
        elif l=='rev':d['rev']=1
        elif l[:2] in('f ','n ','a '):d[l[0]]=l[2:].split(';')
        elif '|' in l:d['old'].append(l.split('|'))
    for k in 'fn':d[k]=[x.split('=')[0] for x in d[k]];
    e=[l[2:].split(';') for l in open(f'{R}books/lang/en.txt').read().split('\n') if l[:2] in('f ','n ')]
    raw={l[0]:l[2:].split(';') for l in unicodedata.normalize('NFC',open(f'{R}books/lang/{c}.txt').read()).split('\n') if l[:2] in('f ','n ')}
    d['ef']=[x.split('=')[1] if '=' in x else e[0][j] for j,x in enumerate(raw['f'])];d['en']=[x.split('=')[1] if '=' in x else e[1][j] for j,x in enumerate(raw['n'])]
    d['join']=JOIN.get(c,' ');d['left']='n' if d['rev']!=(c in('ar','he','fa','ur')) else 'f';return d   # which half stands on the left of a back
def region(reg,rng):   # the books of a region: real old ones first, among invented ones
    W=[];S1=[];L1=[];P={};pri=1;tiers=[[],[]];SV=[];SS=[];nv,nu=SETS.get(reg,(4,3));A=[];B=[];HL=[];AU=[];K=[];J=[]
    C=[c for c in REG[reg] if c!='|'];first=REG[reg].index('|') if '|' in REG[reg] else len(C);LGS={c:lang(c) for c in C}
    fit={}
    def lines(t,tall):
        if t in fit:return fit[t]
        k=[lt(t,v) for v in range(3)];ok=lambda x:all(run(q+'-' if q in TALL else q,x)[1]*19.5/EM<=116 for q in k);o=[]
        for w in (t.split(' ') if t.isascii() or ' ' in t or not tall else [t]):
            if o and ok(o[-1]+' '+w):o[-1]+=' '+w
            elif ok(w):o.append(w)
            elif tall:o+=[w[j:j+5] for j in range(0,len(w),5)]
            else:fit[t]=None;return None
        fit[t]=o;return o
    out={}
    for li,c in enumerate(C):
        d=LGS[c];tall=c in('ja','ko');fk={'ja':'jpan','ko':'kore'}.get(c)
        if fk:
            for x in [*d['f'],*d['n'],*d['a'],*[y for r in d['old'] for y in r[:2] if y]]:FORCE[x]=fk
        if li<first:
            for t,a,n in d['old']:W.append([t,a,n]);w=len(W)-1;q=t.split(' ');lab=len(t)<=22 and len(q)<=3 and max(map(len,q))<=9 and len(S1)>1.6*len(L1);(L1 if lab else S1).append(w);out.setdefault((c,'L' if lab else 'S'),[]).append(('w',w))
        F,N=len(d['f']),len(d['n']);pr=[(f,n) for f in range(F) for n in range(N)];rng.shuffle(pr);pr=[tuple(map(int,x)) for x in pr];full=lambda f,n:d['join'].join((d['n'][n],d['f'][f]) if d['rev'] else (d['f'][f],d['n'][n]))
        def take(fr,m):
            q=[x for x in pr if x[0] in fr];o=[];un=set()
            for x in q:
                if len(o)<m and x[1] not in un:o.append(x);un.add(x[1])
            if len(o)<m:o+=[x for x in q if x not in o][:m-len(o)]
            for x in o:pr.remove(x)
            return o
        if li<first:
            wide=lambda f,n:(lambda o:o and len(o)<=4)(None if lines(d['f'][f],tall) is None or lines(d['n'][n],tall) is None else lines(d['f'][f],tall)+lines(d['n'][n],tall))
            for fr,m,to in(((0,4,22),nv,SV),((19,21),nu,SS)):
                got=0
                for f,n in take(fr,m*4):
                    if got==m or to is SV and not wide(f,n):continue
                    t=full(f,n);W.append([t,'',f"{d['ef'][f]} {d['en'][n]}. "+(f"In {d['name']}, invented" if c!='en' else 'Invented')+' for this game']);got+=1
                    if fk:FORCE[t]=fk
                    to.append((len(W)-1,list(range(1,73))))
            for q,fr in((K,(7,8,16,20,11)),(J,(7,8,16,20,11))):
                for f,n in [x for x in take(fr,60) if x[1] in(12,23,24,25,26,27,28,29,30,31,32,7,1,20)][:max(6,30//first)]:q.append((c,f,n))
        s=[];l=[]
        for j,(f,n) in enumerate(pr):
            a,b=lines(d['f'][f],tall),lines(d['n'][n],tall)
            if j%3 and a and b and len(a)+len(b)<=4:l.append((c,f,n))
            else:s.append((c,f,n))
        for q in(s,l):   # no word again within two dozen books
            last=[]
            for i in range(len(q)):
                j=next((z for z in range(i,min(i+80,len(q))) if not({('f',q[z][1]),('n',q[z][2])}&set(last))),i);q[i],q[j]=q[j],q[i];last=(last+[('f',q[i][1]),('n',q[i][2])])[-36:]
        out[c,'s']=s;out[c,'l']=l
    J=[x for x in J if (lambda a,b:a and b and len(a)+len(b)<=4)(lines(LGS[x[0]]['f'][x[1]],0),lines(LGS[x[0]]['n'][x[2]],0))] or []
    def order(big,small):   # a real book, then two invented ones; the languages take turns, a few books each
        o=[];Rl={c:list(out.get((c,big),[])) for c in C[:first]};Q_={c:list(out[c,small]) for c in C}
        for q in Rl.values():rng.shuffle(q)
        Rl={c:[tuple(x) if not isinstance(x,tuple) else x for x in q] for c,q in Rl.items()}
        for _ in range(min(24,max(map(len,Rl.values())))):   # every language the same share, however many old books it has here
            for c in C[:first]:o+=[('w',int(Rl[c].pop(0)[1])) if Rl[c] else Q_[c].pop(0),Q_[c].pop(0),Q_[c].pop(0)]
        m=max(len(o),1)
        late=[('w',int(x[1])) for q in Rl.values() for x in q]
        for tier in(C[:first],C[first:]):
            while any(Q_[c] for c in tier):
                for c in tier:
                    for _ in range(int(rng.integers(2,6)) if len(tier)>1 else 9):
                        if Q_[c]:o.append(Q_[c].pop(0))
        for j,x in enumerate(late):o.insert(m+j*4,x)
        return o,m
    oS,mS=order('S','s');oL,mL=order('L','l')
    return dict(W=W,S1=S1,L1=L1,SV=SV,SS=SS,O=dict(S=oS,L=oL,K=K,J=J),m=dict(S=mS,L=mL),L=LGS,lines=lines,C=C)
def lt(s,v):   # the letters of a half: three faces where all three can write it
    k=script(s)
    return k if k else CV[v] if all(has(q,s) for q in CV) else 'latn'
def main(reg):
    global POS;print('--',reg);G.clear();PIC.clear();FORCE.clear();old_=REG[reg]==0
    rng=np.random.default_rng(159);W=[];AUX=AUX0
    if old_:
        world=[(t,a,n) for t,a,n in rows('world.txt')] if reg=='world' else [];old=[(t,a,n) for t,a,n in OLD];made=[(r[0],r[1]) for i in range(1,6) for r in rows(f'made{i}.txt') if len(r)>1 and r[1]]
        short=lambda t:not script(t) and max(len(x) for x in t.replace('-',' ').split())<=10 and max(len(x) for x in wrap(t))<=10 and len(t)<=30
        one=[(t,a,n) for t,a,n in old+world]+[(t,a,MADE) for t,a in made];seen=set();S1=[];L1=[];KS=[];KL=[]
        can=[i for i,(t,a,n) in enumerate(one) if short(t)];rng.shuffle(can);lab=set(sorted(can,key=lambda i:one[i][2]==MADE)[:130]);lab|=set([i for i in can if i not in lab][:240])
        for i,(t,a,n) in enumerate(one):
            assert t.lower() not in seen,t;seen.add(t.lower());W.append([t,a,n]);kid=t in KID;(( KL if kid else L1) if i in lab else (KS if kid else S1)).append(i)
        miss=KID-{t for t,_,_ in one};assert reg!='world' or not miss,miss
        def vols(k,first=1,n=0):return list(range(1,(n or 24)+1)) if k=='v' else list(range(201+(first-1801),201+(first-1801)+(n or 50))) if k=='y' else list(range(401,427))
        SS=[];SV=[]
        for r in rows('sets.txt'):W.append([r[0],r[1],MADE]);SS.append((len(W)-1,vols(r[2],int(rng.integers(1802,1860)),0 if r[2]!='y' else 96)))
        q=rows('sets2.txt')
        for r in q:W.append([r[0].replace('-pedia','\u00adpedia'),r[1],MADE]);SV.append((len(W)-1,vols(r[2],1801+int(rng.integers(0,40)),0 if r[2]!='y' else 104)))
        for r in rows('real.txt') if reg=='world' else []:
            W.append([r[0].replace('-','\u00ad'),r[3],r[4]]);n=int(r[2])
            if n>=8:SV.append((len(W)-1,vols('v',1,n)))
            else:L1.insert(0,len(W)-1)
        HV=halves(rng);CS=[(' '.join(a),b,int(rng.integers(150))) for a,b in HV[1::3][:3400]];CL=[(*a,b) for a,b in [h for j,h in enumerate(HV) if j%3!=1][:5800]];CL=[(x,int(rng.integers(150))) for x in CL];P=parts();AU=[];q=set()
        while len(AU)<150:
            n=str(rng.choice(P['first']))+' '+str(rng.choice(P['last']))
            if n not in q:q.add(n);AU.append((n,n.split()[1]))
        rng.shuffle(S1);rng.shuffle(L1);O=dict(S=[*map(int,S1)],L=[*map(int,L1)],K=KS,J=KL);m={};O['S']+=[('h',a,b,u) for a,b,u in CS];O['L']+=[('l',x,u) for x,u in CL];m=dict(S=len(S1),L=len(L1))
        HA=sorted({a for a,_,_ in CS});HB=sorted({b for _,b,_ in CS});HL=sorted({x for a,_ in CL for x in a});gap=lambda x:.27;strips=S1+KS;labels=L1+KL
    else:
        AUX=[('v',n) for n in range(1,73)];Z=region(reg,rng);W=Z['W'];S1,L1=Z['S1'],Z['L1'];KS=KL=[];SS,SV=Z['SS'],Z['SV'];strips=[*S1];labels=[*L1];LG=Z['L'];m=Z['m'];AU=[];ua={}
        for c in Z['C']:
            ua[c]=len(AU)
            for x in LG[c]['a']:
                AU.append((x,x if c in('ja','ko') else x.split(' ')[-1]))
                if c in('ja','ko'):FORCE[x]={'ja':'jpan','ko':'kore'}[c]
        O={};CS=[];CL=[];JO={LG[c]['f'][0]:c for c in Z['C']}
        for k,q in Z['O'].items():
            O[k]=[]
            for x in q:
                if x[0]=='w':O[k].append(x[1]);continue
                c,f,n=x;d=LG[c];u=ua[c]+int(rng.integers(len(d['a'])));F,N=d['f'][f],d['n'][n];meta=(c,f,n)
                if k in 'SK':O[k].append(('h',*((N,F) if d['left']=='n' else (F,N)),u,meta))
                else:a,b=Z['lines'](F,0),Z['lines'](N,0);O[k].append(('l',tuple(b+a if d['rev'] else a+b),u,meta))
        hs=[x for q in O.values() for x in q if isinstance(x,tuple)];HA=sorted({x[1] for x in hs if x[0]=='h'});HB=sorted({x[2] for x in hs if x[0]=='h'});HL=sorted({y for x in hs if x[0]=='l' for y in x[1]})
    strips+=[w for w,_ in SS];labels+=[w for w,_ in SV];nS,nL=len(S1)+len(KS),len(L1)+len(KL)
    three=lambda x:lt(x,0)==0
    def table(H):q=[x for x in H if three(x)];z=[x for x in H if not three(x)];return q,z,{**{x:(j,3) for j,x in enumerate(q)},**{x:(len(q)+j,1) for j,x in enumerate(z)}}
    qa,za,ia=table(HA);qb,zb,ib=table(HB);ql,zl,il=table(HL);assert max(len(HA),len(HB),len(HL))<1023,(len(HA),len(HB),len(HL))
    # a half in three faces has a cell list for each; one in a single face stands behind them and is asked for as the third (2 x count + its place)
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
        bad=0;recS=[];recL=[]
        for j,w in enumerate(strips):t,a,n=W[w];r,b=strip(j,t,a,NICE[(j*5+w)%12],j>=nS);bad+=b;recS.append(r)
        for j,w in enumerate(labels):t,a,n=W[w];r,b=label(j,t,a,NICE[(j*5+w)%12],j>=nL);bad+=b;recL.append(r)
        CA=[];CB=[];CU=[];CLn=[];CM=[];wA={};wB={};wU=[]   # halves along the back (from the left, 64 cells), writers (32 cells, 17 high), lines across a label, writers across it
        def half(s,k,z,n,mid=0.):
            r,w=run(k,s);x=mid-w*z/2 if mid else 0;c,b=cells(n,4,[(g,x+o*z,q,z) for g,o,q in r],set());return c,w*z,b
        for C_,wd,q3,q1 in((CA,wA,qa,za),(CB,wB,qb,zb)):
            for v,x in [(v,x) for v in range(3) for x in q3]+[(2,x) for x in q1]:
                c,w,b=half(x,lt(x,v),CZ/EM,64);C_.append(c);bad+=b;print('TOO LONG',x) if w>=254 and ph else 0
                for y in ([v] if x not in zb and x not in za else range(3)):wd[x,y]=w
        for v,x in [(v,x) for v in range(3) for x in ql]+[(2,x) for x in zl]:
            k=lt(x,v);k=k+'-' if k in TALL else k;z=116*EM/run(k,x)[1]/19.5;print("TOO WIDE",x,round(z,2)) if z<1 and ph else 0;c,w,b=half(x,k,19.5/EM,32,64.);CLn.append(c);bad+=b
        for x,y in AU:
            k=lt(x,0) if not old_ else 0;up=(lambda s:s.upper()) if k==0 or k=='latn' else (lambda s:s);k=0 if k==0 and has(0,up(x)) else k or 'latn';z=min(16/EM,185/run(k,up(x))[1]);c,w,b=half(up(x),k,16/EM,48);CU.append(c);wU.append(w);bad+=b;k=k+'-' if k in TALL else k;c,w,b=half(up(y),k,13.5/EM,32,64.);CM.append(c);bad+=b;print("WIDE NAME",y) if w>126 and ph else 0
        XS=[];XL=[]
        for k,n in AUX:
            s=(f'VOL. {n}' if old_ else str(n)) if k=='v' else str(n) if k=='y' else chr(65+n);z=20/EM;r,w=run(0,s);x=110-w*z;c,b=cells(AX,4,[(g,x+o*z,q,z) for g,o,q in r],set());XS.append(c);bad+=b
            s=roman(n) if k=='v' and old_ else s;z=min(19/EM,112/run(0,s)[1]);r,w=run(0,s);z=19/EM;x=64-w*z/2;c,b=cells(AX,4,[(g,x+o*z,q,z) for g,o,q in r],set());XL.append(c);bad+=b
    print(len(PIC),'letters,',H,'high;',nS,'titles along,',nL,'across; halves',len(HA),len(HB),len(HL),';',len(SS),len(SV),'series; crowded cells',bad)
    si={w:j for j,w in enumerate(strips)};li={w:j for j,w in enumerate(labels)};D=[];head={};n=0
    O['V']=segs(SV,rng);O['U']=segs(SS,rng);real_={w for w,_ in SV if old_ and W[w][2]!=MADE}
    if real_:O['V'].sort(key=lambda r:0 if r[0] in real_ and r[1]==1 else 1);v=O['V'];nr=sum(r[0] in real_ and r[1]==1 for r in v);O['V']=[x for j in range(nr) for x in(v[j],v[nr+2*j],v[nr+2*j+1])]+v[3*nr:]
    def add(k,x):
        nonlocal n;x=np.asarray(x,np.uint8).reshape(-1,4);head[k]=n;D.append(x);n+=len(x)
    add('s',np.concatenate(recS));add('l',np.concatenate(recL));add('xs',np.concatenate(XS));add('xl',np.concatenate(XL))
    for k,x in(('ca',CA),('cb',CB),('cu',CU),('cl',CLn),('cm',CM)):add(k,np.concatenate(x))
    def pack(*f):   # (value, bits) ... from the top, 64 bits in two texels
        v=0
        for a,b in f:assert 0<=a<1<<b,(a,b);v=v<<b|a
        return [v>>56&255,v>>48&255,v>>40&255,v>>32&255,v>>24&255,v>>16&255,v>>8&255,v&255]
    J={};of_=lambda x:x[0]
    for k in 'SLVKJU':
        ix=si if k in 'SKU' else li;e=[];J[k]=[]
        for j,x in enumerate(O[k]):
            if not isinstance(x,tuple):e.append(pack((0,1),(ix[x],15),(0,16),(0,32)));J[k].append([x,0]);continue
            if k in 'VU':w,v=x;e.append(pack((0,1),(ix[w],15),(v,16),(0,32)));J[k].append([w,v]);continue
            v=j%3;T=x[1:3] if x[0]=='h' else x[1];tb=(ia,ib) if x[0]=='h' else (il,)*len(T);
            if any(tb[q][y][1]==1 for q,y in enumerate(T)):v=2
            id_=[tb[q][y][0] for q,y in enumerate(T)];u=x[-1] if old_ else x[-2]
            if x[0]=='h':
                a,b=T;ga=.27 if old_ or LG[x[-1][0]]['join'] else 0;s1=wA[a,v]+CZ*ga;t=s1+wB[b,v];room=476-t;w=wU[u];au=1 if w+20<room and u<511 else 0;x0=18+(476-t-(w+20 if au else 0))*.35
                if t>480:print('LONG',a,b,round(t))
                e.append(pack((1,1),(v,2),(id_[0],10),(id_[1],10),(u if au else 1023,10),(max(0,round(x0)),9),(round(s1),9),(round(494-w) if au else 511,9),(0,4)))
            else:e.append(pack((1,1),(v,2),*[(y,10) for y in id_+[1023]*(4-len(id_))],(u,10),(0,11)))
            J[k].append([' '.join(T),u] if old_ else [Z['C'].index(x[-1][0]),x[-1][1],x[-1][2],u])
        e=e or [pack((0,1),(0,15),(0,16),(0,32))];add('q_'+k,e);head[k]=[head.pop('q_'+k),len(e)];head['q'+k]=[len(e),m.get(k,len(e))];E=[tuple(x) for x in e];assert len(set(E))==len(E),k
    head['nh']=[len(qa),len(qb),len(ql)];head['reg']=reg
    X=np.concatenate(D);X=np.concatenate([X,np.zeros((-len(X)%2048,4),np.uint8)]);head['h']=len(X)//2048;import titles;head['n']=titles.counts();j=json.dumps(head,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    open(R+f'site/mats/titles_{reg}.bin','wb').write(zlib.compress(struct.pack('<I',len(j))+j+X.tobytes(),9));at.save(R+f'site/mats/pic_titles_{reg}_d.jpg',quality=74,optimize=True)
    B=dict(w=[[t.replace('\u00ad',''),a,n] for t,a,n in W],au=[x for x,_ in AU],**J)
    if not old_:B['g']=[[d['name'],d['rev'],d['join'],d['f'],d['n'],d['ef'],d['en']] for d in (LG[c] for c in Z['C'])]
    p=R+f'site/books_{reg}.json';json.dump(B,open(p,'w'),separators=(',',':'),ensure_ascii=False)
    print({k:head['q'+k] for k in 'SLVKJU'},'KB:',[os.path.getsize(R+'site/'+f)//1024 for f in(f'mats/titles_{reg}.bin',f'mats/pic_titles_{reg}_d.jpg',f'books_{reg}.json')],'rows',head['h'])
if __name__=='__main__':
    for x in sys.argv[1:] or REG:main(x)
