# Moves wall pieces that covered a window or doorway in the ready-furnished houses.  Run again after re-running any of these start scripts (safe to repeat).
import json,math
W,E=math.pi/2,-math.pi/2
MV=[('ranch','drays',(-1.35,1.55,3.6),(-3.6,1.6,-1.6),W,1),('ranch','dclok',(3.52,1.75,-2.6),(7.2,1.75,-1.2),E,3),('ranch','frame_hills',(-5.18,1.55,-1.35),(-5.18,1.55,-.885)),
 ('greek','ct_pegr',(-1.5,1.62,-2.75),(-1.5,1.62,-2.2)),('greek','gr_wis',(-1.22,0,-2.75),(-1.22,0,-2.2)),
 ('vic','vanity',(1.75,3.4,-4),(1.75,3.4,-4.25)),('vic','towelr',(1.75,4.26,-4.4),(1.75,4.26,-4.65)),('vic','pump',(1.75,4.26,-3.6),(1.75,4.26,-3.85)),('vic','mirw',(1.32,4.9,-4),(1.32,4.9,-4.25)),
 ('prair','a_rocky',(2.82,4.45,-2.2),(2.82,4.45,3.15)),('school','sc_hok',(-6.5,5.45,-1.25),(-3.9,5.45,-1.25),E,3),
 ('cargo','cg_plk',(.52,4.45,1.9),(.65,4.45,1.9)),('castle','cs_ban',(-3.6,3.75,3.75),(-3.6,3.75,3.93)),('glas','gw_mir',(-2.02,4.52,-2.7),(-2.02,4.52,-2.58))]
n=0
for h,i,a,b,*t in MV:
    f=f'site/start_{h}.json';D=json.load(open(f));R=D['i'];hit=[r for r in R if r[1]==i and math.dist(r[3],a)<.03]
    if not hit:
        assert any(r[1]==i and math.dist(r[3],b)<.03 for r in R),(h,i,[r[3] for r in R if r[1]==i]);continue
    assert len(hit)==1;d=[q-p for p,q in zip(hit[0][3],b)];mv=hit;todo={hit[0][0]}
    while todo:
        kids=[r for r in R if r[6] in todo and r not in mv];mv+=kids;todo={r[0] for r in kids}
    for r in mv:r[3]=[round(p+q,3) for p,q in zip(r[3],d)]
    if t:
        assert len(mv)==1;hit[0][4]=t[0];hit[0][7]=t[1]
        if len(hit[0])>5 and hit[0][5]:hit[0][5]=None if hit[0][5] is None else [0,math.sin(t[0]/2),0,math.cos(t[0]/2)]
    json.dump(D,open(f,'w'));n+=1;print(h,i,len(mv))
print(n,'moved')
