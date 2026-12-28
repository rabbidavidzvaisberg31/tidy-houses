# mgrass: a plain meadow green for planted roofs and mounds
import json
M=json.load(open('site/mats.json'));M['mgrass']=dict(M['mgreen'],c=[.24,.36,.11]);json.dump(M,open('site/mats.json','w'),separators=(',',':'))
