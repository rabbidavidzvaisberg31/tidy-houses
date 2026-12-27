"""The sharper surfaces for the high picture quality: the same recipes as mats.py and fin.py, from 2048-dot originals -> hdout/ (copied to site/hd by build.sh)"""
import re,ast,os,sys,numpy as np; from PIL import Image
os.makedirs('hdout',exist_ok=True);D,NS=2048,1024
im=lambda n,k,S:np.asarray(Image.open(f'tx2/{n}_{k}.jpg').convert('RGB').resize((S,S),Image.LANCZOS)).astype(np.float32)/255
def sv(a,p,q,c):Image.fromarray(np.clip(a*255+.5,0,255).astype('u1')).save(f'hdout/{p}.jpg',quality=q,subsampling=c,optimize=True)
def normal(k,n):a=im(n,'n',NS);r=im(n,'a',NS)[:,:,1];sv(np.stack([a[:,:,0],a[:,:,1],r],2),k+'_n',84,0)
def fabric(k,n,kind,gain=1.):
    d=im(n,'d',D)**2.2
    if kind=='f':l=d@np.array([.3,.59,.11]);l=l/l.mean();l=np.clip(1+(l-1)*(.8 if k!='wall' else .5),.25,1.9)*.62;d=np.repeat(l[:,:,None],3,2)
    elif kind=='w':d=d*gain*(np.array([1.05,1,.93]) if k=='floor0' else 1)
    sv(d**(1/2.2),k+'_d',80,2);normal(k,n)
def photo(id,n,g,src,rep,gain=1,sat=1,flat=None,**k):
    d=im(src,'d',D)**2.2;l=(d@[.3,.59,.11])[...,None];d=l+(d-l)*sat
    if flat:d=np.repeat(np.clip(1+(l/l.mean()-1)*flat,.2,1.5)*.72,3,2)
    sv((d*gain)**(1/2.2),id+'_d',80,2);normal(id,src)
if __name__=='__main__':
    T=eval(re.search(r'^T=(dict\(.*?\)\))$',open('mats.py').read(),re.S|re.M)[1]);done=[]
    for k,v in T.items():fabric(k,v[0],v[2],v[3] if len(v)>3 else 1.);done.append(k)
    WH=PT=CP=WP=None
    for f in sorted(os.listdir('.')):
        if not re.match(r'(fin|mats)\d*\.py$',f) or f=='mats.py':continue
        for n in ast.parse(open(f).read()).body:
            c=getattr(n,'value',None)
            if isinstance(c,ast.Call) and getattr(c.func,'id','')=='photo':eval(ast.unparse(c));done.append(c.args[0].value)
    for k in done:   # the same picture as before, only sharper?
        for q in'dn':
            f=f'site/mats/{k}_{q}.jpg'
            if not os.path.exists(f):print('no',f);continue
            a,b=(np.asarray(Image.open(p).convert('RGB').resize((64,64),Image.BOX)).astype(float) for p in(f,f'hdout/{k}_{q}.jpg'));e=np.abs(a-b).mean()
            if e>5:print(k,q,'differs by',round(e,1))
    print(len(done),'surfaces',round(sum(os.path.getsize('hdout/'+f) for f in os.listdir('hdout'))/1e6,1),'MB')
