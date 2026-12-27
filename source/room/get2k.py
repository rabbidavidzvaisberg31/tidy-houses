"""Fetches 2048-dot versions of the free (CC0) Poly Haven surfaces the game uses -> tx2/ ; only for the high picture quality"""
import json,os,re,concurrent.futures as F; from get import g
N=sorted({re.sub('_[dna].jpg$','',f) for f in os.listdir('tx')})
def one(n):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}'))
        for k,o in (('Diffuse','d'),('nor_gl','n'),('arm','a')):
            p=f'tx2/{n}_{o}.jpg'
            if k in f and not os.path.exists(p):open(p,'wb').write(g(f[k]['2k']['jpg']['url']))
        return n
    except Exception as e:return 'ERR '+n+repr(e)[:80]
if __name__=='__main__':
    with F.ThreadPoolExecutor(6) as x:r=list(x.map(one,N));print(len(r),[i for i in r if i[:3]=='ERR'])
