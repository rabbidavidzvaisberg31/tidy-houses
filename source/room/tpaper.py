"""A toilet paper holder beside every toilet, in the manner of the house: python3 tpaper.py [--write] [house ...]
On the nearest wall within reach of the seat, else a stand on the floor. Its pieces have numbers from 71901 up and are set anew each time. Run after heat.py and cellar.py"""
import json,sys,math
import numpy as np
_v=sys.argv;src=open('heat.py').read();sys.argv=['x','none'];exec(src[:src.index("def run(h")].replace("sys.argv=_a","sys.argv=['x','none']"));sys.argv=_v
WC='toilet hitlt ct_toil gr_toi gw_wc pm_wc bs_toi ri_toi cg_toi tu_toi th_toi sv_toi cs_toi ps_toi lh_toi ys_toi oc_hed'.split()
BR,BK,CP='#e3b968','#46464a','#cf8c66'
HOLD=dict(barca=[('bt_hold',BR)],beach=[('bt_shlf',None)],brown=[('bt_wood','#8a6a52')],cargo=[('bt_hold',CP)],castle=[('bt_wood','#c9b08c')],craft=[('bt_wood',None)],deco=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc','#e0b9ae')],factory=[('bt_shlf',BK)],glas=[('bt_wood','#5c4a40')],greek=[('bt_hold',BR)],kyoto=[('bt_wood',None),('bt_shlf',None)],chalet=[('bt_wood',None)],spanish=[('bt_hold',BR),('bt_porc',None)],finca=[('bt_wood',None)],palaf=[('bt_wood',None)],swah=[('bt_wood',None)],bauh=[('bt_porc','#e8e8e4')],eigh=[('bt_hold',None)],mobil=[('bt_hold',None)],sovi=[('bt_hold',None)],bunkr=[('bt_hold',None)],tent=[('bt_hold',None)],camper=[('bt_hold',None)],van=[('bt_hold',None)],yach=[('bt_porc','#e8e8e4')],splt=[('bt_hold',None)],hbot=[('lh_toi',None)],prk=[('bt_hold',None)],grdn=[('bt_hold',None)],jer=[('bt_wood',None)],sailb=[('bt_wood',None)],club=[('bt_hold',None)],wald=[('bt_wood',None)],montr=[('bt_wood',None)],venez=[('bt_porc','#f4efe4')],neocl=[('bt_wood','#7a4e30')],farmh=[('bt_wood','#c9b08c')],neco=[('bt_wood','#c9b08c')],calco=[('bt_porc','#e8e8e4')],bohem=[('bt_wood','#6b4630')],bavar=[('bt_wood',None)],chato=[('bt_wood','#6b4630')],cresc=[('bt_wood',None)],dutch=[('bt_porc','#f4efe4')],dome=[('bt_porc','#f4efe4')],earth=[('bt_porc','#efe9dc')],sanfr=[('bt_porc','#f4efe4')],afram=[('bt_porc','#f4efe4')],cabo=[('bt_hold',None)],sheph=[('bt_hold',None)],octa=[('bt_porc','#f4efe4')],mill=[('bt_porc','#f4efe4')],cotta=[('bt_porc','#f6f1e6')],pent=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)],penta=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)],pentb=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)],pentc=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)],pentd=[('bt_porc','#9fb39b'),('bt_porc','#2f3336'),('bt_porc',None)],dacha=[('bt_porc','#f6f1e6')],torf=[('bt_wood','#c9a878')],svalb=[('bt_porc','#eef1f2')],libr=[('bt_wood','#7a4e30')],recre=[('bt_hold','#c9ced2')],onda=[('bt_porc','#f4f2ec')],cape=[('bt_porc','#f4f2ea')],colon=[('bt_porc','#f4f2ea')],himal=[('bt_porc','#efe6d6')],havel=[('bt_wood',None)],hoop=[('bt_porc','#e9e6df'),('bt_porc','#2f3336'),('bt_porc',None)],hoopa=[('bt_porc','#e9e6df'),('bt_porc','#2f3336'),('bt_porc',None)],hoopb=[('bt_porc','#e9e6df'),('bt_porc','#2f3336'),('bt_porc',None)],hoopc=[('bt_porc','#e9e6df'),('bt_porc','#2f3336'),('bt_porc',None)],tashk=[('bt_wood',None)],persi=[('bt_wood',None)],queen=[('bt_wood',None)],marin=[('bt_porc','#e8e8e4')],tokyo=[('bt_porc','#e8e8e4')],stak=[('bt_porc','#f4f2ec')],jord=[('bt_hold',None)],levan=[('bt_hold',None)],cairo=[('bt_wood',None)],oasis=[('bt_wood',None)],gyre=[('bt_porc','#e9e6df'),('bt_porc','#c9a24a'),('bt_porc',None)],gyrea=[('bt_porc','#e9e6df'),('bt_porc','#c9a24a'),('bt_porc',None)],gyreb=[('bt_porc','#e9e6df'),('bt_porc','#c9a24a'),('bt_porc',None)],gyrec=[('bt_porc','#e9e6df'),('bt_porc','#c9a24a'),('bt_porc',None)],andal=[('bt_wood',None)],nasr=[('bt_wood',None)],hanoi=[('bt_porc',None)],djen=[('bt_wood',None)],pueb=[('bt_wood',None)],sydn=[('bt_wood',None)],thai=[('bt_wood',None)],scot=[('bt_wood','#6b4a33')],telav=[('bt_porc',None)],lagos=[('bt_wood',None)],hanok=[('bt_wood',None)],beij=[('bt_wood',None)],haban=[('bt_wood',None)],gonda=[('bt_wood','#6b4a33')],haiti=[('bt_wood','#8a5f3c')],sanaa=[('bt_wood','#6b4a33')],auck=[('bt_porc','#f4efe4')],baire=[('bt_wood',None)],singa=[('bt_wood',None)],lhouse=[('bt_porc',None),('bt_wood','#ffffff')],lodge=[('bt_wood',None)],paris=[('bt_hold',BR)],pomo=[('bt_dbl','#f2efe8'),('bt_hold','#e3b968')],prair=[('bt_wood','#8a6a52')],ranch=[('bt_porc','#b9c9cf')],riad=[('bt_hold',BR)],school=[('bt_jumb',None)],seven=[('bt_porc','#e2d2a0')],shot=[('bt_porc',None)],tiny=[('bt_wood',None)],treeh=[('bt_wood','#c9b08c')],tudor=[('bt_wood','#8a6a52')],vic=[('bt_porc',None)],vien=[('bt_hold',None)],villa=[('bt_hold',BR)])
def place(h,write):
    f=f'site/start_{h}.json';J=json.load(open(f));J['i']=I=[r for r in J['i'] if not 71900<r[0]<72000];H=hdr(h);R=H['rooms'];uid=71900;out=[];B=[(r,box(r)) for r in I if r[1] in C]
    T=[r for r in I if r[1] in WC]
    for n,t in enumerate(T):
        x,y,z=t[3];k=next(k for k,r in enumerate(R) if not r.get('out') and r['lo'][0]-.1<=x<=r['hi'][0]+.1 and r['lo'][2]-.1<=z<=r['hi'][2]+.1 and abs(r['lo'][1]-y)<.3);r=R[k];lo,hi=r['lo'],r['hi'];fw=np.array([math.sin(t[4]),math.cos(t[4])]);seat=np.array([x,z])+fw*.22
        inr=[(a,b) for a,b in B if b is not None and lo[0]-.3<=a[3][0]<=hi[0]+.3 and lo[2]-.3<=a[3][2]<=hi[2]+.3 and lo[1]-.2<=a[3][1]<=hi[1]+.3];best=None;H_=HOLD[h][n%len(HOLD[h])]
        for FAR,BHD in((.95,-.16),(0,0),(1.3,-.5)):   # within easy reach; else a stand; else wherever there is wall
            if best:break
            for i,tn in(H_,('bt_hold',H_[1] if H_[0] in('bt_hold','bt_shlf','bt_dbl') else None)):
                ew,eh,ed=C[i]['s'];back=int(np.argmin([z-lo[2],x-lo[0],hi[2]-z,hi[0]-x]))
                for cy in((.66,.72,.62,.80) if i!='bt_jumb' else (.80,.86,.95)):
                    y0,y1=cy-eh/2,cy+eh/2
                    for wl in range(4):
                        ax=0 if wl in(0,2) else 2
                        for c in np.arange(lo[ax]+.06+ew/2,hi[ax]-.06-ew/2+1e-6,.03):
                            if any(q[0]==k and q[1]==wl and q[2]-.04<c+ew/2 and q[3]+.04>c-ew/2 and q[4]<y1+.03 and q[5]>y0-.03 for q in H['win']):continue
                            if any(s==k and w_==wl and q['p']-.12<c+ew/2 and q['q']+.12>c-ew/2 for q in H['doors'] for s,w_ in((q['a'],q['wa']),(q['b'],q['wb']))):continue
                            if any(s['a']==k and s['x0']-.05<x<s['x1']+.05 and s['z0']<z<s['z1'] for s in H.get('stairs') or []):continue
                            o=2-ax;P=[0,0,0];P[ax]=c;P[o]=lo[o] if wl<2 else hi[o];m=[P[0],P[2]];m[0 if o==0 else 1]+=(ed/2 if wl<2 else -ed/2);p=np.array(m);v=p-seat;dist=float(np.hypot(*v))
                            if dist>FAR or v@fw<BHD:continue   # out of reach, or behind the shoulder
                            yaw=YAW[wl];cs,sn=math.cos(yaw),math.sin(yaw);A=(p,np.array([cs,-sn]),np.array([sn,cs]),ew/2+.02,ed/2+.01,lo[1]+y0,lo[1]+y1)
                            if any(C[a[1]]['g'] not in('Rugs',) and min(A[6],b[6])-max(A[5],b[5])>0 and pen(A,b)>0 for a,b in inr):continue
                            # nothing standing between the seat and the roll
                            S_=[seat+v*q for q in np.linspace(.45,.85,5)]
                            if any(a is not t and C[a[1]]['g'] not in('Rugs','Doors') and b[6]>lo[1]+cy+.03 and b[5]<lo[1]+cy and any(pen((s,A[1],A[2],.02,.02,0,9),b)>0 for s in S_) for a,b in inr):continue
                            sc=-abs(dist-.55)-.5*abs(cy-.66)-(.3 if v@fw<0 else 0)
                            if best is None or sc>best[0]:best=(sc,i,tn,[round(float(P[0]),4),round(lo[1]+cy,4),round(float(P[2]),4)],yaw,wl,A,dist)
                if best:break
            if not best and not FAR:   # a stand on the floor at either side
                i='bt_stnd';ew,eh,ed=C[i]['s'];side=np.array([fw[1],-fw[0]])
                for s in(1,-1):
                    for a_ in np.arange(.36,.62,.03):
                        for q in np.arange(-.1,.45,.05):
                            p=np.array([x,z])+side*s*a_+fw*q;A=(p,np.array([1.,0]),np.array([0,1.]),ew/2+.01,ed/2+.01,lo[1]+.02,lo[1]+eh)
                            if not(lo[0]+.13<p[0]<hi[0]-.13 and lo[2]+.13<p[1]<hi[2]-.13) or any(C[b_[1]]['g']!='Rugs' and min(A[6],b[6])-max(A[5],b[5])>0 and pen(A,b)>0 for b_,b in inr):continue
                            sc=-a_-abs(q-.15)
                            if best is None or sc>best[0]:best=(sc,i,None if H_[1] not in(BR,BK,CP) else H_[1],[round(float(p[0]),4),round(lo[1],4),round(float(p[1]),4)],0,-1,A,a_)
        if not best:   # a spare roll on the cistern
            tw,th,td=C[t[1]]['s'];q=np.array([x,z])-fw*(td/2-.10)+np.array([fw[1],-fw[0]])*.10;uid+=1;row=[uid,'bt_roll',None,[round(float(q[0]),4),round(y+th,4),round(float(q[1]),4)],0.4,[0,math.sin(.2),0,math.cos(.2)],t[0],-1];I.append(row);out.append(f"{r['id']}: roll on top");continue
        _,i,tn,P,yaw,wl,A,dist=best;uid+=1;row=[uid,i,tn if tn!='#ffffff' else None,P,yaw,[0,math.sin(yaw/2),0,math.cos(yaw/2)],0,wl];I.append(row);B.append((row,box(row)));out.append(f"{r['id']}:{i}@{dist:.2f}")
    print(f'{h:8s}',' '.join(out),'' if len(out)==len(T) else 'MISSING');json.dump(J,open(f if write else f'/tmp/claude-0/s/865137171667/scratchpad/tp_{h}.json','w'),separators=(',',':'))
if __name__=='__main__':
    for h in [a for a in _v[1:] if a[0]!='-'] or list(KIND):place(h,'--write' in _v)
