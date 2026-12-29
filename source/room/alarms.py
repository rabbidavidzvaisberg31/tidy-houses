"""Smoke, heat and carbon monoxide alarms, and something to put a kitchen fire out, in every house: python3 alarms.py [house ...]
A smoke alarm in every bedroom and on every level's hall, a combined one by the furnace, a heat alarm in the kitchen and garage, a carbon monoxide alarm on every level. Run once, after any change of the rooms; it leaves out what is there already."""
from fixlib import *
import sys,re,numpy as np
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
CL=re.compile(r'alarm|smoke detector|carbon monoxide',re.I)
NO=re.compile(r'elevator|closet|dress|wardrobe|bath|wash|toilet|powder|linen|pantry|passage|cloak|laundry|nook$|water room',re.I)
BED=re.compile(r'\bbed|bunk|cabin$|sleeping|guest room|kids|small tent|children|loft$',re.I);KIT=re.compile(r'kitch|galley',re.I);MEC=re.compile(r'furnace|boiler|engine|machine|heater|power room|plant room|utility|mechanical',re.I)
HALL=re.compile(r'hall|landing|foyer|entry|entrance|stair|lobby|passage|gallery|lounge|living|den|studio|library|cinema|movie|workshop|one-room|salon|cab$|nature|greenhouse|games|cellar',re.I)
def mesh(h):
    b=zlib.decompress(open(f'site/{h}.bin','rb').read());n=int.from_bytes(b[:4],'little');H=json.loads(b[4:4+n]);o=4+n;T=[]
    for p in H['parts']:
        P=np.frombuffer(b[o:o+p['v']*12],'<f4').reshape(-1,3);o+=p['v']*24;F=np.frombuffer(b[o:o+p['i']*4],'<u4').reshape(-1,3);o+=p['i']*4;T.append(P[F])
    T=np.concatenate(T).astype('f4');s=rs.EmbreeScene();TriangleMesh(s,T);return s,H
def hit(s,o,d,far=30):
    q=s.run(np.array(o,'f4').reshape(-1,3),np.tile(np.array(d,'f4'),(len(o),1)),output=1);return np.where(q['primID']>=0,q['tfar'],far)
def run(h):
    s,H=mesh(h);f=Fix(h,H);f.group();R=f.R;old=[r for r in f.L if r[1] in C and CL.search(C[r[1]]['n'])]
    inn=lambda q,p,m=.1:all(q['lo'][a]-m<=p[a]<=q['hi'][a]+m for a in(0,2)) and q['lo'][1]-.1<=p[1]<=q['hi'][1]+.4
    def top(k,x,z):   # flat clear ceiling here? its height
        o=[(x+a,R[k]['lo'][1]+1.0,z+b) for a,b in((0,0),(.13,0),(-.13,0),(0,.13),(0,-.13))];y=1+hit(s,o,(0,1,0))
        return y[0] if y.max()-y.min()<.012 and y.max()<9 else None
    def spot(k,want=None):
        q=R[k];lo,hi=q['lo'],q['hi'];cx,cz=want or((lo[0]+hi[0])/2,(lo[2]+hi[2])/2);O=[(r,C[r[1]]) for r in f.L if r[1] in C and inn(q,r[3],.3)];P=[]
        nx=max(int((hi[0]-lo[0]-.6)/.16),1);nz=max(int((hi[2]-lo[2]-.6)/.16),1)
        for i in range(nx+1):
            for j in range(nz+1):
                x,z=lo[0]+.3+(hi[0]-lo[0]-.6)*i/nx,lo[2]+.3+(hi[2]-lo[2]-.6)*j/nz
                if hi[0]-lo[0]<.7:x=(lo[0]+hi[0])/2
                if hi[2]-lo[2]<.7:z=(lo[2]+hi[2])/2
                P.append((abs(math.hypot(x-cx,z-cz)-(.0 if want else .55)),x,z))
        for d,x,z in sorted(P):
            y=top(k,x,z)
            if y is None or abs(y-(hi[1]-lo[1]))>.05 or y<1.85:continue   # the game hangs ceiling pieces at the room's own height
            bad=0
            for r,e in O:
                w=max(e['s'][0],e['s'][2])/2
                if e['k']=='c':
                    if math.hypot(r[3][0]-x,r[3][2]-z)<w+.32:bad=1;break
                else:
                    t=r[3][1]+(e['s'][1]/2 if e['k']=='w' else e['s'][1]) if not e.get('up') else 99
                    if t>hi[1]-.3 and math.hypot(r[3][0]-x,r[3][2]-z)<w+.2:bad=1;break
            if not bad:return x,z
    def wall(k,hgt,size,near=None):   # a free bit of wall: height of its middle above the floor
        q=R[k];lo,hi=q['lo'],q['hi'];P=[]
        for w in range(4):
            a,b=(lo[0],hi[0]) if w%2==0 else (lo[2],hi[2])
            for i in range(int((b-a-.5)/.12)+1):
                u=a+.25+i*.12;x,z=(u,lo[2] if w==0 else hi[2]) if w%2==0 else (lo[0] if w==1 else hi[0],u);n=((0,1),(1,0),(0,-1),(-1,0))[w]
                if near and math.hypot(near[0]-x,near[1]-z)<.85:continue
                P.append((math.hypot(near[0]-x,near[1]-z) if near else -min(u-a,b-u),w,u,x,z,n))
        for d,w,u,x,z,n in sorted(P,key=lambda p:p[0]):
            e=.09;o=[(x+n[0]*.5+(a if w%2==0 else 0),lo[1]+hgt+c,z+n[1]*.5+(0 if w%2==0 else a)) for a in(-size[0]/2-.03,0,size[0]/2+.03) for c in(-size[1]/2-.03,0,size[1]/2+.03)];t=hit(s,o,(-n[0],0,-n[1]))
            if abs(t-.5).max()>.02:continue
            bad=0
            for r in f.L:
                e=C.get(r[1])
                if not e or not inn(q,r[3],.3):continue
                c,g=abs(math.cos(r[4])),abs(math.sin(r[4]));ex,ez=(e['s'][0]*c+e['s'][2]*g)/2,(e['s'][0]*g+e['s'][2]*c)/2;y0=r[3][1]-lo[1]-(e['s'][1]/2 if e['k']=='w' else e['s'][1] if e['k']=='c' else 0)
                if y0-.04<hgt+size[1]/2 and (hgt-size[1]/2<y0+e['s'][1]+.04 or e.get('up')) and abs(r[3][0]-x)<ex+(size[0]/2 if w%2==0 else .12) and abs(r[3][2]-z)<ez+(size[0]/2 if w%2 else .12):bad=1;break
            if not bad:
                for D in H['doors']:   # not where an open door would cover it
                    if k in(D['a'],D['b']) and (D['wa'] if D['a']==k else D['wb'])==w and D['p']-.12<u<D['q']+.12:bad=1
            if not bad:return w,u
    def has(k,rx=CL):return any(inn(R[k],r[3]) and rx.search(C[r[1]]['n']) for r in f.L if r[1] in C)
    def smoke(k,i,t=None,want=None):
        p=spot(k,want)
        if p:f.ceil(i,k,p[0],p[1],t);return 1
        hh=R[k]['hi'][1]-R[k]['lo'][1];w=wall(k,min(hh-.25,2.15),(.15,.15))
        if w:f.onwall('sm_wal' if i!='ht_alm' else 'sm_wal',k,w[0],w[1],min(hh-.25,2.15));return 1
        print('   no place',h,R[k]['id'],i)
    lv={};new=h in NEW
    for k,q in enumerate(R):
        if q['out'] in(None,False):lv.setdefault(round(q['lo'][1]/.9) if h!='splt' else round(q['lo'][1]*2),[]).append(k)
    fuel=lambda k:any(inn(R[k],r[3]) and re.search(r'furnace|boiler|water heater|cookstove|wood stove|tiny cast-iron|fireplace|gas range|gas heater|hearth|cooker|generator',C[r[1]]['n'],re.I) and 'electric' not in C[r[1]]['n'].lower() for r in f.L if r[1] in C)
    for l,K in lv.items():
        nm=lambda k:R[k]['n'];co=[]
        for k in K:
            q=R[k];n=nm(k);a=(q['hi'][0]-q['lo'][0])*(q['hi'][2]-q['lo'][2])
            if has(k):continue
            if KIT.search(n) or q['id'] in('kitchen','garage') or 'arage' in n:smoke(k,'ht_alm')
            elif BED.search(n) and a>3.4:smoke(k,'sm_slm' if new else 'smokd')
        hall=[k for k in K if HALL.search(nm(k)) and not BED.search(nm(k)) and not NO.search(nm(k)) and not KIT.search(nm(k)) and not MEC.search(nm(k))]
        hall.sort(key=lambda k:(not re.search(r'hall|landing|foyer|entr|lobby|stair',nm(k),re.I)))
        if hall and not has(hall[0]):smoke(hall[0],'sm_com')
        elif not hall and not any(has(k) for k in K):
            k=max(K,key=lambda k:(R[k]['hi'][0]-R[k]['lo'][0])*(R[k]['hi'][2]-R[k]['lo'][2]));smoke(k,'sm_com')
        for k in K:
            if MEC.search(nm(k)) and not has(k):smoke(k,'sm_com')
        # carbon monoxide: low on a wall of the level's hall or living room
        if not any(re.search('carbon',C[r[1]]['n'],re.I) and C[r[1]]['k']=='w' and any(inn(R[k],r[3]) for k in K) for r in f.L if r[1] in C):
            c=[k for k in hall if fuel(k)]+[k for k in hall] or K
            for k in c:
                w=wall(k,.45,(.09,.14))
                if w:f.onwall('co_plg',k,w[0],w[1],.45);break
        for k in K:
            if KIT.search(nm(k)) and not any(inn(R[k],r[3]) and re.search('extinguisher|fire blanket',C[r[1]]['n'],re.I) for r in f.L if r[1] in C):
                st=[r for r in f.L if r[1] in C and inn(R[k],r[3]) and re.search(r'\bstove|range|cookstove|kitchen with two burn',C[r[1]]['n'],re.I) and not re.search('hood',C[r[1]]['n'],re.I)]
                w=wall(k,1.42,(.20,.38),(st[0][3][0],st[0][3][2]) if st else None)
                if w:f.onwall('fr_blk',k,w[0],w[1],1.42)
    f.save()
NEW='beach pomo factory cargo yach hbot van tent camper bunkr seven splt eigh tiny ranch'.split()
if __name__=='__main__':
    for h in sys.argv[1:] or [x['id'] if isinstance(x,dict) else x for x in json.load(open('site/houses.json'))]:run(h)
