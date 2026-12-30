"""Every house that can be got needs its scale model in the item list, a stand with it in the showroom, its picture for the list and pictures of its rooms for the windows."""
import json,os,zlib,struct
c={x['id'] for x in json.load(open('site/catalog.json'))};h=json.load(open('site/houses.json'));has=lambda p:os.path.exists('site/'+p)
b=zlib.decompress(open('site/h_town.bin','rb').read());m={r[0][4:] for r in json.loads(b[4:4+struct.unpack('<I',b[:4])[0]])['models'] if r[0].startswith('mod_')}
say=lambda t,L:print(t+':',' '.join(L) or 'none')
say('houses without a scale model',[k for k in h if 'mod_'+k not in c]);say('without a stand in the showroom',[k for k in h if 'mod_'+k in c and k not in m]);say('without a picture',[k for k in h if not has(f'shop/{k}.jpg')]);say('without room pictures',[k for k in h if not has(f'peek/{k}.jpg')])
