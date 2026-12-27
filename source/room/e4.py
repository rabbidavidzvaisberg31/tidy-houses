from e1h import sub
sub('street.py',[
("    bx(c,(lo+hi)/2,W,hi-lo,.05,-.10)\n","""    bx(c,(lo+hi)/2,W+.03,hi-lo+.02,.05,-.10);frame(w,a,b,lo,hi,at_,.17);bx(c,lo+.012,W+.02,.03,.24,-.055,'stonec' if mat=='doorw' else mat)
"""),
("def leaf(w,a,b,lo,hi,at_,","""OPN=[]   # every opening, for the checker
def frame(w,a,b,lo,hi,at_,dp,mat='ext',key='ext.4'):   # boards lining an opening, so no daylight shows round the edges
    OPN.append((cur[0],w,a,b,lo,hi,at_));q=1 if w>1 else -1;pt=lambda s,y,o:(s,y,at_+q*o) if w in(0,2) else (at_+q*o,y,s);f=lambda s,y,ww,hh:B(mat,*((ww,hh,dp) if w in(0,2) else (dp,hh,ww)),pt(s,y,.004-dp/2),key=key,div=1.5)
    for s in(a-.012,b+.012):f(s,(lo+hi)/2,.034,hi-lo+.05)
    for y in(lo-.012,hi+.012):f((a+b)/2,y,b-a,.034)
def leaf(w,a,b,lo,hi,at_,"""),
("    for w,a,b,lo,hi,z in d['xd']:leaf(w,a,b,lo,hi,z)\n","    for w,a,b,lo,hi,z in d['xd']:leaf(w,a,b,lo,hi,z)\n    for w,a,b,lo,hi,z in d['xw']:frame(w,a,b,lo,hi,z,.13)\n"),
("    for x0,x1,y0,y1,n in holes:\n        wpane","    for x0,x1,y0,y1,n in holes:\n        OPN.append((cur[0],w,x0,x1,y0,y1,at_));wpane"),
("# ---------- light\n","""if '--check' in sys.argv:
    import check
    for h in H:
        at(h);R,T=cur[1],cur[2];it=[(k,m or k,(np.concatenate([p[0] for p in L])-T)@R,np.concatenate([p[2]+b for p,b in zip(L,np.cumsum([0]+[len(p[0]) for p in L[:-1]]))])) for (hh,k,m),L in VT.items() if hh==h and not m.startswith('leaf')]+[(q['key'],q['key'],(q['P']-T)@R,q['F']) for q in PLN if q['h']==h]
        print(h,'same-plane',check.coplanar(it,show=12),'slits',check.slits(it,[o[1:] for o in OPN if o[0]==h]))
    sys.exit()
# ---------- light
"""),
])
