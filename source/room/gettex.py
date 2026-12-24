import json,concurrent.futures as F; from get import g
T='oak_wood_planks plank_flooring_04 laminate_floor_02 laminate_floor_03 herringbone_parquet wooden_floor_02 plank_flooring_02 wood_floor rough_linen wool_boucle velour_velvet knitted_fleece cotton_jersey poly_wool_herringbone curly_teddy_natural waffle_pique_cotton hessian_230 terry_cloth leather_white jersey_melange ribbed_corduroy crepe_satin oak_veneer_01 white_oak_veneer walnut_veneer black_oak_veneer marble_01 painted_plaster_wall white_plaster_02 beige_wall_001 plastered_wall_04'.split()
def one(n):
    try:
        f=json.loads(g(f'https://api.polyhaven.com/files/{n}'))
        for k,o in (('Diffuse','d'),('nor_gl','n'),('arm','a')):
            if k in f: open(f'tx/{n}_{o}.jpg','wb').write(g(f[k]['1k']['jpg']['url']))
            else: print(n,'no',k)
        return n
    except Exception as e: return 'ERR '+n+repr(e)[:80]
def hd(n):
    f=json.loads(g(f'https://api.polyhaven.com/files/{n}')); open(f'hd/{n}.hdr','wb').write(g(f['hdri']['2k']['hdr']['url'])); open(f'hd/{n}.jpg','wb').write(g(f['tonemapped']['url'])); return n
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: print([one(n) for n in sys.argv[1:]]);sys.exit()
    with F.ThreadPoolExecutor(12) as x:
        a=x.map(one,T);b=x.map(hd,'lakeside greenwich_park killesberg_park je_gray_park belfast_farmhouse kloppenheim_05 bergen garden_nook'.split());print([i for i in a if i[:3]=='ERR']);print(list(b))
