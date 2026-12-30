"""The map of the neighborhood for the page: python3 mktown.py <town.json> -> web/townmap.js"""
import json,sys
t=json.load(open(sys.argv[1]));r=round
def thin(l,k=3):
    o=[l[0]]+l[k:-1:k]+[l[-1]];return [[r(p[0]),r(p[1])] for p in o]
core=['Hn0','H1','H2','E1','H3','Ag12','A0','An0','A1'];ids={u['id'] for u in t['units']};assert set(core)<=ids
T=dict(u={u['id']:[u['k'],u['st'],[thin(l) for l in u['L']]] for u in t['units']},e=t['edges'],l={l['id']:[l['u'],l['s'],l['t'],round(l['x'],1),round(l['z'],1),round(l['a'],3)]+([1] if l.get('w') else []) for l in t['lots']},r=thin([p for p in t['river'] if p[0]>62]),w=[[r(a),r(b)] for a,b in t['pool'] if a<70],t={k:thin(v) for k,v in t['trails'].items()},n=t['names'],s=[r(v) for v in t['show']],p=[r(v) for v in t['pier'][:3]],g=[r(v) for v in t['ground']],c=core)
s='/* the lie of the land, for the map on which a lot is chosen; written by mktown.py */\nwindow.TM='+json.dumps(T,separators=(',',':'))+';\n';open('web/townmap.js','w').write(s);print('townmap.js',len(s))
