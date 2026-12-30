"""Packs the game's own files smaller for the web, nothing lost: python3 pack.py <room folder>. Keeps what it made in pkd/ and only does what changed.
The page undoes it (unpk in index.html). LOOSE=1: put the files there as they are."""
import os,sys,json,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor as T
os.chdir(os.path.dirname(os.path.abspath(__file__)));R=sys.argv[1];F=sys.argv[2] if len(sys.argv)>2 else R   # F: the folder of the houses, if they lie apart
if os.stat('tools/pk.c').st_mtime>(os.stat('tools/pk').st_mtime if os.path.exists('tools/pk') else 0):subprocess.check_call('gcc -O3 -march=native -o tools/pk tools/pk.c -lz',shell=True)
ids={e['id'] for e in json.load(open('site/catalog.json'))};L=['items/'+f for f in os.listdir('site/items') if f[-4:]=='.bin' and f[:-4] in ids]+[f for f in sorted({*os.listdir(R),*os.listdir(F)}) if f[:2]=='h_' and f[-4:]=='.bin']
os.makedirs('pkd/items',exist_ok=True)
key=lambda f:'%d %d'%((s:=os.stat('site/'+f)).st_size,s.st_mtime_ns)
try:K=json.load(open('pkd/key.json'))
except Exception:K={}
def go(f):
    k=key(f)
    if K.get(f)!=k or not os.path.exists('pkd/'+f):subprocess.check_call(['tools/pk','site/'+f,'pkd/'+f]);K[f]=k
    a='pkd/'+f if not os.environ.get('LOOSE') else 'site/'+f;b=(F if f[:2]=='h_' and os.path.exists(F+'/'+f) else R)+'/'+f;x=os.stat(a)
    if not os.path.exists(b) or os.stat(b).st_size!=x.st_size or os.stat(b).st_mtime_ns!=x.st_mtime_ns:shutil.copy2(a,b)
    return os.stat('site/'+f).st_size,x.st_size
with T(4) as p:r=list(p.map(go,L))
json.dump(K,open('pkd/key.json','w'));print('packed',len(L),'files',sum(a for a,_ in r)>>20,'->',sum(b for _,b in r)>>20,'MB')
