import json,os,sys,urllib.request as U,concurrent.futures as F
def g(u):
    for i in range(4):
        try:
            return U.urlopen(U.Request(u,headers={'User-Agent':'model-fetch/1.0'}),timeout=60).read()
        except Exception as e: err=e
    raise err
def one(n,res='1k'):
    out=f'dl/{n}'
    if os.path.exists(out+'/ok'): return n,'have'
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}'))['gltf'][res]['gltf'];os.makedirs(out,exist_ok=True)
        L=[(n+'.gltf',f['url'])]+[(k,v['url']) for k,v in f['include'].items()]
        for k,u in L:
            assert '..' not in k and not k.startswith('/')
            p=os.path.join(out,k);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(g(u))
        open(out+'/ok','w').close();return n,'ok'
    except Exception as e: return n,'ERR '+repr(e)[:90]
if __name__=="__main__":
  L=open('pick.txt').read().split()
  with F.ThreadPoolExecutor(12) as ex:
      r=list(ex.map(one,L))
  print(sum(x[1] in('ok','have') for x in r),'of',len(L));print([x for x in r if x[1][:3]=='ERR'])
