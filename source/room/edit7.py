f='house.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('import numpy as np,json,struct,zlib,sys,make as K;','import numpy as np,json,struct,zlib,sys,make as K,vic;')
r("python3 house.py room|beach","python3 house.py room|beach|vic")
r("nm=[a for a in sys.argv[1:]","HOUSES['vic']=vic.PLAN\nnm=[a for a in sys.argv[1:]")
r("INR=[R for i,R in enumerate(RMS) if i not in OUT]","INR=[R for i,R in enumerate(RMS) if i not in OUT];VIC=Hs.get('style')=='vic';Y0=[R[8] if len(R)>8 else 0 for R in RMS];HH=[R[9] if len(R)>9 else H for R in RMS];STR=Hs.get('stairs',[])")
r("cv2.imread('hd/lakeside.hdr',-1)","cv2.imread(f\"hd/{Hs.get('hdri','lakeside')}.hdr\",-1)")
r("for a,b,p,q,h,way in","for a,b,p,q,h,way in")
r("        if q not in OUT and k==(w+2)%4 and","        if q not in OUT and abs(Y0[q]-Y0[r])<.6 and k==(w+2)%4 and")
r("    _,_,x0,x1,z0,z1,fc,_=R\n","    x0,x1,z0,z1,fc=R[2:7];y0,H_=Y0[r],HH[r]\n")
r("o=(x0,H if w==4 else 0,z0);","o=(x0,y0+H_ if w==4 else y0,z0);")
r("if q==r and w==4];col=","if q==r and w==4]+[(q['well'][0]-x0,q['well'][1]-x0,q['well'][2]-z0,q['well'][3]-z0) for q in STR if (q['a'],4)==(r,w) or (q['b'],5)==(r,w)];col=")
r("o=((x0,H,(z0,0,z1)[w]) if al else ((0,x0,0,x1)[w],H,z0));ua,va,sw,sh=((1,0,0) if al else (0,0,1)),(0,-1,0),(x1-x0 if al else z1-z0),H;","o=((x0,y0+H_,(z0,0,z1)[w]) if al else ((0,x0,0,x1)[w],y0+H_,z0));ua,va,sw,sh=((1,0,0) if al else (0,0,1)),(0,-1,0),(x1-x0 if al else z1-z0),H_;")
r("hs=[(a-s0,b-s0,H-t,H-s) for q,k,a,b,s,t,n in Hs['win']","hs=[(a-s0,b-s0,H_-t,H_-s) for q,k,a,b,s,t,n in Hs['win']")
r("[(d['p']-s0,d['q']-s0,H-d['h'],H) for d in CUT","[(d['p']-s0,d['q']-s0,H_-d['h'],H_) for d in CUT")
r("hs+=[(a-s0,b-s0,H-t,H-s) for _,_,a,b,s,t,_ in outwin(r,w)]+[(a-s0,b-s0,-.1,H+.1)","hs+=[(a-s0,b-s0,H_-t,H_-s) for _,_,a,b,s,t,_ in outwin(r,w)]+[(a-s0,b-s0,-.1,H_+.1)")
r("def trims():\n    G={}\n","""if VIC:   # windows and doors as the outside walls see them: side, from, to, bottom, top, where
    AT=lambda r,w:(RMS[r][4]-.14,RMS[r][2]-.14,RMS[r][5]+.14,RMS[r][3]+.14)[w];XW=[(w,a,b,Y0[r]+s_,Y0[r]+t,AT(r,w)) for r,w,a,b,s_,t,n in Hs['win']];XD=[(d['wa'],d['p'],d['q'],Y0[d['a']],Y0[d['a']]+d['h'],AT(d['a'],d['wa'])) for d in doors if d['b'] in OUT];vic.planes(PL,XW,XD)
GLASS=[]
def trims():
    G={};g_=lambda k,mt:G.setdefault((*(k if isinstance(k,tuple) else (k,4 if k in OUT else 5)),mt),K.M())
""")
r("R=RMS[r];g=G.setdefault((r,w),K.M());al=w in(0,2);","R=RMS[r];y+=Y0[r];g=G.setdefault((r,w,'white'),K.M());al=w in(0,2);")
r("    dp=.14;cs=.075;cuts={}","    dp=.14;cs=.105 if VIC else .075;cth=.026 if VIC else .018;cuts={}")
r("P(cs,y1-y0+cs,.018,a+s*cs/2,(y0+y1+cs)/2,.009)","P(cs,y1-y0+cs,cth,a+s*cs/2,(y0+y1+cs)/2,cth/2)")
r("        P(W+2*cs,cs,.02,c,y1+cs/2,.010)\n","""        P(W+2*cs,cs,cth+.002,c,y1+cs/2,cth/2+.001)
        if VIC and y1-y0>.5:
            P(W+2*cs+.06,.03,.055,c,y1+cs+.012,.026);P(W,.04,.045,c,(y0+y1)/2,-dp+.05)
            for a in(a0-cs/2,a1+cs/2):P(cs+.018,cs+.018,cth+.014,a,y1+cs/2,cth/2+.006);P(.055,.055,.012,a,y1+cs/2,cth+.016)
""")
r("put(r,w,cs,d['h']+cs,.018,a+s*cs/2,(d['h']+cs)/2,.009)","put(r,w,cs,d['h']+cs,cth,a+s*cs/2,(d['h']+cs)/2,cth/2);VIC and (put(r,w,cs+.016,.24,cth+.012,a+s*cs/2,.12,cth/2+.006),put(r,w,cs+.018,cs+.018,cth+.014,a+s*cs/2,d['h']+cs/2,cth/2+.007),put(r,w,.055,.055,.012,a+s*cs/2,d['h']+cs/2,cth+.018))")
r("put(r,w,W+2*cs,cs,.02,c,d['h']+cs/2,.010);cuts","put(r,w,W+2*cs,cs,cth+.002,c,d['h']+cs/2,cth/2+.001);VIC and put(r,w,W+2*cs+.05,.03,.055,c,d['h']+cs+.012,.026);cuts")
r("    for r in OUT:\n        for w in OUT[r]:\n            if w>3:continue","    for r in OUT if not VIC else []:\n        for w in OUT[r]:\n            if w>3:continue")
r("    if OUT:outside(G)\n    for r,R in enumerate(RMS):\n        if r in OUT:continue","""    if VIC:
        vic.outside(lambda r,mt:g_((7 if r==7 else r,27 if r==7 else 5),mt),XW,XD,GLASS);vic.inside(put,g_,RMS,OUT,Y0,HH,cuts)
        for q in STR:vic.stair(g_,q,Y0[q['a']],Y0[q['b']]);vic.shaft(g_,q,Y0[q['a']]+HH[q['a']],Y0[q['b']],0)
    elif OUT:outside(G)
    for r,R in enumerate(RMS):
        if r in OUT or VIC:continue""")
r("G.setdefault((r,4),K.M());h=.3","G.setdefault((r,4,'white'),K.M());h=.3")
r("return {k:v.parts()[0] for k,v in G.items()}","return {k:v.parts()[0] for k,v in G.items() if v.p}")
r("g=lambda r,w:G.setdefault((r,w),K.M())","g=lambda r,w:G.setdefault((r,w,'white'),K.M())")
r("    r,w,o,u,v,sw,sh,nn,al,hs=p;","    if len(p)>10:   # a gable or a hip: any shape, no openings\n        o,u,v=map(np.array,p[2:5]);P=np.array([o+u*a+v*b for a,b in p[10]]);F=np.array([[0,i,i+1] for i in range(1,len(P)-1)]);N=np.cross(P[1]-P[0],P[2]-P[0]);return P,(F[:,::-1] if N@np.array(p[7])<0 else F)\n    r,w,o,u,v,sw,sh,nn,al,hs=p;")
r("P.append([np.array(c,float) for c in(((d['p'],0,lo)","y_=Y0[r];P.append([np.array(c,float)+[0,y_,0] for c in(((d['p'],0,lo)")
r("for (r,w),t in T.items():P.append","for (r,w,mt),t in T.items():P.append")
r("p[0]==r and p[1]<4 or p[0]==r and r in OUT]","p[0]==r and p[1]<4 or p[0]==r and r in OUT and p[1]<20]")
r("O=np.concatenate([np.array([R[2],0,R[4]])+(gr+.5)/g0*[R[3]-R[2],H,R[5]-R[4]] for R in RMS])","O=np.concatenate([np.array([R[2],Y0[i],R[4]])+(gr+.5)/g0*[R[3]-R[2],HH[i],R[5]-R[4]] for i,R in enumerate(RMS)])")
r("    for R in RMS:\n        c0=np.array([(R[2]+R[3])/2,1.25,","    for i,R in enumerate(RMS):\n        c0=np.array([(R[2]+R[3])/2+(.5 if VIC and R[0] in('hall','landing') else 0),Y0[i]+1.25,")
r("lvl=np.array([np.mean([E[i].mean() for i,p in enumerate(PL) if p[0]==r and p[1]<4]) for r in range(NR)])","lvl=np.array([np.mean([E[i].mean() for i,p in enumerate(PL) if p[0]==r and p[1]<6-2*(r not in OUT)]) for r in range(NR)])")
r("(3.0/lvl[i] if i==9 else 2.4/lvl[i])","(3.0/lvl[i] if i in(8,9) else 2.4/lvl[i])")
r("E=[e*GA[p[0]] for e,p in zip(E,PL)];","XG=2.7/np.mean([e.mean() for e,p in zip(E,PL) if p[1]>=20]) if VIC else 1;E=[e*(XG if p[1]>=20 else GA[p[0]]) for e,p in zip(E,PL)];")
r("atlas=np.concatenate(AT);","AC=2 if NR>12 else 1;AT+=[AT[0]*0]*(-NR%AC);atlas=np.concatenate([np.concatenate(AT[i:i+AC],1) for i in range(0,len(AT),AC)]);AT=AT[:NR];")
r("hf=lambda a:np.minimum(a,60000).astype('<f2').tobytes()","qz=0xFFF0 if VIC else 0xFFFF;hf=lambda a:(np.minimum(a,60000).astype('<f2').view('<u2')&qz).tobytes()")
r("    for (r,w),t in T.items():parts.append(dict(n='trim',r=r,w=w,m='trim',","    for (r,w,mt),t in T.items():parts.append(dict(n='trim',r=r,w=w,m='trim',mat=mt,")
i=s.index("        X=sorted({v for R in INR for v in(R[2]-.14");j=s.index("    hdr=json.dumps(dict(name=nm")
s=s[:i]+"""        for lv in sorted(set(Y0)):
            I_=[R for R in INR if (R[8] if len(R)>8 else 0)==lv];r0=RMS.index(I_[0]);yt=max(Y0[RMS.index(R)]+HH[RMS.index(R)] for R in I_)
            X=sorted({v for R in I_ for v in(R[2]-.14,R[2],R[3],R[3]+.14)});Z=sorted({v for R in I_ for v in(R[4]-.14,R[4],R[5],R[5]+.14)});Q=[]
            for i in range(len(X)-1):
                for j in range(len(Z)-1):
                    cx,cz=(X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2
                    if not any(R[2]<cx<R[3] and R[4]<cz<R[5] for R in I_) and any(R[2]-.14<cx<R[3]+.14 and R[4]-.14<cz<R[5]+.14 for R in I_):Q+=[(X[i],yt,Z[j]),(X[i],yt,Z[j+1]),(X[i+1],yt,Z[j+1]),(X[i+1],yt,Z[j])]
            Q=np.array(Q);k=np.arange(0,len(Q),4)[:,None];f=np.concatenate([k+[0,1,2],k+[0,2,3]]);parts.append(dict(n='cap',r=r0,w=7,m='cap',top=yt,v=len(Q),i=int(f.size)));blob+=mesh(Q,np.tile([0,1.,0],(len(Q),1)),f)
    if GLASS:   # panes that show the sky when the house is seen from outside
        Q=[];N_=[]
        for w,a,b,s_,t,at in GLASS+[(w,p,q,s_,t,at-(.2 if w>1 else -.2)) for w,p,q,s_,t,at in XD]:
            al=w in(0,2);nn=((0,0,-1.),(-1.,0,0),(0,0,1.),(1.,0,0))[w];c=[((x,y,at) if al else (at,y,x)) for x,y in((a,s_),(b,s_),(b,t),(a,t))];c=np.array(c,float)
            if np.cross(c[1]-c[0],c[2]-c[0])@np.array(nn)<0:c=c[::-1]
            Q+=list(c);N_+=[nn]*4
        Q=np.array(Q);k=np.arange(0,len(Q),4)[:,None];f=np.concatenate([k+[0,1,2],k+[0,2,3]]);parts.append(dict(n='pane',r=7,w=25,m='pane',v=len(Q),i=int(f.size)));blob+=mesh(Q,np.array(N_,float),f)
"""+s[j:]
r("lo=[R[2],0,R[4]],hi=[R[3],H,R[5]]","lo=[R[2],Y0[i],R[4]],hi=[R[3],Y0[i]+HH[i],R[5]]")
r("atlas=[512,320*NR]","atlas=[512*AC,320*((NR+AC-1)//AC)],stairs=STR,ext=VIC,**({k:Hs[k] for k in('ground','gy','lot')} if VIC else {})")
open(f,'w').write(s)
