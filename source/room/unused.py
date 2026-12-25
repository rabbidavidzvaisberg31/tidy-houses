import re,json,glob,os
g={f:open(f).read() for f in glob.glob('godot/*.gd')};h=open('web/index.html').read();allg='\n'.join(g.values())
for f,s in g.items():
    for n in re.findall(r'^func (\w+)',s,re.M):
        if n.startswith('_') and n in('_ready','_process','_input','_unhandled_input'):continue
        if len(re.findall(r'\b'+n+r'\b',allg))<2:print('unused func',f,n)
    for n in re.findall(r'^(?:var|const) (\w+)',s,re.M)+re.findall(r'; (?:var|const) (\w+)',''.join(l for l in s.splitlines(1) if re.match('var|const',l))):
        if len(re.findall(r'\b'+n+r'\b',allg))<2:print('unused var',f,n)
    # locals
    for b in re.split(r'^func ',s,flags=re.M)[1:]:
        for n in re.findall(r'\bvar (\w+)',b):
            if len(re.findall(r'\b'+n+r'\b',b))<2:print('unused local',f,b[:20].split('(')[0],n)
cm=set(re.findall(r'^\t\t"([\w", ]+)":',allg,re.M));cs=set(x.strip('" ') for c in cm for x in c.split(','))
print('commands never sent by the page:',sorted(c for c in cs if not re.search("['\"]"+c+"['\"]",h)))
print('events the page has no use for:',sorted({e for e in re.findall(r'emit\("(\w+)"',allg) if not re.search(r'\b'+e+r'\b',h)}))
sh=glob.glob('godot/*.gdshader');print('shaders unused',[x for x in sh if os.path.basename(x)[:-9] not in allg])
for x in sh+['godot/common.gdshaderinc']:
    t=open(x).read()
    for n in re.findall(r'uniform \w+ (\w+)',t):
        if len(re.findall(r'\b'+n+r'\b',t+(open('godot/common.gdshaderinc').read() if 'common' in t and 'common.g' not in x else '')))<2 and not('common.gdshaderinc' in x):print('uniform',x,n)
ids=set(re.findall(r'id="(\w+)"',h));js=h[h.index('<script'):]
print('ids unused',[i for i in ids if len(re.findall(r'\b'+i+r'\b',h))<2])
print('js names used once',[n for n in set(re.findall(r'(?:function |const |let |,)([A-Za-z_]\w*)(?:=|\()',js)) if len(re.findall(r'(?<![\w$])'+n+r'\b',h))<2])
css=h[:h.index('</style>')];print('css classes unused',[c for c in set(re.findall(r'\.([a-z][\w-]*)',css)) if len(re.findall(r'\b'+c+r'\b',h[h.index('</style>'):]))<1])
