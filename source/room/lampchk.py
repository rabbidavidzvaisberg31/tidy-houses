# every item in the Lamps category must shed light (a line LAMP.update(...) in its kit)
import json,re
c=json.load(open('site/catalog.json'));L=c if isinstance(c,list) else c.get('items',c);L=L if isinstance(L,list) else list(L.values())
g=open('godot/main.gd').read();i=g.index('var LAMPS = {');base=set(re.findall(r'"(\w+)": \[',g[i:i+2500]))|{'fan','fanbl','fanrat','sv_bal'}
bad=[x['id'] for x in L if x['g']=='Lamps' and 'l' not in x and x['id'] not in base]
print('lamps without light:',bad or 'none')
