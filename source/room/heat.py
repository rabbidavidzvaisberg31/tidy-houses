"""Heating in every room, of the kind that suits the house: python3 heat.py [--write] [house ...]
Radiators where a boiler stands, warm-air grilles where there is a furnace, wall units where there is neither. Rooms with a fire or stove of their own are left as they are.
Its pieces have numbers from 70001 up, and are taken out and set anew each time. Run after any start_*.py"""
import re;import json,sys,glob,math,zlib,os,importlib,vault
import numpy as np
_a=sys.argv;src=open('clash.py').read();sys.argv=['x','none'];exec(src[:src.index("SK=")]);sys.argv=_a
NOT='acout bfan codet smokd exting emetr gmetr epanl epanl_o hoodc hoodk hoodp hoodu usink wsoft ptank wheat1 wheat2 tankl tu_bel tu_bsk tu_too th_log gr_fen gw_fen dehum humid purif spout kfan dfanb dfanm pfan bxfan ky_jiz ductr winac ap_hos ap_shf'.split()
RAD=['radcl','radc','radcs']
def rad(t=None):return dict(big=[(i,t) for i in RAD],mid=[('radc',t),('radcs',t)],small=[('radcs',t)])
def one(*i):return dict(big=list(i),mid=list(i),small=list(i))
IV,DK,SV,BZ='#f2efe6','#2b2c2e','#8d9a8c','#b58a4a'
AC=dict(big=[('minis',None),('baseb',None)],mid=[('minis',None),('baseb',None),('regis',None)],small=[('minis',None),('regvi',None),('regis',None)])
KIND=dict(andal=AC,barca=rad(),castle=rad(DK),deco=rad(),factory=rad(DK),glas=rad(),greek=rad(),lhouse=rad(),singa=AC,baire=AC,auck=AC,sanaa=AC,gonda=one(('baseb',None)),haiti=AC,haban=AC,beij=AC,hanok=AC,lagos=AC,telav=AC,scot=rad(),thai=AC,sydn=rad(),pueb=AC,djen=AC,hanoi=AC,nasr=AC,gyre=AC,gyrea=AC,gyreb=AC,gyrec=AC,oasis=AC,cairo=AC,levan=one(('je_htr',None)),jord=one(('je_htr',None)),stak=AC,tokyo=AC,marin=AC,queen=AC,persi=AC,tashk=AC,hoop=AC,hoopa=AC,hoopb=AC,hoopc=AC,havel=AC,himal=one(('baseb',None)),colon=rad(),cape=rad(),onda=one(('minis',None)),recre=one(('regis',None)),libr=rad(DK),svalb=rad(),torf=rad(),dacha=one(('baseb',None)),pent=rad(),penta=rad(),pentb=rad(),pentc=rad(),pentd=rad(),cotta=rad(),mill=rad(),octa=rad(),sheph=None,cabo=one(('regis',None)),afram=one(('regis',None)),sanfr=rad(),earth=one(('regis',None)),dome=one(('regis',None)),dutch=rad(),cresc=rad(),chato=rad(),bavar=rad(),bohem=rad(),calco=one(('regis',None)),neco=rad(),farmh=rad(),neocl=rad(),venez=rad(),montr=rad(),wald=one(('wd_hrt',None)),club=one(('regis',None)),sailb=one(('regis',None)),jer=AC,grdn=one(('baseb',None)),prk=one(('baseb',None)),splt=one(('regis',None)),yach=one(('regis',None)),van=one(('regis',None)),camper=one(('regis',None)),tent=None,hbot=rad(),bunkr=None,sovi=rad(),mobil=one(('regis',None)),eigh=one(('regis',None)),bauh=rad(),swah=AC,palaf=one(('baseb',None)),finca=AC,spanish=rad(BZ),chalet=rad(),paris=rad(),school=rad(),vic=rad(BZ),villa=rad(),
 beach=one(('regis',None)),craft=one(('regvi',None),('regis',None)),brown=one(('bs_reg',None)),kyoto=AC,lodge=one(('regvi',None)),pomo=one(('regis',None)),prair=one(('pr_rad',None),('radcs',DK),('regvi',None)),
 ranch=dict(big=[('basel',None),('baseb',None),('regis',None)],mid=[('baseb',None),('regis',None)],small=[('regis',None)]),seven=dict(big=[('basel',None),('baseb',None),('regis',None)],mid=[('baseb',None),('regis',None)],small=[('regis',None)]),
 riad=AC,cargo=AC,shot=dict(big=[('no_htr',None)],mid=[('no_htr',None)],small=[('regvi',None)]),tiny=AC,treeh=one(('baseb',None)),tudor=one(('regvi',None)),vien=one(('regvi',None)))
SKIP=('l0','l1','l2','l3','l9','closet','cl','closet2','closet3','gcloset','onecl','twocl','threecl','topcl','pantry','foot','stair','box','garage','drive','lamp','watch','cloak','nook','bay','bayu','bayb','stg','stu','cst')
YAW=[0,math.pi/2,math.pi,-math.pi/2]
def hdr(h):b=zlib.decompress(open(f'site/{h}.bin','rb').read());n=int.from_bytes(b[:4],'little');return json.loads(b[4:4+n])
def run(h,write):
    f=f'site/start_{h}.json';J=json.load(open(f));J['i']=[r for r in J['i'] if not 70000<r[0]<71001];I=J['i'];H=hdr(h);R=H['rooms'];uid=70000;note=[];PL=importlib.import_module(h).PLAN if os.path.exists(h+'.py') else {}
    B=[(r,box(r)) for r in I if r[1] in C]
    for k,r in enumerate(R):
        if r.get('out') or r['id'] in SKIP or k in (H.get('lift') or {}).get('cells',()) or (h=='dome' and r['id'] in('great','main','loft','two','green')) or (h,r['id']) in(('levan','cel'),('levan','mech'),('jord','low'),('jord','kit'),('jord','bath'),('jord','store'),('castle','cellar'),('sanfr','landv'),('dacha','pre'),('dacha','wash'),('dacha','steam'),('pentd','sst'),('pentc','bclo'),('colon','cold'),('cape','jam'),('baire','zag'),('baire','lav')) or (h[:4]=='gyre' and re.match(r'(lh|lc|st|s|tc|fe|fu|fh|fb|fx|wh|wb|eh|eb)\d*$|(mech|hall0|stor|tnk|work|mail|pas|wc1|bik|snow|sau|chg|lib|pan|wc10|astr)$',r['id'])) or (h[:4]=='hoop' and re.match(r'(lh|lc|st|s|sl|we|wp|wb|wt|ee|ep|eb|et|nar)\d*$|(mech|stor|rec|mail|gwc|cor|wc2|pasw|pase|sky|wash|salt|ice|bat7)$',r['id'])) or (h=='tokyo' and r['id'][:2] not in('l2','l3','l4','l5','s2','s3','s4','s5','wa','sa')):continue   # wine likes the cold
        lo,hi=r['lo'],r['hi'];w,d=hi[0]-lo[0],hi[2]-lo[2];area=w*d
        inr=[(a,b) for a,b in B if lo[0]-.3<=a[3][0]<=hi[0]+.3 and lo[2]-.3<=a[3][2]<=hi[2]+.3 and lo[1]-.2<=a[3][1]<=hi[1]+.3]
        if any(C[a[1]]['g']=='Heating and cooling' and a[1] not in NOT for a,b in inr) and area<45:continue
        if area<2.4 or KIND[h] is None:continue   # (a tent: stoves only)
        vl=(PL.get('vault') or {}).get(k);ov=[(a,q) for q in PL.get('over',()) if k in q[:2] for a in range(4) if abs([lo[2]-R[q[0]+q[1]-k]['hi'][2],lo[0]-R[q[0]+q[1]-k]['hi'][0],R[q[0]+q[1]-k]['lo'][2]-hi[2],R[q[0]+q[1]-k]['lo'][0]-hi[0]][a])<.3]   # a curved ceiling, and the openings into the next room high up
        n=1 if area<34 else 2;size='small' if area<7 else 'mid' if area<20 else 'big';done=[]
        zone=[]   # kept free: doorways and the way through them, stairs
        for q in H['doors']:
            for s,wl in((q['a'],q['wa']),(q['b'],q['wb'])):
                if s!=k:continue
                p0,p1=q['p']-.12,q['q']+.12;h_=max(2.1,q['h']+.06)   # nothing hangs in front of the opening
                zone.append((p0,lo[2]-1,p1,lo[2]+.7,h_) if wl==0 else (lo[0]-1,p0,lo[0]+.7,p1,h_) if wl==1 else (p0,hi[2]-.7,p1,hi[2]+1,h_) if wl==2 else (hi[0]-.7,p0,hi[0]+1,p1,h_))
        for s in H.get('stairs') or []:
            if s['a']==k:zone.append((s['x0']-.05,s['z0']-.3,s['x1']+.05,s['z1']+.3))
            if r['id'][:2]=='sw' and k in(s['a'],s['b']):zone.append((s['x0']-1.05,s['z0']-.3,s['x1']+1.05,s['z1']+.3))   # the landings of a service stair stay clear
            if s['b']==k:q=s.get('well') or [s['x0'],s['x1'],s['z0'],s['z1']];zone.append((q[0]-.1,q[2]-.1,q[1]+.1,q[3]+.1))
        for _ in range(n):
            best=None
            for rank,(i,t) in enumerate(([('towlw',None)] if KIND[h] is AC and ('bath' in r['id'] or r['id']=='shower') else [])+KIND[h][size]+([('towlw',None)] if 'bath' in r['id'] else [])):
                e=C[i];ew,eh,ed=e['s'];wall=e['k']=='w';flat=eh<.05;off=.10 if flat else .03 if i[:4]!='base' else .004
                cy=hi[1]-lo[1]-.36 if i=='minis' else 1.2 if i=='towlw' else .42 if wall else 0;y0,y1=(cy-eh/2,cy+eh/2) if wall else (0,eh)
                for wl in range(4):
                    ax=0 if wl in(0,2) else 2;L0,L1=lo[ax]+.12+ew/2,hi[ax]-.12-ew/2;sd=np.array(r['sides'][wl],float) if r.get('sides') else None   # a round room: along the bent wall
                    if sd is not None:L0,L1=sd[0,5]+.25+ew/2,sd[-1,5]-.25-ew/2;on_=lambda l,j:float(np.interp(l,sd[:,5],sd[:,j]))
                    if L1<L0:continue
                    wins=[q for q in H['win'] if q[0]==k and q[1]==wl]
                    for c in np.arange(L0,L1+1e-6,.05):
                        if sd is not None:l_=c;c=on_(l_,0)
                        if vl and i=='minis':   # below the curve, along the whole length of the unit
                            cy=min(hi[1]-lo[1]-.36,min(float(vault.top(vl['p'],*((g,f_) if ax==0 else (f_,g)))) for g in(c-ew/2,c,c+ew/2) for f_ in((lo[2-ax]+.2,lo[2-ax]+.02) if wl<2 else (hi[2-ax]-.2,hi[2-ax]-.02)))-lo[1]-.09-eh/2,3.2);y0,y1=cy-eh/2,cy+eh/2
                            if cy<1.75:continue
                        if any(a==wl and q[2]-.05<c+ew/2 and q[3]+.05>c-ew/2 and q[4]<lo[1]+y1+.05 and q[5]>lo[1]+y0-.05 for a,q in ov):continue   # nothing in front of a railing
                        if any(q[2]-.04<c+ew/2 and q[3]+.04>c-ew/2 and q[4]<y1+.03 and q[5]>y0-.03 for q in wins) and not flat:continue
                        dep=off+ed/2 if not wall else ed/2;o=2-ax;P=[0,0,0];P[ax]=c;P[o]=lo[o]+dep if wl<2 else hi[o]-dep;yaw=YAW[wl]
                        if sd is not None:
                            n_=np.array([on_(l_,3),on_(l_,4)]);n_/=np.hypot(*n_);p_=np.array([on_(l_,1),on_(l_,2)]);dep+=max(0.,*[float((np.array([on_(l_+e*ew/2,1),on_(l_+e*ew/2,2)])-p_)@n_) for e in(-1,1)]);P[0],P[2]=p_+n_*dep;yaw=math.atan2(*n_)
                        a0,a1=(c-ew/2,c+ew/2);b0,b1=P[o]-ed/2,P[o]+ed/2;q=(a0,b0,a1,b1) if ax==0 else (b0,a0,b1,a1)
                        if sd is not None:hx,hz=[abs(math.cos(yaw))*g/2+abs(math.sin(yaw))*k_/2 for g,k_ in((ew,ed),(ed,ew))];q=(P[0]-hx,P[2]-hz,P[0]+hx,P[2]+hz)
                        if any(z[0]<q[2] and z[2]>q[0] and z[1]<q[3] and z[3]>q[1] and y0<([*z,2.1][4]) for z in zone):continue
                        cs,sn=math.cos(yaw),math.sin(yaw);A=(np.array([P[0],P[2]]),np.array([cs,-sn]),np.array([sn,cs]),ew/2+.03,ed/2+(.03 if not flat else .02),lo[1]+y0,lo[1]+max(y1,.03))
                        if any(C[a[1]]['g']!='Doors' and (b is None and np.hypot(a[3][0]-P[0],a[3][2]-P[2])<ew/2+.1 or b is not None and min(A[6],b[6]+(.02 if C[a[1]]['g']=='Rugs' and flat else -.012))-max(A[5],b[5]-.0)>0 and pen(A,b)>0) for a,b in inr):continue
                        # a fan heater or radiator wants air in front
                        front=(A[0]+A[2]*(ed/2+.14),A[1],A[2],ew/2*.6,.10,A[5]+.02,A[6]);blocked=not flat and any(C[a[1]]['g']!='Doors' and b is not None and min(front[6],b[6])-max(front[5],b[5])>.05 and pen(front,b)>0 for a,b in inr)
                        near=min([abs(c-(q[2]+q[3])/2) for q in wins if q[4]>=y1-.02 or flat] or [9]);s=-rank*3-(1.6+.25*abs(c-(lo[ax]+hi[ax])/2) if near>8 else .5*near)-(2.5 if blocked else 0)
                        if i=='minis':s=-rank*3-.35*abs(c-(lo[ax]+hi[ax])/2)-(0 if ax==0 or w>d else .3)
                        for D in done:s-=max(0,4-math.dist(D,P))*1.5
                        if best is None or s>best[0]:best=(s,i,t,P,yaw,wl,cy,A)
            if best is None:
                if not done:   # no wall or floor to spare: a vent in the ceiling
                    cl=[b for a,b in inr if b is not None and C[a[1]]['k']=='c' or a[3][1]>hi[1]-.6 and b is not None];g=[(x,z) for x in np.arange(lo[0]+.4,hi[0]-.39,.1) for z in np.arange(lo[2]+.4,hi[2]-.39,.1) if all(np.hypot(b[0][0]-x,b[0][1]-z)>.35+max(b[3],b[4]) for b in cl) and not any(z_[0]<x<z_[2] and z_[1]<z<z_[3] for z_ in zone if z_[0]>=lo[0] and z_[2]<=hi[0])]
                    if g:x,z=min(g,key=lambda q:abs(np.hypot(q[0]-(lo[0]+hi[0])/2,q[1]-(lo[2]+hi[2])/2)-.8));uid+=1;I.append([uid,'cvent',None,[round(float(x),4),round(hi[1],4),round(float(z),4)],0,[0,0,0,1],0,-1])
                    else:note.append(r['id'])
                break
            s,i,t,P,yaw,wl,cy,A=best;uid+=1;wall=C[i]['k']=='w';row=[uid,i,t,[round(float(P[0]),4),round(lo[1]+cy,4),round(float(P[2]),4)],yaw,[0,math.sin(yaw/2),0,math.cos(yaw/2)],0,wl if wall else -1]
            I.append(row);b=box(row);B.append((row,b));inr.append((row,b));done.append(P)
    print(f"{h:8s}",' '.join(f"{r[1]}" for r in I if r[0]>70000).replace(' ',','),'| no room for one in:',' '.join(note) or '-')
    json.dump(J,open(f if write else f'/tmp/claude-0/s/865137171667/scratchpad/heat_{h}.json','w'),separators=(',',':'))
for h in [a for a in sys.argv[1:] if a[0]!='-'] or list(KIND):run(h,'--write' in sys.argv)
