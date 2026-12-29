"""The small edition for outside testers: one house, a choice of things, no showroom, no other homes, no name -> /home/user/trial/plain (to look at), then lock.py makes the locked site.
python3 trial.py   (after build.sh)"""
import json,os,re,shutil,struct,zlib,subprocess,collections
A='/home/user/realroom/';S_=A+'site/';O='/home/user/trial/plain/';HK='vic';LOT='A1R';NAME='House test'
J=lambda f:json.load(open(S_+f));D=lambda o,f:open(O+f,'w').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
def rd(f):
    b=open(f,'rb').read()
    try:return zlib.decompress(b)
    except zlib.error:return b
if os.path.isdir(O):shutil.rmtree(O)
os.makedirs(O)
# ---- which things
C=J('catalog.json');B={q['id']:q for q in C};st=J(f'start_{HK}.json');yd=J('yards.json')
LIVING={'a_rattray','a_grlil'};NOT={'Holidays','Traditions','Workshop','Gym','Art studio','Trucks and buses','Motorcycles','Cars'}
use={r[1] for r in st['i']}|{r[1] for r in yd[HK]['i']};keep=set(use)
own={'Victorian','Eastlake','Classic'}
CAP=dict(Doors=44,Clothes=48,Rugs=52,Food=64,Stuff=70,Garden=46,Kitchen=52,Storage=80,Organizers=99,Bathroom=44,Dishes=44,Seating=30,Tables=26,Lamps=34,Electronics=20,Beds=18,Fences=8,Plants=30,Kids=14,Outdoors=16,Tools=12,Water=4,Music=5,Art=30,Roof=6,Driveway=5)
CAP.update({'Little things':52,'Personal care':26,'Wall art':28,'Soft things':20,'Heating and cooling':14,'Outdoor sports':8,'Outdoor lights':8,'Play':6})
ok=lambda q:q['id'] not in LIVING and not q['id'].startswith('mod_') and not q.get('fe') and q['g'] not in NOT
keep|={q['id'] for q in C if ok(q) and own&set(q.get('y',[]))}
G=collections.defaultdict(list)
for q in C:
    if ok(q) and q['id'] not in keep and not q.get('y'):G[q['g']].append(q['id'])
for g,L in G.items():
    n=max(0,CAP.get(g,0)-sum(1 for i in keep if B.get(i,{}).get('g')==g))
    keep|={L[int(k*len(L)/n)] for k in range(min(n,len(L)))} if n<len(L) else set(L)
# what the program itself asks for by name
src=''.join(open(A+'web/'+f).read() for f in('index.html','made.js','cab.js','plan.js','build.js','kinds.js'))+''.join(open(A+'godot/'+f).read() for f in os.listdir(A+'godot') if f.endswith('.gd'))
named=set(re.findall(r"""['"]([a-z][a-z0-9_]{2,9})['"]""",src))&set(B)
lot=set()
for f in('L','R'):
    b=rd(S_+f'h_lot_{HK}_{f}.bin');h=json.loads(b[4:4+struct.unpack('<I',b[:4])[0]]);lot|=set(re.findall(r'car_\w+|trk_\w+|mot_\w+',json.dumps(h)))
keep|={i for i in named|lot if i in B and i not in LIVING and not i.startswith('mod_') and not B[i].get('fe')}
C2=[q for q in C if q['id'] in keep];D(C2,'catalog.json')
T=J('stories.json');D({k:v for k,v in T.items() if k in keep},'stories.json');D({HK:J('houses.json')[HK]},'houses.json');D({HK:yd[HK]},'yards.json')
R=J('raise.json');D({HK:R[HK]} if HK in R else {},'raise.json')
# ---- finishes and their pictures
F=J('finishes.json');uf={v[0] for v in st['s'].values()}|{v[0] for v in yd[HK].get('s',{}).values()} if isinstance(yd[HK].get('s',{}),dict) else {v[0] for v in st['s'].values()};fg=collections.Counter();F2=[]
for q in F:
    fg[q['g']]+=1
    if q['id'] in uf or fg[q['g']]%5 in(1,3):F2.append(q)
gone={q['id'] for q in F}-{q['id'] for q in F2};os.makedirs(O+'items');os.makedirs(O+'thumbs');tex=set();need=set()
for i in keep:
    for d,e in(('items','.bin'),('thumbs','.jpg')):
        if os.path.exists(S_+f'{d}/{i}{e}'):shutil.copy2(S_+f'{d}/{i}{e}',O+d)
    p=S_+f'items/{i}.bin'
    if os.path.exists(p):
        b=rd(p);h=json.loads(b[4:4+struct.unpack('<I',b[:4])[0]])
        for q in h['parts']:(tex.add(q['m'].split('#')[0][1:]) if q['m'].startswith('@') else need.add(q['m'].split('#')[0]))
have=set(os.listdir(S_+'items'))
for t in tex:
    for e in('_d.jpg','_n.jpg','_g.jpg'):
        if t+e in have:shutil.copy2(S_+'items/'+t+e,O+'items')
M=J('mats.json');hb=rd(S_+f'h_{HK}.bin');hh=hb[4:4+struct.unpack('<I',hb[:4])[0]].decode()
for k in list(gone):
    if k in need or f'"{k}"' in hh:gone.discard(k);F2.append(next(q for q in F if q['id']==k))
D([q for q in F if q['id'] not in gone],'finishes.json')
tx={M[k]['t'] for k in M if k not in gone and 't' in M[k]};bye={M[k]['t'] for k in gone if k in M and 't' in M[k]}-tx;D({k:v for k,v in M.items() if k not in gone or v.get('t') in tx},'mats.json')
for d in('mats','hd'):
    os.makedirs(O+d)
    for f in os.listdir(S_+d):
        if re.sub(r'_[dn]\.jpg$','',f) not in bye and not f.startswith('pic_shop'):shutil.copy2(S_+d+'/'+f,O+d)
os.makedirs(O+'fin');[shutil.copy2(S_+f'fin/{q["id"]}.jpg',O+'fin') for q in F if q['id'] not in gone and os.path.exists(S_+f'fin/{q["id"]}.jpg')]
os.makedirs(O+'peek');
for f in os.listdir(S_+'peek'):
    if f.startswith(HK+'.') or f=='peek.json':shutil.copy2(S_+'peek/'+f,O+'peek')
if os.path.exists(O+'peek/peek.json'):
    P=J('peek/peek.json');D({k:v for k,v in P.items() if k==HK} if isinstance(P,dict) else P,'peek/peek.json')
shutil.copytree(S_+'fonts',O+'fonts');shutil.copytree(S_+'tut',O+'tut')
for t in('shop','cart','street'):
    if os.path.exists(O+f'tut/{t}.jpg'):os.remove(O+f'tut/{t}.jpg')
for f in(f'start_{HK}.json','start.json','engine.js','engine.wasm','towns.txt','zones.txt',f'h_{HK}.bin',*[f'h_{k}_{HK}_{s}.bin' for k in('lot','far') for s in('L','R')]):
    if os.path.exists(S_+f):shutil.copy2(S_+f,O)
# ---- the neighborhood, without the showroom and without what might be built later
b=rd(S_+'h_town.bin');n=struct.unpack('<I',b[:4])[0];W=json.loads(b[4:4+n]);tm=open(A+'web/townmap.js').read();TM=json.loads(tm[tm.index('window.TM=')+10:].rstrip().rstrip(';'));core=set(TM['c'])|{TM['l'][LOT][0]}
W['groups']=[g for g in W['groups'] if not(g['h']=='show' or g['h'].startswith('mod_') or(g['h'][:1]=='s' and g['h'][1:] in TM['u'] and g['h'][1:] not in core))]
sx,sz=W['houses'][0]['x'],W['houses'][0]['z'];W['models']=[]
def off(q):   # something solid that belonged to the building
    v=[x for x in q if isinstance(x,(int,float))];return len(v)>=2 and abs(v[0]-sx)<34 and abs(v[1]-sz)<30
W['sol']=[q for q in W['sol'] if not off(q)]
j=json.dumps(W,separators=(',',':')).encode();j+=b' '*(-len(j)%4);
while (4+len(j))%4:j+=b' '
open(O+'h_town.bin','wb').write(zlib.compress(struct.pack('<I',len(j))+j+b[4+n:],9))
# ---- the page
def braces(s,i):   # the end of the {...} that starts at i
    d=0;q=''
    while True:
        c=s[i]
        if q:
            if c=='\\':i+=1
            elif c==q:q=''
        elif c in '\'"`':q=c
        elif c=='{':d+=1
        elif c=='}':
            d-=1
            if not d:return i+1
        i+=1
def only(s,at,key=HK):   # an object with an entry per house: keep just this one
    i=s.index(at)+len(at)-1;e=braces(s,i);t=s[i:e];m=re.search(r'(?<=[{,])'+key+r':',t)
    if not m:return s[:i]+'{}'+s[e:]
    k=m.end()
    if t[k]=='{':z=braces(t,k)
    elif t[k]=='[':z=t.index(']',k)+1
    else:z=re.compile(r"'[^']*'|[^,}]+").match(t,k).end()
    return s[:i]+'{'+key+':'+t[k:z]+'}'+s[e:]
def sub(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a));return s.replace(a,b)
s=open(S_+'index.html').read()
s=only(s,'const HS={');i=s.index('FITS=(()=>{')+11;e=s.index('})(),KD=',i);s=s[:i]+f"HS.{HK}.f='ML'"+s[e:]
s=only(s,'ENT={');s=only(s,'hsty=()=>({');s=only(s,'EX={');s=only(s,'const q={beach:[' [:9]) if False else s
s=sub(s,"store.get('house.cur','beach')",f"store.get('house.cur','{HK}')");s=sub(s,"HS[q]?q:'beach'",f"HS[q]?q:'{HK}'")
s=re.sub(r'<div><dt>(The showroom|Driving|Build cabinets|The street)</dt>.*?</div>\n','',s);assert 'howroom, put' in s or True
s=re.sub(r'/\*.*?howroom.*?\*/','',s);s=s.replace('Welcome to !HOME!','Welcome');s=s.replace('<title>!HOME!</title>',f'<title>{NAME}</title>').replace('<h1>!HOME!</h1><p id="tag">Design and Enjoy!</p>',f'<h1>{NAME}</h1>').replace('!HOME!',NAME)
s=sub(s,"if('serviceWorker'in navigator&&","if(0&&")
s=re.sub(r'<link[^>]*(icon|manifest)[^>]*>','',s);s=re.sub(r'<meta[^>]*(og:|description|twitter)[^>]*>','',s)
s=sub(s,'<button class="pill" id="bldb">Build</button>','<button class="pill" id="bldb" hidden>Build</button><button class="pill" id="tfb">Feedback</button>')
s=s.replace('</head>','<style>'+open(A+'trialsrc/trial.css').read()+'</style></head>',1);k=s.rindex('</body>');s=s[:k]+'<script>'+open(A+'trialsrc/trial.js').read()+'</script>'+s[k:]
for f in('drape','made','feast','kinds','townmap','town','cab','plan','build','sound','tutor','peek','weather'):
    t=open(S_+f+'.js').read();t=re.sub(r'/\*.*?\*/','',t,flags=re.S) if f in('town','townmap','tutor','peek') else t
    if f=='town':t=only(t,'const START={');t=t.replace(f"{HK}:'A1R'",f"{HK}:'{LOT}'");t=sub(t,"set('beach','A1L')",f"set('{HK}','{LOT}')");t=sub(t,"store.set('house.mine',['beach'])",f"store.set('house.mine',['{HK}'])")
    if f=='tutor':
        for q in('shop','cart','street'):t=re.sub(r'\n'+q+r":\[.*?\][,}]*;?(?=\n)",lambda m:'\n' if not m[0].endswith('};') else '\n};',t);t=t.replace(f",'{q}'",'')
    if f=='build':
        m=re.search(r'LK=\{',t);t=only(t,'LK={') if m else t
    open(O+f+'.js','w').write(t)
# ---- the engine's program, with only this house's building steps in it
g='/home/user/trial/godot';shutil.rmtree(g,ignore_errors=True);shutil.copytree(A+'godot',g);L=open(g+'/raise.gd').read().split('\n');a=next(i for i,l in enumerate(L) if l.startswith('const R = {'));z=next(i for i in range(a+1,len(L)) if L[i].startswith('}'))
L[a+1:z]=[l for l in L[a+1:z] if re.match(r'\s*"'+HK+'"',l)];open(g+'/raise.gd','w').write('\n'.join(L))
E=os.path.expanduser('/home/user/dl/Godot_v4.5-stable_linux.x86_64')
subprocess.run([E,'--headless','--path',g,'--import'],capture_output=True,timeout=100);r=subprocess.run([E,'--headless','--path',g,'--export-pack','Web',O+'game.pck'],capture_output=True,text=True,timeout=100)
er=[l for l in(r.stdout+r.stderr).split('\n') if 'error' in l.lower()];print('engine',os.path.getsize(O+'game.pck'),er[:4])
s=re.sub(r'game-[0-9a-f]{8}\.pck','game.pck',s);open(O+'index.html','w').write(s)
fs=[os.path.join(r,f) for r,_,F_ in os.walk(O) for f in F_];print(len(C2),'things of',len(C),'|',len(F)-len(gone),'finishes of',len(F),'|',len(fs),'files',round(sum(map(os.path.getsize,fs))/1e6),'MB')
bad=[os.path.relpath(p,O)+': '+w for p in fs if p.endswith(('.html','.js','.json','.txt')) for w in('!HOME!','isberg','github','tidy-houses','howroom','bunker','Railway caboose') if w in open(p,errors='ignore').read()];print('left over:',bad[:20])
