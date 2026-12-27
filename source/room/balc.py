"""The balconies people can walk out on: glass doors, a floor, a few things to begin with. python3 balc.py  -> into site/start_<house>.json, numbered 71951 on so a house already lived in gets them too"""
import json,math,importlib
YAW=(0,90,180,-90)
T=dict(
 vien=(['drvnd','drvnd','drvnd'],'#5f7f73',['concr','#d9d4c6'],['balc'],[('ps_box',-6.2,6.12,180,None),('ps_box',-2.9,6.12,180,None),('ps_box',2.9,6.12,180,None),('ps_box',6.2,6.12,180,None),('vn_plt',-6.95,5.88,0,None),('vn_plt',6.95,5.88,0,None),('ps_caf',-1.55,5.80,90,'#5f7f73')]),
 villa=(['drgla'],'#6b4a33',['terra',None],['balc'],[('moliv',-.12,2.86,0,None),('mlemt',1.42,2.86,0,None)]),
 barca=(['drglaw']*4,'#6e4a34',['terra',None],['balc','balcb','balcc','balcd'],[('bc_gch',-4.15,6.52,130,None),('plav',-2.68,6.60,0,None),('plav',4.32,6.60,0,None),('bc_gch',2.85,6.52,-130,None),('mlemt',-4.05,6.45,0,None),('plav',-2.68,6.60,0,None),('moliv',4.05,6.45,0,None),('plav',2.68,6.60,0,None)]))
ON=dict(vien=[0]*7,villa=[0,0],barca=[0,0,1,1,2,2,3,3])
for h,(D,tint,fin,rm,F) in T.items():
    P=importlib.import_module(h).PLAN;R=P['rooms'];f=f'site/start_{h}.json';J=json.load(open(f));J['i']=[r for r in J['i'] if not 71950<r[0]<72000];n=71950;I={r[0]:i for i,r in enumerate(R)};L=J['i']
    B=[I[k] for k in rm];ds=[d for d in P['doors'] if d[1] in B];assert len(ds)==len(D),(h,len(ds))
    for d,k in zip(ds,D):n+=1;q=R[d[0]];a=math.pi;L.append([n,k,tint,[(d[2]+d[3])/2,q[8],q[5]],a,[0,1.0,0,0.0],0,2])
    for (k,x,z,yw,t),o in zip(F,ON[h]):n+=1;a=math.radians(yw);r=R[B[o]];assert r[2]<x<r[3] and r[4]<z<r[5],(h,k,x,z);L.append([n,k,t,[x,r[8],z],round(a,5),[0,round(math.sin(a/2),6),0,round(math.cos(a/2),6)],0,-1])
    for k in rm:J['s'][k+'.5']=fin
    json.dump(J,open(f,'w'),separators=(',',':'));print(h,n-71950,'things')
