"""Names of the street packs the game uses: every house on every kind of lot it fits, near (h_lot) and far (h_far)."""
import os,json
H=[h['id'] if isinstance(h,dict) else h for h in json.load(open('site/houses.json'))]
import re;_p=open('web/index.html').read();H=[h for h in H if re.search(r'\b'+h+r':\{n:',_p)]   # a house still being built stays home
for f in sorted(os.listdir('site')):
    p=f[:-4].split('_')
    if f.endswith('.bin') and len(p)==4 and p[0]=='h' and p[1] in('lot','far') and p[2] in H and p[3] in('L','R','D','Lr','Rr','Ls','Rs'):
        print(f)
