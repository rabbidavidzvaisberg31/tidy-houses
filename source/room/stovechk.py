"""What is over and beside every stove: windows, cabinets, shelves on its wall"""
import json,zlib,sys,math,re
from kitchk import ST
C={e['id']:e for e in json.load(open('site/catalog.json'))}
def load(h):
    b=zlib.decompress(open(f'site/{h}.bin','rb').read());n=int.from_bytes(b[:4],'little');return json.loads(b[4:4+n]),json.load(open(f'site/start_{h}.json'))
def stoves(h):
    H,J=load(h)
    for k,q in enumerate(H['rooms']):
        if q['out'] is not None and q['out'] is not False and q['out'] not in(None,):continue
        for r in J['i']:
            e=C.get(r[1])
            if not e or e['k'] in'wc' or not re.search('kitch|galley|cook|living|great',q['id']+q['n'],re.I) or not ST(e) or e['s'][0]<.4 or e['s'][1]<.8 or e['id']=='sl_ovn' or not all(q['lo'][a]-.1<=r[3][a]<=q['hi'][a]+.1 for a in(0,1,2)):continue
            if re.search('heat|wood stove|pellet|parlor|cylinder|fireplace|firepl|box stove',e['n'],re.I) and e['g']!='Kitchen':continue
            w={0:0,1:1,2:2,3:3}[round((r[4]%(2*math.pi))/(math.pi/2))%4];ax=0 if w%2==0 else 2;yield H,J,k,q,r,e,w,ax
if __name__=='__main__':
    for h in sys.argv[1:] or [x['id'] if isinstance(x,dict) else x for x in json.load(open('site/houses.json'))]:
        for H,J,k,q,r,e,w,ax in stoves(h):
            u=r[3][ax];wl=q['lo' if w<2 else 'hi'][2-ax];d=abs(r[3][2-ax]-wl)-e['s'][2]/2;fl=q['lo'][1]
            W=[(round(x[2]-u,2),round(x[3]-u,2),x[4],x[5]) for x in H['win'] if x[0]==k and x[1]==w and x[2]<u+.6 and x[3]>u-.6]
            V=[(C[o[1]]['id'],o[0],round(o[3][ax]-u,2),C[o[1]]['s'][0],round(o[3][1]-fl,2),C[o[1]]['s'][1]) for o in J['i'] if o[1] in C and C[o[1]]['k']=='w' and abs(o[3][2-ax]-wl)<.45 and abs(o[3][ax]-u)<1.3 and 1<o[3][1]-fl<q['hi'][1]-fl]
            print(f"{h:7}{r[0]:5} {e['id']:8}{q['id']:8}wall{w} ceil {q['hi'][1]-fl:.2f} gap {d:.2f} H {e['s'][1]} win {W} | {V}")
