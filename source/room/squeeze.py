"""Packs the published files again as tightly as the format allows: python3 squeeze.py [cores]. Nothing in them changes; done files are remembered and skipped."""
import os,sys,json,zlib,glob
from multiprocessing import Pool
import deflate
L='squeeze.json'
def one(f):
    st=os.stat(f);b=open(f,'rb').read()
    if b[:1]!=b'\x78':return f,0,0,0
    try:r=zlib.decompress(b)
    except zlib.error:return f,0,0,0
    q=deflate.zlib_compress(r,12);assert zlib.decompress(q)==r
    if len(q)<len(b)*.997:
        t=f+'.tmp';open(t,'wb').write(q);os.replace(t,f);os.utime(f,ns=(st.st_atime_ns,st.st_mtime_ns))   # its age stays, so nothing is made anew for it
    else:q=b
    return f,len(q),st.st_mtime_ns,len(b)-len(q)
if __name__=='__main__':
    D=json.load(open(L)) if os.path.exists(L) else {}
    F=[f for f in glob.glob('site/h_*.bin')+glob.glob('site/items/*.bin') if D.get(f)!=[os.path.getsize(f),os.stat(f).st_mtime_ns]];F.sort(key=os.path.getsize,reverse=True);s=0
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as p:
        for i,(f,n,m,w) in enumerate(p.imap_unordered(one,F,4)):
            s+=w
            if m:D[f]=[n,m]
            if i%500==499:json.dump(D,open(L,'w'))
    json.dump({k:v for k,v in D.items() if os.path.exists(k)},open(L,'w'));print('squeezed',len(F),'files, saved',s>>20,'MB')
