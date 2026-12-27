"""The App Store version holds only what is our own work, public domain or openly licensed: nothing that needs a person's permission.
Run by files.sh on the copy inside ios/room. Stops the build if anything on the list is left."""
import json,os,re,hashlib,sys
os.chdir(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','room'))
OUT={'a_rattray':('artjv01',),'a_grlil':('artjv02',)}   # item: its picture files
WORDS=['jules vaisberg','rattray','grandma lil','grlil','artjv0']
dump=lambda o,f:open(f,'w').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
C=json.load(open('catalog.json'));dump([c for c in C if c['id'] not in OUT],'catalog.json')
T=json.load(open('stories.json'));[T.pop(k,None) for k in OUT];dump(T,'stories.json')
for f in os.listdir('.'):   # houses that come furnished
    if re.fullmatch(r'start\w*\.json',f) and any(k in open(f).read() for k in OUT):
        d=json.load(open(f));d['i']=[([r[0],'a_wheat']+r[2:]) if r[1] in OUT else r for r in d['i']];dump(d,f)
for d in('items','thumbs','peek','shop'):
    for f in os.listdir(d):
        if any(f.startswith(k+'.') or any(f.startswith(p) for p in P) for k,P in OUT.items()):os.remove(d+'/'+f)
L=open('LICENSES.txt').read().split('\n');L=[re.sub(r" The paintings by Jules Vaisberg[^.]*\.",'',l) for l in L if not l.startswith('Paintings by Jules Vaisberg')];open('LICENSES.txt','w').write('\n'.join(L))
R=[]   # the list of files and their fingerprints
for l in open('sums.txt').read().split('\n'):
    f=l.rsplit(' ',1)[0]
    if os.path.exists(f):R.append(f+' '+hashlib.sha1(open(f,'rb').read()).hexdigest()[:9])
t='\n'.join(R);v=hashlib.sha1(t.encode()).hexdigest()[:8];s=open('index.html').read();old=re.search(r"\{v:'([0-9a-f]{8})'",s)[1];open('index.html','w').write(s.replace(old,v));open('sums.txt','w').write(t)
bad=[]
for r,_,F in os.walk('.'):
    for f in F:
        p=os.path.join(r,f);h=f.lower()
        if f.endswith(('.json','.txt','.html','.js')):h+=open(p,encoding='utf-8',errors='ignore').read().lower()
        bad+=[p+': '+w for w in WORDS if w in h]
if bad:sys.exit('Not fit for the App Store: '+'; '.join(bad))
print('App Store version:',len(C)-len(OUT),'things, build',v)
