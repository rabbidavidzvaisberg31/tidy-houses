"""The house list of the showroom: the same sections as the walk-in hall, each from the smallest home to the largest -> written into web/index.html between the SHOW marks.
The size is the floor area of the rooms indoors, cellars and attics counted, measured in the baked house."""
import json,zlib,struct,re
import showplan as sp
OPEN=('grdn','prk','club')   # mostly under the open sky: ordered by their lots, without a floor area
def area(h):
    b=zlib.decompress(open(f'site/{h}.bin','rb').read());k=struct.unpack('<I',b[:4])[0];R=json.loads(b[4:4+k])['rooms']
    return sum((r['hi'][0]-r['lo'][0])*(r['hi'][2]-r['lo'][2]) for r in R if r.get('out') is None)
def table():
    T=[]
    for n,L in [(s[0],s[3]) for s in sp.SECT]+[('On the water',sp.BOATS)]:
        A={h:sum(area(q) for q in(('pent','penta','pentb','pentc','pentd') if h=='pent' else ('hoop','hoopa','hoopb','hoopc') if h=='hoop' else (h,))) for h in L if h not in OPEN}
        r=sorted(A,key=A.get)
        if n=='Community goods':r=['grdn','prk']+[h for h in r if A[h]<2000]+['club']+[h for h in r if A[h]>=2000]
        T.append([n,[[h,round(A.get(h,0))] for h in r]])
    return T
if __name__=='__main__':
    f='web/index.html';s=open(f).read();new=json.dumps(table(),separators=(',',':'),ensure_ascii=False).replace('"',"'")
    s2,k=re.subn(r'/\*SHOW\*/.*?/\*END\*/',lambda m:'/*SHOW*/'+new+'/*END*/',s,flags=re.S);assert k==1
    if s2!=s:open(f,'w').write(s2)
    T=table();print('house list:',sum(len(a[1]) for a in T),'places in',len(T),'sections')
