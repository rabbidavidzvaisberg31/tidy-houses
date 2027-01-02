"""Light switches by the doors and outlets along the walls, in every house with electricity: python3 plates.py [house ...]
Finds bare, flat wall by feeling along the baked house, keeps clear of what hangs there, and writes 'sw' into the start file:
{m: material, r: [[kind, room, wall, x, y, z, yaw] ...]}, kind 0 switch, 1 outlet with slots, 2 round outlet, 3 square outlet. Run again after walls or doors change."""
import sys,json,math,re,os
from fixlib import C
from alarms import mesh,hit
NO={'wald','tent','prk','grdn'}
EU={'sanaa','gonda','haban','beij','hanok','hanoi','djen','nasr','andal','oasis','cairo','jord','levan','persi','tashk','hoop','hoopa','hoopb','hoopc','svalb','torf','dacha','villa','paris','vien','barca','venez','dutch','chalet','bavar','chato','bohem','finca','bauh','sovi','jer','telav','riad','castle','greekx','mill','cargo'};BR={'onda'};IND={'himal','havel'};UK={'singa','lagos','scot','gyre','gyrea','gyreb','gyrec','cresc','cotta','sheph'}
MAT={'brass':'gyre gyrea gyreb gyrec vic brown paris vien barca neocl greek chato bohem castle cresc sanfr octa tudor montr venez libr','steel':'recre glas calco factory yach sailb bunkr camper hoop hoopa hoopb hoopc marin tokyo stak','black':'scot cargo pomo'}
ADD={'baire':[(0,9,1,3.12,5.75,-3.72,1.571)],'haiti':[(0,19,1,1.42,1.1,5.72,1.571),(0,20,1,1.42,5.1,5.72,1.571)],'jord':[(0,1,2,.08,1.58,0.,3.142)],'beij':[(0,12,1,-3.08,1.1,7.85,1.571),(0,13,1,.02,1.1,7.75,1.571),(0,10,3,-5.32,1.1,7.85,-1.571)]}   # switches where no door asks for one: kind, room, wall, x, y, z, turn
HIDE={'cairo':[(7,1)]}   # a switch the lining of an arch would cover
MOVE={'pueb':[(7,2,.67,1.40)],'levan':[(1,3,-1.43,-2.80)],'himal':[(13,0,-.93,-2.17)],'persi':[(13,2,3.12,3.74)]}
FIN={h:m for m,L in MAT.items() for h in L.split()}
SKIP=re.compile(r'elevator|closet|dress|wardrobe|pantry|cupboard|lamp room|lantern|cap$|root|wine|passage|crawl',re.I);WET=re.compile(r'bath|powder|toilet|wash|shower|sauna|steam|plunge|pool',re.I);KIT=re.compile(r'kitch|galley',re.I)
N=((0,1),(1,0),(0,-1),(-1,0))
def run(h):
    s,H=mesh(h);J=json.load(open(f'site/start_{h}.json'));R=H['rooms'];IT=[]
    for r in J['i']:
        e=C.get(r[1])
        if not e or e['k'] in 'dc':continue
        c,g=abs(math.cos(r[4])),abs(math.sin(r[4]));w,hh,d=e['s'];off=d/2 if e['k']=='w' else 0
        x,z=r[3][0]+math.sin(r[4])*off,r[3][2]+math.cos(r[4])*off;y=r[3][1]-(hh/2 if e['k']=='w' else 0);IT.append((x-(w*c+d*g)/2,x+(w*c+d*g)/2,y,y+hh+(3 if e.get('up') else 0),z-(w*g+d*c)/2,z+(w*g+d*c)/2))
    rnd=lambda q:any(k in q for k in('sides','rd','round'))
    def clear(x,y,z,n,a=.06,b=.08,d=.12):
        X0,X1=sorted((x-abs(n[1])*a,x+abs(n[1])*a));Z0,Z1=sorted((z-abs(n[0])*a,z+abs(n[0])*a));X0,X1=min(X0,x+n[0]*d),max(X1,x+n[0]*d);Z0,Z1=min(Z0,z+n[1]*d),max(Z1,z+n[1]*d)
        return not any(i[0]<X1 and i[1]>X0 and i[4]<Z1 and i[5]>Z0 and i[2]<y+b and i[3]>y-b for i in IT)
    def feel(ox,oz,y,n,far,lim=.12):   # the wall seen from here straight ahead: spot and turn, or nothing if it is not flat
        t=(-n[1],n[0]);A=(-.05,0,.05);B=(-.075,0,.075);D=hit(s,[(ox+t[0]*a,y+b,oz+t[1]*a) for a in A for b in B],(n[0],0,n[1]));m=[D[i*3:i*3+3].mean() for i in range(3)]
        if abs(m[1]-far)>lim or D.max()>9 or lim<.5 and m[1]-far>.035:return   # (what lies back is glass, or a niche)
        k=(m[2]-m[0])/.1
        if abs(k)>.9:return
        if max(abs(D[i*3+j]-(m[1]+k*A[i])) for i in range(3) for j in range(3))>.009:return
        d=D.min() if abs(k)<.02 else m[1];nx,nz=-n[0]+t[0]*k,-n[1]+t[1]*k;l=math.hypot(nx,nz);return ox+n[0]*d,oz+n[1]*d,nx/l,nz/l
    W5=lambda i,w,u,y:any(q[0]==i and q[1]==w and q[2]-.07<u<q[3]+.07 and q[4]-.1<y<q[5]+.1 for q in H.get('win') or [])   # on a window
    def open_(i,x,y,z):   # in a doorway of this room: a door will stand there
        for q in H['doors']:
            if i not in(q['a'],q['b']):continue
            u,v=(x,z) if q['wa']%2==0 else (z,x)
            if q['p']-.1<u<q['q']+.1 and abs(v-q['at'])<.45 and y<R[i]['lo'][1]+q['h']+.1:return True
        return False
    def side(i,x,z):   # the quarter of a bent wall that this spot belongs to
        r=R[i];lo,hi=r['lo'],r['hi'];return min(range(4),key=lambda w:abs((z,x,z,x)[w]-(lo[2],lo[0],hi[2],hi[0])[w]))
    out=[];cnt={};DO=[]
    for q in H['doors']:
        for i,w,j in((q['a'],q['wa'],q['b']),(q['b'],q['wb'],q['a'])):
            if i<0 or R[i].get('out') is not None:continue
            o=j<0 or R[j].get('out') is not None;DO.append((-2 if o else 0,-(q['q']-q['p']) if not q.get('way') else 9,i,w,q))
    PL=[]
    for a,b,i,w,q in sorted(DO,key=lambda v:v[:4]):
        r=R[i]
        if cnt.get(i,0)>=(1 if (r['hi'][0]-r['lo'][0])*(r['hi'][2]-r['lo'][2])<14 else 2):continue
        n=N[w];y=r['lo'][1]+1.2;dep=(r['hi'][2]-r['lo'][2]) if w%2==0 else (r['hi'][0]-r['lo'][0]);b0=min(.8,dep*.45);ok=None;P=q['p'],q['q'];W=[r['lo'][2],r['lo'][0],r['hi'][2],r['hi'][0]][w]
        for e in range(10):
            for u in(P[1]+.17+e*.045,P[0]-.17-e*.045):
                lo,hi=(r['lo'][0],r['hi'][0]) if w%2==0 else (r['lo'][2],r['hi'][2])
                if u<lo+.08 or u>hi-.08 or W5(i,w,u,1.2):continue
                ox,oz=(u,W+n[1]*b0) if w%2==0 else (W+n[0]*b0,u);f=feel(ox,oz,y,(-n[0],-n[1]),b0,.7 if rnd(r) else .12)
                if f and not open_(i,f[0],y,f[1]) and clear(f[0],y,f[1],(f[2],f[3])) and all(math.hypot(f[0]-v[3],f[1]-v[5])>.9 or v[1]!=i for v in PL):ok=f;break
            if ok:break
        if ok:PL.append([0,i,side(i,ok[0],ok[1]) if rnd(r) else w,ok[0],y,ok[1],math.atan2(ok[2],ok[3])]);cnt[i]=cnt.get(i,0)+1
    kd=2 if h in EU or h=='marin' else 1 if h=='tokyo' else 3 if h in UK else 4 if h in BR else 5 if h in IND else 6 if h in('queen','sydn','auck') else 1
    for i,r in enumerate(R):
        if r.get('out') is not None or SKIP.search(r['n']):continue
        lo,hi=r['lo'],r['hi'];wet,kit=WET.search(r['n']),KIT.search(r['n']);area=(hi[0]-lo[0])*(hi[2]-lo[2]);most=1 if wet or area<7 else 3 if area<16 else 4 if area<30 else 6
        if wet and re.search('sauna|steam|plunge|pool|shower',r['n'],re.I):continue
        ys=[1.12] if wet else [1.12,.33] if kit else [1.1] if lo[1]<-1 and re.search('mech|furnace|cellar|laundry|stor|work',r['n'],re.I) else [.33];have=[]
        for y0 in ys:
            c=[]
            if rnd(r):
                cx,cz=(lo[0]+hi[0])/2,(lo[2]+hi[2])/2
                for k in range(48):
                    g=k*math.tau/48;n=(math.sin(g),math.cos(g));d=hit(s,[(cx,lo[1]+y0,cz)],(n[0],0,n[1]))[0]
                    if d<9:c.append((k%6,-1,cx+n[0]*(d-.4),cz+n[1]*(d-.4),n,.4))
            else:
                for w in range(4):
                    a,b=(lo[0],hi[0]) if w%2==0 else (lo[2],hi[2]);W=[lo[2],lo[0],hi[2],hi[0]][w];n=N[w];dep=(hi[2]-lo[2]) if w%2==0 else (hi[0]-lo[0]);bk=min(.5,dep*.45)
                    for e in range(int((b-a-.4)/.1)+1):
                        u=a+.2+e*.1;p=(u-a)%1.8;W5(i,w,u,y0) or c.append((abs(p-.6)+(0 if b-a>1.4 else 1),w,*((u,W+n[1]*bk) if w%2==0 else (W+n[0]*bk,u)),(-n[0],-n[1]),bk))
            for _,w,ox,oz,n,bk in sorted(c,key=lambda v:v[0]):
                if len(have)>=(most if y0<1 or wet or not kit else 2):break
                f=feel(ox,oz,lo[1]+y0,n,bk)
                if not f or open_(i,f[0],lo[1]+y0,f[1]) or not clear(f[0],lo[1]+y0,f[1],(f[2],f[3])) or any(math.hypot(f[0]-v[3],f[1]-v[5])<(1.0 if kit else 2.2) for v in have) or any(v[0]==0 and v[1]==i and abs(v[4]-lo[1]-y0)<.16 and math.hypot(f[0]-v[3],f[1]-v[5])<.14 for v in PL):continue
                have.append([kd,i,side(i,f[0],f[1]) if rnd(r) else w,f[0],lo[1]+y0,f[1],math.atan2(f[2],f[3])])
        PL+=have
    PL+=[list(v) for v in ADD.get(h,())]
    for r,w,x0,x1 in MOVE.get(h,()):   # a switch the open door would hide, set further along
        for v in PL:
            if v[0]==0 and v[1]==r and v[2]==w and abs(v[3+2*(w%2)]-x0)<.04:v[3+2*(w%2)]=x1
    PL=[v for v in PL if v[0] or (v[1],v[2]) not in HIDE.get(h,())]
    J['sw']=dict(m=FIN.get(h,'white'),r=[[v[0],v[1],v[2]]+[round(float(x),3) for x in v[3:]] for v in PL]);json.dump(J,open(f'site/start_{h}.json','w'),separators=(',',':'))
    ins=[i for i,r in enumerate(R) if r.get('out') is None];no=[R[i]['n'] for i in ins if i not in cnt and any(i in(q['a'],q['b']) for q in H['doors'])]
    print(h,len(ins),'rooms',sum(v[0]==0 for v in PL),'switches',sum(v[0]>0 for v in PL),'outlets; no switch:',', '.join(no)[:150],flush=True)
if __name__=='__main__':
    L=sys.argv[1:] or sorted(f[11:-5] for f in __import__('glob').glob('site/start_*.json'))
    for h in L:
        if h in NO or not os.path.exists(f'site/{h}.bin'):continue
        try:run(h)
        except Exception as e:print(h,'ERR',repr(e)[:200])
