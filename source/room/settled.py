"""writes the heights things settled at (from the vfull test) back into a starting house, so nothing drops when it opens: settled.py vic set.json"""
import json,sys
h,f=sys.argv[1:];p=f'site/start_{h}.json';d=json.load(open(p));v={x[0]:x for x in json.load(open(f))};n=0
for r in d['i']:
    q=v.get(r[0])
    if q and q[1]==r[1] and r[7]<0 and abs(q[3][1]-r[3][1])>.012:r[3][1]=round(q[3][1]+.004,3);n+=1
json.dump(d,open(p,'w'));print(h,n,'heights set')
