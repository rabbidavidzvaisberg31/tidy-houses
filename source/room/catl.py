"""The catalogue by id; a made-to-measure piece (mk_wrol~90x150x8x3) or a stretched one (~h250) answers with its own size."""
import json
class Cat(dict):
    def __missing__(s,i):
        b,_,q=i.partition('~');e=dict(s.__getitem__(b)) if b in s and q else None
        if e is None:raise KeyError(i)
        if q[0]=='h':e['s']=[e['s'][0],int(q[1:])/100,e['s'][2]]
        else:v=[int(x)/100 for x in q.split('x')[:3]];e['s']=v
        e['id']=i;s[i]=e;return e
    def __contains__(s,i):return dict.__contains__(s,i) or('~' in i and dict.__contains__(s,i.split('~')[0]))
def cat(f='site/catalog.json'):return Cat((e['id'],e) for e in json.load(open(f)))
