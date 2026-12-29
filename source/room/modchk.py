"""Every house that can be got must have its scale model in the item list, or its stand in the showroom stays empty."""
import json,re
c={x['id'] for x in json.load(open('site/catalog.json'))};h=json.load(open('site/houses.json'));t=json.load(open('site/stories.json'));L=[k for k in h if 'mod_'+k not in c]
print('houses without a scale model:',' '.join(L) or 'none')
