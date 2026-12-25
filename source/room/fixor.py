"""turns 'A or B' chains of drawing calls into (A,B): a call that returns something would otherwise skip the rest"""
import ast,sys
for fn in sys.argv[1:]:
    s=open(fn).read();L=s.split('\n');off=[0]
    for l in L:off.append(off[-1]+len(l.encode())+1)
    b=s.encode();t=ast.parse(s);ed=[];n=0
    def drawing(v):return isinstance(v,(ast.Call,ast.ListComp,ast.List)) and not(isinstance(v,ast.List) and not v.elts)
    for x in ast.walk(t):
        if isinstance(x,ast.BoolOp) and isinstance(x.op,ast.Or) and all(drawing(v) for v in x.values):
            n+=1;p=lambda l,c:off[l-1]+c;st=p(x.lineno,x.col_offset);en=p(x.end_lineno,x.end_col_offset);ed+=[(st,st,b'('),(en,en,b')')]
            for u,v in zip(x.values,x.values[1:]):
                a=p(u.end_lineno,u.end_col_offset);c=p(v.lineno,v.col_offset);gap=b[a:c];i=gap.index(b' or ') if b' or ' in gap else None
                if i is None:print('?',fn,x.lineno,gap);continue
                ed.append((a+i,a+i+4,b','))
    for a,c,r in sorted(ed,key=lambda e:(e[0],e[1]),reverse=True):b=b[:a]+r+b[c:]
    ast.parse(b.decode());open(fn,'wb').write(b);print(fn,n)
