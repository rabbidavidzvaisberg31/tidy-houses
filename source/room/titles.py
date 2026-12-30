"""Real titles on the backs of the books. python3 titles.py atlas -> site/mats/pic_titles_d.jpg; python3 titles.py <item ids | all> letters the books of those things.
Only old books whose authors are long gone, no scripture and no prayer books. conv.py calls letter() for everything it makes."""
import sys,os,re,json,zlib,struct,numpy as np
R='/home/user/realroom/'
W_,H_=2048,1024;SW,SH=512,48;LW,LH=128,144;NS=60;NL=32
# along the back: title, author as printed, lettering
STRIP=[("Jane Eyre","Brontë",1),("Pride and Prejudice","Austen",0),("Treasure Island","Stevenson",7),("Little Women","Alcott",4),("The Secret Garden","Burnett",10),("Walden","Thoreau",0),("Frankenstein","Shelley",2),("The Time Machine","Wells",6),("Emma","Austen",3),
("Wuthering Heights","E. Brontë",1),("Leaves of Grass","Whitman",0),("Around the World in Eighty Days","Verne",8),("Alice’s Adventures in Wonderland","Carroll",7),("The Age of Innocence","Wharton",9),("Heidi","Spyri",4),
("Black Beauty","Sewell",3),("Persuasion","Austen",10),("A Room of One’s Own","Woolf",7),("The Souls of Black Folk","Du Bois",0),
("Dracula","Stoker",2),("The Importance of Being Earnest","Wilde",9),
("The Decoration of Houses","Wharton & Codman",4),("The Seven Lamps of Architecture","Ruskin",2),("On Architecture","Vitruvius",2),("On the Origin of Species","Darwin",0),("A Doll’s House","Ibsen",8),("The Cherry Orchard","Chekhov",3),
("Eugene Onegin","Pushkin",1),("Cyrano de Bergerac","Rostand",10),("I Am a Cat","Sōseki",7),("The Pillow Book","Sei Shōnagon",9),("The Home and the World","Tagore",0),("Shakuntala","Kālidāsa",4),("Dom Casmurro","Machado de Assis",3),("Azul…","Darío",1),
("Tevye the Dairyman","Sholem Aleichem",0),("The Tale of Kiều","Nguyễn Du",10),("The Nine Cloud Dream","Kim Man-jung",9),("The Interesting Narrative","Olaudah Equiano",3),("Poems","Emily Dickinson",10),("Sonnets","Shakespeare",2),("Hamlet","Shakespeare",2),
("Romeo and Juliet","Shakespeare",1),("A Midsummer Night’s Dream","Shakespeare",9),("Fables","Aesop",8),("Meditations","Marcus Aurelius",2),("The Republic","Plato",2),("Elements","Euclid",6),
("Gulliver’s Travels","Swift",0),("Rip Van Winkle","Irving",4),("My Ántonia","Cather",7),("The Awakening","Chopin",10),("The Wind in the Willows","Grahame",4),("Through the Looking-Glass","Carroll",7),("Kidnapped","Stevenson",3),("The Great Gatsby","Fitzgerald",5),
("Narrative of the Life","Frederick Douglass",3),("The Forest Song","Lesya Ukrainka",9),("Silas Marner","George Eliot",0),("The Metamorphoses","Ovid",2)]
# across the back of a thick book
LABEL=[("Moby-\nDick","Melville",2),("Don\nQuixote","Cervantes",1),("War\nand\nPeace","Tolstoy",0),("Les\nMisé-\nrables","Hugo",3),("The\nOdyssey","Homer",2),("The\nIliad","Homer",2),("Great\nExpec-\ntations","Dickens",0),("David\nCopper-\nfield","Dickens",4),
("Middle-\nmarch","George Eliot",3),("Anna\nKarenina","Tolstoy",1),("The\nTale of\nGenji","Murasaki",9),("Shah-\nnameh","Ferdowsi",2),("The\nArabian\nNights","",7),("The\nThree\nMuske-\nteers","Dumas",0),("Monte\nCristo","Dumas",1),("The\nAeneid","Virgil",2),
("Ivanhoe","Scott",4),("Faust","Goethe",1),("The\nBeagle","Darwin",0),("Dream\nof the\nRed\nChamber","Cao Xueqin",9),("Little\nDorrit","Dickens",3),("Principia","Newton",2),("Gilga-\nmesh","",2),("Kalevala","Lönnrot",4),
("20,000\nLeagues","Verne",7),("House-\nhold\nManage-\nment","Beeton",0),("Daniel\nDeronda","George Eliot",1),("The\nMoon-\nstone","Collins",9),("Four\nBooks of\nArchi-\ntecture","Palladio",2),("North\nand\nSouth","Gaskell",0),("Fairy\nTales","Andersen",4),("The\nPoems of","Wheatley",3)]
FONTS=["EBGaramond","PlayfairDisplay","Cinzel","LibreBaskerville","LibreCaslonText","Limelight-Regular","JosefinSans","IMFeDPsc28P","BodoniModa","CormorantGaramond","GildaDisplay-Regular"]
def atlas():
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('L',(W_*2,H_*2),0)   # drawn twice as large, then made smaller
    def font(i,s):
        f=ImageFont.truetype(f'{R}fontsrc/{FONTS[i]}.ttf',int(s))
        try:f.set_variation_by_axes([(700 if a['name']!=b'Optical Size' and a['maximum']>200 else a['minimum']+4) if a['maximum']>200 else a['default'] for a in f.get_variation_axes()])
        except Exception:pass
        return f
    def text(box,s,f,ax=.5):   # drawn into its own picture first: nothing may run over into the neighbor
        x0,y0,x1,y1=box;t=Image.new('L',(x1-x0,y1-y0),0);d=ImageDraw.Draw(t);b=d.textbbox((0,0),s,font=f);w=b[2]-b[0];d.text(((x1-x0-w)*ax-b[0],(y1-y0-(b[3]+b[1]))/2),s,font=f,fill=255);im.paste(t,(x0,y0));return w
    def wid(s,f):b=ImageDraw.Draw(im).textbbox((0,0),s,font=f);return b[2]-b[0]
    D=ImageDraw.Draw(im);assert len(STRIP)==NS and len(LABEL)==NL,(len(STRIP),len(LABEL))
    for i,(t,a,fo) in enumerate(STRIP):
        x,y=i%4*SW*2,i//4*SH*2;cap=fo in(2,5,6);t_=t.upper() if cap else t;k=i%5
        for q in((14,2) if k in(0,3) else (18,)):   # rules at both ends
            for e in(x+q,x+SW*2-q-(5 if q<10 or k==1 else 3)):D.rectangle((e,y+8,e+(5 if q<10 or k==1 else 3),y+SH*2-9),fill=235)
        n0,n1=36,SW*2-36;sa=38
        while 1:
            fa=font(fo if fo not in(5,7) else 0,sa);wa=wid(a.upper(),fa)
            if wa<300 or sa<26:break
            sa-=2
        s=66
        while 1:
            f=font(fo,s);w=wid(t_,f);b=ImageDraw.Draw(im).textbbox((0,0),t_,font=f)
            if w<n1-n0-wa-44 and b[3]-b[1]<SH*2-18 or s<30:break
            s-=2
        if i%3==1:text((x+n0,y,x+n0+wa+4,y+SH*2),a.upper(),fa,0);text((x+n0+wa+40,y,x+n1,y+SH*2),t_,f,.5)
        else:text((x+n0,y,x+n1-wa-40,y+SH*2),t_,f,.5 if i%2 else .3);text((x+n1-wa-4,y,x+n1,y+SH*2),a.upper(),fa,1)
    Y0=NS//4*SH*2
    for i,(t,a,fo) in enumerate(LABEL):
        x,y=i%16*LW*2,Y0+i//16*LH*2;L=t.split('\n');cap=fo in(2,);k=i%3;w,h=LW*2,LH*2
        for q in((6,16) if k==0 else (8,)):
            for e in(y+q,y+h-q-5):D.rectangle((x+8,e,x+w-9,e+(4 if q<10 else 1)),fill=235)
        if k==2:D.ellipse((x+w/2-7,y+24,x+w/2+7,y+38),fill=235)
        top=y+(44 if k==2 else 26);bot=y+h-26;ha=34 if a else 0;lh=(bot-top-ha-(8 if a else 0))/len(L);s=70
        while 1:
            f=font(fo,s);b=[ImageDraw.Draw(im).textbbox((0,0),q.upper() if cap else q,font=f) for q in L]
            if max(q[2]-q[0] for q in b)<w-22 and s*1.0<lh or s<26:break
            s-=2
        for j,q in enumerate(L):text((x+4,int(top+(lh)*j),x+w-4,int(top+lh*(j+1))),q.upper() if cap else q,f)
        if a:
            s=32
            while wid(a.upper(),font(fo if fo not in(5,7) else 0,s))>w-20:s-=1
            text((x+4,int(bot-ha-2),x+w-4,int(bot)),a.upper(),font(fo if fo not in(5,7) else 0,s))
    im=im.resize((W_,H_),Image.LANCZOS);im.save(R+'site/mats/pic_titles_d.jpg',quality=88);print('atlas',os.path.getsize(R+'site/mats/pic_titles_d.jpg')//1024,'KB')
# things with books on them; the rest of the catalog has none
BOOKS="""bookr bookr2 books books2 booken misbk vbkcs cdesk cbkin gw_win gw_wri gw_cab gw_bkc gw_inl tu_bks th_tre cs_bks ps_bks lh_bks oc_bok lb_crv lb_cr2 lb_crl lb_str lb_st2 dm_shl eh_nic eh_lib eh_li2 af_shr af_shl af_tri
og_lad wm_shl drbok drbok_o lr_bks lr_bk2 lr_trk lr_stk lr_sts lr_stw lr_lcs lr_arc lr_old lr_ol2""".split()
def read(i):
    b=zlib.decompress(open(f'{R}site/items/{i}.bin','rb').read());n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);o=4+(n+3&~3);ps=[]
    for p in h['parts']:
        k=p['n']*18;k+=-k%4;k+=p['i']*4+sum(q[1] for q in p.get('l',[]))*4;ps.append(b[o:o+k]);o+=k
    return h,ps,b[o:]
def write(i,h,ps,tail):
    j=json.dumps(h).encode();j+=b' '*(-len(j)%4);open(f'{R}site/items/{i}.bin','wb').write(zlib.compress(struct.pack('<I',len(j))+j+b''.join(ps)+tail,9))
def mesh(h,p,b):
    n=p['n'];P=np.frombuffer(b,'<u2',n*3).reshape(-1,3)/65535*np.array(h['sp'])+np.array(h['lo']);c=np.frombuffer(b,'u1',n*4,n*14).reshape(-1,4)/255.;k=n*18;k+=-k%4;return P,c,np.frombuffer(b,'<u4',p['i'],k).reshape(-1,3)
def comps(P,I):   # which touching pieces belong together
    _,v=np.unique(np.round(P*20000).astype(np.int64),axis=0,return_inverse=True);v=v.ravel();r=np.arange(v.max()+1);T=v[I]
    while 1:
        m=np.minimum(np.minimum(r[T[:,0]],r[T[:,1]]),r[T[:,2]]);o=r.copy()
        for k in range(3):np.minimum.at(r,T[:,k],m)
        r=r[r]
        if (r==o).all():return r[v][I[:,0]]
def free(c,n,T,far=.075):   # nothing stands right in front of this spot
    e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];q=np.cross(n,e2);d=(e1*q).sum(1);ok=np.abs(d)>1e-12;d=np.where(ok,d,1);s=c-T[:,0];u=(s*q).sum(1)/d;r=np.cross(s,e1);v=(r@n)/d;t=(e2*r).sum(1)/d
    return not (ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.0015)&(t<far)).any()
def ahead(c,n,T,far):   # how far the nearest thing in front of a spot is, or 9
    e1=T[:,1]-T[:,0];e2=T[:,2]-T[:,0];q=np.cross(n,e2);d=(e1*q).sum(1);ok=np.abs(d)>1e-12;d=np.where(ok,d,1);s=c-T[:,0];u=(s*q).sum(1)/d;r=np.cross(s,e1);v=(r@n)/d;t=(e2*r).sum(1)/d
    t=t[ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.0006)&(t<far)];return t.min() if len(t) else 9
def plate(b,T):   # an old binding with raised bands: the flat place between two bands (or the colored label on it) that holds a title
    Y=np.linspace(-.47,.47,95)*b['h'];D=np.array([ahead(b['c']+b['L']*y,b['q'],T,.014) for y in Y])
    if (D<9).mean()<.06:return None
    D=np.where(D>8,0,D);best=None;i=0
    while i<len(Y):
        j=i
        while j+1<len(Y) and abs(D[j+1]-D[i])<.0004:j+=1
        g=Y[j]-Y[i]
        if g>.013:
            k=(1.0 if D[i]>0 else .0)+(.4 if (Y[i]+Y[j])*(b['L']@b['y'])>0 else 0)+min(g,.03)*8
            if best is None or k>best[0]:best=(k,b['c']+b['L']*(Y[i]+Y[j])/2+b['q']*D[i],g)
        i=j+1
    return best[1:] if best else False
def backs(h,ps):   # every book's back: middle, facing, long way, thickness, height, color, shade
    M=[(p,*mesh(h,p,b)) for p,b in zip(h['parts'],ps) if p['m']!='title'];T=np.concatenate([P[I] for p,P,c,I in M if p['m'] not in('clear','glow','brass')]);TB=np.concatenate([P[I] for p,P,c,I in M if p['m'] not in('clear','glow')]);out=[]
    for p,P,col,I in M:
        if p['m'] not in('card','leather'):continue
        c=comps(P,I);A=P[I[:,0]];n=np.cross(P[I[:,2]]-A,P[I[:,1]]-A);a=np.linalg.norm(n,axis=1);n=n/np.maximum(a,1e-12)[:,None];o=np.argsort(c,kind='stable');cs=c[o];cut=np.r_[0,np.flatnonzero(np.diff(cs))+1,len(cs)]
        for s,e in zip(cut[:-1],cut[1:]):
            f=o[s:e]
            if e-s>900:continue
            V=P[np.unique(I[f])];d=np.ptp(V,axis=0)
            if not .10<d.max()<.46:continue
            seen=[];best=[]
            for i in f[np.argsort(-a[f])]:
                if a[i]<1e-6 or len(seen)>9:break
                if any(n[i]@q>.8 for q in seen):continue
                seen.append(n[i])
            for q in seen:
                g=f[(n[f]@q)>.8];w=a[g]/a[g].sum();q=(n[g]*w[:,None]).sum(0);q/=np.linalg.norm(q);X=P[np.unique(I[g])]
                if abs(q[1])>.75:continue
                r=np.cross([0,1.,0],q);r/=np.linalg.norm(r);y=np.cross(q,r);z=np.c_[X@r,X@y];z0=z.mean(0);l,E=np.linalg.eigh(np.cov((z-z0).T)+np.eye(2)*1e-9);L=E[0,1]*r+E[1,1]*y
                if L@y<0 and abs(L@y)>.5:L=-L
                W=np.cross(L,q);hh,t=np.ptp(X@L),np.ptp(X@W)
                if not(.0125<=t<=.075 and .11<=hh<=.42 and hh/t>2.6 and a[g].sum()/2>.6*hh*t):continue
                if hh<.93*max(np.ptp(V@L),np.ptp(V@q)):continue
                C=L*((X@L).max()+(X@L).min())/2+W*((X@W).max()+(X@W).min())/2+q*np.quantile(X@q,.98)
                k=sum(free(C+L*hh*x+q*.0006,q,T) for x in(-.32,0,.32))
                if k:cc=col[np.unique(I[g])];best.append((k+.5*q[2]+.2*(abs(L@y)>.6),dict(c=C,q=q,L=L,W=W,h=hh,t=t,r=r,y=y,col=cc[:,:3].mean(0),ao=cc[:,3],X=X,m=p['m'])))
            if best:out.append(max(best,key=lambda b:b[0])[1])
    # covers and page blocks of one book can both answer: keep one back per spot
    out.sort(key=lambda b:(round(b['c'][1],2),b['c'][0]));keep=[]
    for b in sorted(out,key=lambda b:-b['h']*b['t']):
        if not any(np.linalg.norm(b['c']-k['c'])<.6*min(b['t'],k['t']) and b['q']@k['q']>.5 for k in keep):keep.append(b)
    out=[b for b in out if any(b is k for k in keep)]
    for b in out:
        near=TB[(np.abs(TB.mean(1)-b['c'])<b['h']).all(1)];b['pl']=plate(b,near) if abs(b['L']@b['y'])>.6 else None
        if b['pl']:   # the color of what the letters lie on
            q=min(((np.linalg.norm(P-b['pl'][0],axis=1).min(),i) for i,(p,P,c,I) in enumerate(M) if p['m'] in('card','leather')));P,c=M[q[1]][1:3];b['col']=c[np.argsort(np.linalg.norm(P-b['pl'][0],axis=1))[:4],:3].mean(0);b['br']=any(p['m']=='brass' and np.linalg.norm(P-b['pl'][0],axis=1).min()<q[0]+1e-4 for p,P,c,I in M)
    return out
GOLD=(.80,.58,.24);CREAM=(.86,.80,.66);INK=(.035,.022,.014);WINE=(.20,.03,.03);NAVY=(.03,.05,.14)
KID=[2,3,4,11,12,14,15,49,43,48,52,53,54],[4,12,13,24,30]   # what stands on the low shelf for children
def pick(i,B):   # -> for every back None or ('s'|'l', number)
    g=np.random.RandomState(zlib.crc32(i.encode())&0x7fffffff);S=[];L=[];out=[]
    old=(None,None)
    for b in B:
        if b['pl'] is not None:   # old bindings: matching volumes of one work stand together
            if b['pl'] is False:out.append(None);continue
            k=(round(b['h'],3),round(b['t'],3))
            if k!=old[0]:
                if not L:L+=list(g.permutation(KID[1] if i=='lr_lcs' else NL))
                old=(k,('l',int(L.pop())))
            out.append(old[1]);continue
        up=abs(b['L']@b['y'])>.6;fat=b['t']>=.033 and up and b['h']/b['t']<9
        if len(B)>12 and g.rand()<.07:out.append(None);continue
        Q,N=(L,NL) if fat else (S,NS)
        if not Q:Q+=list(g.permutation(KID[int(fat)] if i=='lr_lcs' else N))
        out.append(('l' if fat else 's',int(Q.pop())))
    return out
def letter(i,like=None,tone=None):
    h,ps,tail=read(i);k=[j for j,p in enumerate(h['parts']) if p['m']!='title'];ps=[ps[j] for j in k];h['parts']=[h['parts'][j] for j in k];B=backs(h,ps);Q=pick(i,B) if like is None else [like]*len(B[:1]);B=B[:len(Q)];g=np.random.RandomState(7+len(B));P=[];N=[];U=[];C=[];F=[]
    for b in B:b['ink']=None
    for b,q in zip(B,Q):
        if q is None:continue
        up=abs(b['L']@b['y'])>.6
        if q[0]=='l' and b['pl']:
            H=min(b['pl'][1]*.94,.76*b['t']*LH/LW);w=H*LW/LH;dx,dy=b['W'],b['L'];dx=dx if dx@b['r']>0 else -dx;dy=dy if dy@b['y']>0 else -dy;c=b['pl'][0];u0,v0=q[1]%16*LW,NS//4*SH+q[1]//16*LH;u1,v1=u0+LW,v0+LH
        elif q[0]=='l':
            w=.88*b['t'];H=w*LH/LW;dx,dy=b['W'],b['L'];dx=dx if dx@b['r']>0 else -dx;c=b['c']+dy*(b['h']*.5-H*.5-.10*b['h']);u0,v0=q[1]%16*LW,NS//4*SH+q[1]//16*LH;u1,v1=u0+LW,v0+LH
        else:
            H=min(.80*b['t'],.92*b['h']*SH/SW);w=H*SW/SH;c=b['c'];u0,v0=q[1]%4*SW,q[1]//4*SH;u1,v1=u0+SW,v0+SH
            if up:dx=-b['L'];dy=np.cross(b['q'],dx)
            else:dx=b['L'] if b['L']@b['r']>0 else -b['L'];dy=np.cross(b['q'],dx)
        l=b['col']@(.3,.59,.11)*(.8 if b['m']=='card' else 1.0);ink=(GOLD if g.rand()<.72 else CREAM) if l<.20 else [INK,INK,WINE,NAVY][g.randint(4)] if l>.36 else INK
        if b.get('br'):ink=INK   # on a gilt label
        b['ink']=ink=tone or ink
        n=len(P)
        for x,y in((-1,1),(1,1),(1,-1),(-1,-1)):
            p=c+dx*x*w/2+dy*y*H/2;P.append(p);N.append(b['q']);U.append(((u0 if x<0 else u1)/W_,(v0 if y>0 else v1)/H_));C.append((*ink,b['ao'][np.argmin(np.linalg.norm(b['X']-p,axis=1))]))
        F+=[(n,n+1,n+2),(n,n+2,n+3)]
    if P:
        P,N,U,C,F=map(np.array,(P,N,U,C,F));a=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);assert (((a*N[F[:,0]]).sum(1)<0).all() or ((a*N[F[:,0]]).sum(1)>0).all())
        if (a[0]*N[0]).sum()>0:F=F[:,::-1]   # the engine wants them the other way round
        l1=np.abs(N).sum(1,keepdims=True);q=N/l1;e=q[:,[0,2]].copy();neg=q[:,1]<0;e[neg]=(1-np.abs(q[neg][:,[2,0]]))*np.where(q[neg][:,[0,2]]>=0,1,-1)
        lo,sp=np.array(h['lo']),np.maximum(np.array(h['sp']),1e-9);ul,us=U.min(0),np.maximum(np.ptp(U,axis=0),1e-6)
        b=np.round(np.clip((P-lo)/sp,0,1)*65535).astype('<u2').tobytes()+np.round((e*.5+.5)*65535).astype('<u2').tobytes()+np.round((U-ul)/us*65535).astype('<u2').tobytes()+np.round(np.clip(C,0,1)*255).astype('u1').tobytes();b+=b'\0'*(-len(b)%4)+F.astype('<u4').tobytes()
        h['parts'].append(dict(m='title',n=len(P),i=int(F.size),u=[float(x) for x in(*ul,*us)]));ps.append(b)
    write(i,h,ps,tail);return B,Q
def singles(i,B,Q,cat):   # the books that come out of a set keep their titles
    from scipy.optimize import linear_sum_assignment
    K=[r for r in (cat.get(i) or {}).get('sp',[])];D=np.array([[abs(b['c'][0]-x)+abs(b['c'][1]-(abs(b['L'][1])*b['h']+abs(b['W'][1])*b['t'])/2-y) for b in B] for _,x,y,z in K]);done={}
    for a,b in zip(*linear_sum_assignment(D)):
        if D[a,b]<.02 and K[a][0] not in done:done[K[a][0]]=Q[b];letter(K[a][0],Q[b],B[b]['ink'])
    return done
def name(q):
    t,a,_=(STRIP if q[0]=='s' else LABEL)[q[1]];return t.replace('-\n','').replace('\n',' '),a
# what the game says about one book: whole title, whole name, where and when. In the order of STRIP and LABEL
FULL="""Jane Eyre|Charlotte Brontë|England, 1847
Pride and Prejudice|Jane Austen|England, 1813
Treasure Island|Robert Louis Stevenson|Scotland, 1883
Little Women|Louisa May Alcott|United States, 1868
The Secret Garden|Frances Hodgson Burnett|1911
Walden|Henry David Thoreau|United States, 1854
Frankenstein|Mary Shelley|England, 1818
The Time Machine|H. G. Wells|England, 1895
Emma|Jane Austen|England, 1815
Wuthering Heights|Emily Brontë|England, 1847
Leaves of Grass|Walt Whitman|United States, 1855
Around the World in Eighty Days|Jules Verne|France, 1873
Alice’s Adventures in Wonderland|Lewis Carroll|England, 1865
The Age of Innocence|Edith Wharton|United States, 1920
Heidi|Johanna Spyri|Switzerland, around 1880
Black Beauty|Anna Sewell|England, 1877
Persuasion|Jane Austen|England, 1817
A Room of One’s Own|Virginia Woolf|England, 1929
The Souls of Black Folk|W. E. B. Du Bois|United States, 1903
Dracula|Bram Stoker, from Ireland|1897
The Importance of Being Earnest|Oscar Wilde, from Ireland|a play first seen in 1895
The Decoration of Houses|Edith Wharton and Ogden Codman|United States, 1897
The Seven Lamps of Architecture|John Ruskin|England, 1849
On Architecture|Vitruvius|Rome, about 2,000 years ago
On the Origin of Species|Charles Darwin|England, 1859
A Doll’s House|Henrik Ibsen|Norway, 1879
The Cherry Orchard|Anton Chekhov|Russia, 1904
Eugene Onegin|Alexander Pushkin|Russia, 1833
Cyrano de Bergerac|Edmond Rostand|France, 1897
I Am a Cat|Natsume Sōseki|Japan, 1905
The Pillow Book|Sei Shōnagon|Japan, around the year 1000
The Home and the World|Rabindranath Tagore|India, 1916
Shakuntala|Kālidāsa|India, about 1,600 years ago
Dom Casmurro|Machado de Assis|Brazil, 1899
Azul…|Rubén Darío, from Nicaragua|1888
Tevye the Dairyman|Sholem Aleichem|stories in Yiddish, begun in the 1890s
The Tale of Kiều|Nguyễn Du|Vietnam, early 1800s
The Nine Cloud Dream|Kim Man-jung|Korea, 1600s
The Interesting Narrative|Olaudah Equiano|his own life story, 1789
Poems|Emily Dickinson|United States, 1890
Sonnets|William Shakespeare|England, 1609
Hamlet|William Shakespeare|England, around 1600
Romeo and Juliet|William Shakespeare|England, 1590s
A Midsummer Night’s Dream|William Shakespeare|England, 1590s
Fables|Aesop|ancient Greece
Meditations|Marcus Aurelius|Rome, about 1,850 years ago
The Republic|Plato|Greece, about 2,400 years ago
Elements|Euclid|about 2,300 years ago
Gulliver’s Travels|Jonathan Swift, from Ireland|1726
Rip Van Winkle|Washington Irving|United States, 1819
My Ántonia|Willa Cather|United States, 1918
The Awakening|Kate Chopin|United States, 1899
The Wind in the Willows|Kenneth Grahame|England, 1908
Through the Looking-Glass|Lewis Carroll|England, 1871
Kidnapped|Robert Louis Stevenson|Scotland, 1886
The Great Gatsby|F. Scott Fitzgerald|United States, 1925
Narrative of the Life of Frederick Douglass|Frederick Douglass|United States, 1845
The Forest Song|Lesya Ukrainka|Ukraine, 1911
Silas Marner|George Eliot|England, 1861
The Metamorphoses|Ovid|Rome, about 2,000 years ago
Moby-Dick|Herman Melville|United States, 1851
Don Quixote|Miguel de Cervantes|Spain, 1605
War and Peace|Leo Tolstoy|Russia, 1869
Les Misérables|Victor Hugo|France, 1862
The Odyssey|Homer|ancient Greece
The Iliad|Homer|ancient Greece
Great Expectations|Charles Dickens|England, 1861
David Copperfield|Charles Dickens|England, 1850
Middlemarch|George Eliot|England, 1871
Anna Karenina|Leo Tolstoy|Russia, 1878
The Tale of Genji|Murasaki Shikibu|Japan, about 1,000 years ago
Shahnameh, the Book of Kings|Ferdowsi|Persia, about 1,000 years ago
The Arabian Nights|many storytellers|gathered over hundreds of years
The Three Musketeers|Alexandre Dumas|France, 1844
The Count of Monte Cristo|Alexandre Dumas|France, 1844
The Aeneid|Virgil|Rome, about 2,000 years ago
Ivanhoe|Walter Scott|Scotland, 1819
Faust|Johann Wolfgang von Goethe|Germany, 1808
The Voyage of the Beagle|Charles Darwin|England, 1839
Dream of the Red Chamber|Cao Xueqin|China, 1700s
Little Dorrit|Charles Dickens|England, 1857
Principia|Isaac Newton|England, 1687
Gilgamesh|nobody knows who|Mesopotamia, about 4,000 years ago
Kalevala|Elias Lönnrot, from old songs|Finland, 1835
Twenty Thousand Leagues Under the Sea|Jules Verne|France, 1870
Household Management|Isabella Beeton|England, 1861
Daniel Deronda|George Eliot|England, 1876
The Moonstone|Wilkie Collins|England, 1868
The Four Books of Architecture|Andrea Palladio|Italy, 1570
North and South|Elizabeth Gaskell|England, 1855
Fairy Tales|Hans Christian Andersen|Denmark, from 1835 on
Poems on Various Subjects|Phillis Wheatley, from Boston|1773""".split('\n')
def table(of):   # site/books.json: what the game says when one book is picked
    F=[x.split('|') for x in FULL];assert len(F)==NS+NL and all(len(x)==3 for x in F);p=R+'site/books.json';o=json.load(open(p))['of'] if os.path.exists(p) else {};o.update({k:list(q) for k,q in of.items() if q})
    for f,(t,a,_) in zip(F,STRIP+LABEL):   # both lists tell of the same book
        w=lambda s:set(re.sub(r"[^\w ]",'',s.replace('-\n','').replace('\n',' ').lower()).split());assert w(t)-{'leagues','20000'}<=w(f[0])|{'the','of','poems','monte','beagle'} and (not a or w(a)&w(f[1])),(f,t,a)
    json.dump(dict(s=F[:NS],l=F[NS:],of=o),open(p,'w'),separators=(',',':'),ensure_ascii=False)
if __name__=='__main__':
    if sys.argv[1:]==['atlas']:atlas();sys.exit()
    cat={e['id']:e for e in json.load(open(R+'site/catalog.json'))};L=BOOKS if sys.argv[1:]==['all'] else [i for i in sys.argv[1:] if i in BOOKS];of={}
    for i in L:
        B,Q=letter(i);print(i,len(B),'books',sum(q is not None for q in Q),'titles',end='; ')
        if cat.get(i,{}).get('sp'):
            for k,q in singles(i,B,Q,cat).items():of[k]=q;print(k,q and name(q),end=', ')
    print()
    table(of)
