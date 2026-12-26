"""Puts a new house into every list, right after an old one: python3 addhouse.py <old> <new>"""
import sys,re
o,n=sys.argv[1:3]
def ed(f,*r):
    s=open(f).read()
    for a,b in r:assert a in s,(f,a);s=s.replace(a,b,1) if b not in s else s
    open(f,'w').write(s)
ed('house.py',(f'factory,barca,deco,{o};' if f'barca,deco,{o};' in open('house.py').read() else f',{o};',(f'factory,barca,deco,{o},{n};' if f'barca,deco,{o};' in open('house.py').read() else f',{o},{n};')),(f'HOUSES["{o}"]={o}.PLAN',f'HOUSES["{o}"]={o}.PLAN;HOUSES["{n}"]={n}.PLAN'),(f'"{o}":{o}}}',f'"{o}":{o},"{n}":{n}}}'))
for f in('build.sh','cover.py'):ed(f,(f'deco {o}' if f'deco {o}' in open(f).read() else o,(f'deco {o} {n}' if f'deco {o}' in open(f).read() else f'{o} {n}')))
ed('quick.sh',(f'"reach.js {o}"',f'"reach.js {o}" "reach.js {n}"'))
s=open('publish.sh').read()
for a in(f'start_{o}.json',f'h_{o}.bin',f'h_lot_{o}_L.bin',f'h_lot_{o}_R.bin'):
    if a in s and a.replace(o,n) not in s:s=s.replace(a,a+' '+a.replace(o,n),1)
open('publish.sh','w').write(s);print([k for k in('publish.sh','quick.sh','build.sh','cover.py','house.py') if n in open(k).read()])
