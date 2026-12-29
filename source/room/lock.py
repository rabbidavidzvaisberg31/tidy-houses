"""Locks the testers' edition: every file is encrypted, each tester's personal code opens it until a date. Nothing secret is kept here: the master key and the list of codes lie in the folder given, outside every repository.
lock.py new N YYYY-MM-DD   N new codes, good until the end of that day
lock.py off 17             tester 17's code stops working, and all files get a new key
lock.py until YYYY-MM-DD [17 ...]   another end date, for all or for these
lock.py build              plain/ -> site/"""
import sys,os,json,hashlib,hmac,gzip,base64,secrets,shutil,datetime,random
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
W=os.environ.get('TRIAL','/home/user/trial/');K=W+'secret.json';SRC=os.path.dirname(os.path.abspath(__file__))+'/trialsrc/';AB='23456789ABCDEFGHJKMNPQRSTUVWXYZ';IT=600000
b64=lambda b:base64.b64encode(b).decode();code=lambda:'-'.join(''.join(secrets.choice(AB) for _ in range(4)) for _ in range(3))
end=lambda d:int(datetime.datetime.fromisoformat(d+'T23:59:59+00:00').timestamp()*1000)+12*3600*1000   # to the end of that day everywhere in the Americas
D=json.load(open(K)) if os.path.exists(K) else dict(mk=secrets.token_hex(32),salt=secrets.token_hex(16),t=[])
def keep():
    json.dump(D,open(K+'.new','w'),indent=1);os.chmod(K+'.new',0o600);os.replace(K+'.new',K)
def build():
    P,O=W+'plain/',W+'site/';mk=bytes.fromhex(D['mk']);ek=hashlib.sha256(b'files'+mk).digest();ak=hashlib.sha256(b'names'+mk).digest();A=AESGCM(ek);os.makedirs(O+'f',exist_ok=True);old=set(os.listdir(O+'f'));L={};size=0
    def put(p,b,z):
        h=hmac.new(ak,p.encode()+b'\0'+b,hashlib.sha256).digest();n=h[:20].hex()
        if n not in old:c=gzip.compress(b,9,mtime=0) if z else b;open(O+'f/'+n,'wb').write(h[20:32]+A.encrypt(h[20:32],c,None))
        return n
    for r,_,fs in os.walk(P):
        for f in fs:
            p=os.path.relpath(r+'/'+f,P);b=open(r+'/'+f,'rb').read();z=0 if f.rsplit('.',1)[-1] in('jpg','png','woff2','webp','mp3','ogg') or b[:1]==b'\x78' else 1;L[p]=[put(p,b,z),z]
    m=put('*',json.dumps(L,sort_keys=True,separators=(',',':')).encode(),1);T=[]
    for q in D['t']:
        if q.get('off'):continue
        d=hashlib.pbkdf2_hmac('sha256',q['code'].replace('-','').encode(),bytes.fromhex(D['salt']),IT,64);iv=secrets.token_bytes(12);T.append((d[32:48].hex(),b64(iv+AESGCM(d[:32]).encrypt(iv,json.dumps(dict(n=q['n'],until=end(q['until']),k=b64(ek))).encode(),None))))
    random.SystemRandom().shuffle(T);json.dump(dict(v=1,salt=b64(bytes.fromhex(D['salt'])),it=IT,m=m,t=dict(T)),open(O+'k.json','w'),separators=(',',':'))
    now={x[0] for x in L.values()}|{m};[os.remove(O+'f/'+n) for n in old-now]
    shutil.copy(SRC+'gate.html',O+'index.html');shutil.copy(SRC+'sw.js',O+'sw.js');os.makedirs(O+'play',exist_ok=True)
    G='<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Private test</title><body style="font:17px sans-serif;padding:24px">Nothing here.<script>var p=location.pathname,i=p.indexOf("/play/");if(i>=0)location.replace(p.slice(0,i+1))</script>'
    open(O+'play/index.html','w').write(G);open(O+'404.html','w').write(G);open(O+'robots.txt','w').write('User-agent: *\nDisallow: /\n');open(O+'.nojekyll','w').close()
    print(len(L),'files',round(sum(os.path.getsize(O+'f/'+n) for n in now)/1e6),'MB, codes that work:',len(T))
a=sys.argv[1:] or ['build']
if a[0]=='new':
    n=max([q['n'] for q in D['t']],default=0);D['t']+=[dict(n=n+i+1,code=code(),until=a[2]) for i in range(int(a[1]))];keep()
elif a[0]=='off':
    for q in D['t']:
        if str(q['n']) in a[1:]:q['off']=True
    D['mk']=secrets.token_hex(32);keep()
elif a[0]=='until':
    for q in D['t']:
        if len(a)<3 or str(q['n']) in a[2:]:q['until']=a[1]
    keep()
build()
