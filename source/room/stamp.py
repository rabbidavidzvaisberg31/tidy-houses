"""Fingerprints of every file the game may ask for (sums.txt), and the build's own number in the page: python3 stamp.py
Run by build.sh and again by publish.sh, since items and pictures are often remade after the last build."""
import os,re,hashlib,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'site'));P='index.html';s=open(P).read();pack=re.search(r'game-[0-9a-f]{8}\.pck',s)[0]
C={}
try:C=json.load(open('../.sums'))
except Exception:pass
L=[]
def add(f):
    st=os.stat(f);k=[st.st_size,st.st_mtime_ns];c=C.get(f)
    if not c or c[:2]!=k:c=C[f]=k+[hashlib.sha1(open(f,'rb').read()).hexdigest()[:9]]
    L.append(f+' '+c[2])
for f in sorted(os.listdir('.')):
    if os.path.isfile(f) and (f==pack or re.fullmatch(r'(h_\w+\.bin|\w+\.json|(engine|made|kinds|drape|feast|cab|plan|build|sound|weather|tutor|ideas|keys|peek|town|townmap)\.\w+|(towns|zones|LICENSES|PRIVACY)\.txt)',f)):add(f)
for d in('items','thumbs','mats','hd','fin','fonts','shop','tut','peek'):
    if os.path.isdir(d):
     for f in sorted(os.listdir(d)):add(d+'/'+f)
t='\n'.join(L);v=hashlib.sha1((t+(open('../web/index.html').read() if os.path.exists('../web/index.html') else '')).encode()).hexdigest()[:8];open('sums.txt','w').write(t);json.dump(C,open('../.sums','w'))
s=re.sub(r"__VER__|(?<=\?v=)[0-9a-f]{8}(?=['\"`])|(?<=\{v:')[0-9a-f]{8}(?=')",v,s);open(P,'w').write(s);print('build',v,len(L),'files',len(t)//1000,'KB')
