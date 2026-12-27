"""Enters a new house everywhere the others are named: python3 addhouse.py <house> [bake|all]
The house's own file carries REG=dict(n name, model name, style, era, note about the model, heat, tp, yards list, lot dict text, ent, hs dict, look, after the house it follows on the street in the showroom).
bake: only what the outside and inside need to be worked out; all: the showroom, the lists of checks and the publishing list too. Safe to repeat."""
import sys,re,json,importlib
h=sys.argv[1];ALL=len(sys.argv)<3 or sys.argv[2]=='all';M=importlib.import_module(h);R=M.REG;n=0
def ed(f,old,new,mark=None):
    global n
    s=open(f).read()
    if (mark or new) in s:return
    assert s.count(old)==1,(f,old,s.count(old));open(f,'w').write(s.replace(old,new));n+=1;print('+',f)
def rx(f,pat,add,mark,cnt=1):   # put text right after the one place the pattern finds
    global n
    s=open(f).read()
    if mark in s:return
    m=list(re.finditer(pat,s));assert len(m)==cnt,(f,pat,len(m))
    for q in m[::-1]:s=s[:q.end()]+add+s[q.end():]
    open(f,'w').write(s);n+=1;print('+',f)
rx('house.py',r'castle,paris,lhouse(?=[,;])',f',{h}',f',{h}',2) if 0 else None
s=open('house.py').read()
if f'"{h}":{h}' not in s:
    s=s.replace(',lhouse,lhouse;',',lhouse;');a=s.index('castle,paris,lhouse')+len('castle,paris,lhouse');s=s[:a]+','+h+s[a:]
    m=re.search(r'HOUSES\["lhouse"\]=lhouse\.PLAN;?',s);s=s[:m.start()]+f'HOUSES["{h}"]={h}.PLAN;'+s[m.start():]
    assert s.count('"lhouse":lhouse')==1;s=s.replace('"lhouse":lhouse',f'"lhouse":lhouse,"{h}":{h}');open('house.py','w').write(s);n+=1;print('+ house.py')
rx('street_lot.py',r'(?=\n lhouse=dict\()',f"\n {h}=dict({R['lot'].strip()}),",f'\n {h}=dict(')
ed('heat.py','lhouse=rad(),',f"lhouse=rad(),{h}={R['heat']},",f'{h}={R["heat"]},')
rx('tpaper.py',r"(?=lhouse=\[\('bt_porc')",f"{h}={R['tp']},",f"{h}=[('bt")
rx('yards.py',r'lhouse=\.60(?=[^\n]*\);P=pi)',f",{h}={-M.PLAN['gy']:.2f}",f',{h}=');rx('yards.py',r'(?=\n lhouse=\[)',f"\n {h}=[{R['yard'].strip()}],",f'\n {h}=[')
if ALL:
    for f in('cover.py','nofront.py','views.py'):rx(f,r"paris lhouse(?=[ ']|'?\.split)",f' {h}',f' {h}')
    rx('build.sh',r'castle paris lhouse',f' {h}',f' {h}');rx('quick.sh',r'"reach\.js lhouse"',f' "reach.js {h}"',f'reach.js {h}"')
    rx('kit37.py',r"lhouse='[^']*'",f",{h}={R['model']!r}",f",{h}=");rx('meta.py',r"lhouse='[^']*'",f",{h}={R['style']!r}",f",{h}=");rx('stories.py',r"(?m)(?=^mod_lhouse=)",f"mod_{h}={R['note']!r},\n",f'mod_{h}=')
    s=open('street_base.py').read()
    if f"'{h}'" not in s:a=R['after'];i=s.index('SHOPH=[');j=s.index(f"'{a}'",i)+len(a)+2;open('street_base.py','w').write(s[:j]+f",'{h}'"+s[j:]);n+=1;print('+ street_base.py')
    rx('web/build.js',r'lhouse:\d+(?=[,}])',f",{h}:{R['look']}",f',{h}:')
    H=R['hs'];q=lambda v:"'"+v.replace("'",'’')+"'";dk=f"dock:'{H['dock']}'," if 'dock' in H else '';t=f",{h}:{{n:{q(R['n'])},key:'house.{h}',r0:{H.get('r0',1)},start:'start_{h}.json',sky:'{H.get('sky','sky')}',pre:['oak','stonef'],lot:1,{dk}sty:{q(R['style'])},yr:{H['yr']},sz:{q(H['sz'])},d:{q(H['d'])}}}"
    rx('web/index.html',r"lhouse:\{n:'[^}]*\}",t,f",{h}:{{n:");s=open('web/index.html').read()
    if f"ENT={{{h}:" not in s and f",{h}:['" not in s and f',{h}:["' not in s:s=s.replace('ENT={',f"ENT={{{h}:{json.dumps(R['ent'])},",1);open('web/index.html','w').write(s);n+=1;print('+ ENT')
    s=open('publish.sh').read()
    if f'h_{h}.bin' not in s:
        for t,u in(('start_lhouse.json',f'start_{h}.json'),('h_lhouse.bin',f'h_{h}.bin'),('h_lot_lhouse_L.bin',f'h_lot_{h}_D.bin' if 'dock' in H else f'h_lot_{h}_L.bin h_lot_{h}_R.bin')):assert s.count(t)==1,(t,s.count(t));s=s.replace(t,t+' '+u)
        open('publish.sh','w').write(s);n+=1;print('+ publish.sh')
print(h,n,'places written')
