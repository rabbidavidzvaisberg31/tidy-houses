"""Where each thing belongs: rooms, style, period, kind -> added to the catalogue for sorting"""
import re
RW=dict(Living='living|sofa|couch|coffee|tv|television|mantel|hearth|media|armchair|recliner|music|ottoman|lounge|bookshelf|fireplace',Kitchen='kitchen|refrigerator|pantry|cooking|baking|breakfast|counter|freezer|sink dish|appliance|oven',Dining='dining|table wood round|china|hutch|formal|tablecloth|buffet|silverware|dessert',Bedroom='bedroom|bed|bedside|sleep|nightstand|dressing|dresser|night|makeup',Kids='kids|toy|teen|nursery|baby|school|gaming|play|stuffed',Bathroom='bathroom|bath|shower|toothbrush|beauty|vanity|towels|scent',Office='office|desk|study|work|computer|library|craft',Laundry='laundry|cleaning|cleaner|garage|ironing',Entry='entry|hallway|coat|shoes|hooks|umbrella|console|keys',Closet='closet|clothes|clothing|shoes|hat|purse|bag|hanger|jewelry',Outdoors='patio|outdoor|garden|sport')
RG=dict(Food=['Kitchen'],Dishes=['Kitchen','Dining'],Kitchen=['Kitchen'],Bathroom=['Bathroom'],Beds=['Bedroom'],Kids=['Kids'],Plants=['Living'],Rugs=['Living','Bedroom'],**{'Wall art':['Living','Bedroom'],'Soft things':['Living','Bedroom']})
ST=dict(Modern='sofa sofa2 sofac teddy pouf lounge coffee sidet desk cofm cofw booktall bookw booklow credenza rail shelfo shelfw bed flamp arc tlamp globe tv lap fan3 fanbl flush drump linear cluster track sconu sconb ledst neonh neonm neonw torch globefl mirr mirf frame_sea frame_tree frame_hills frame_wood officec gamec beanb stott acryl nestt sdesk tvst platf monit monitw pctow art0 art1 art2 rugc rugg toast coffm airf dtable dchair bstool lounger coffm2 ptray vanity mirw closet wardr shoecb smart speak rugb wboard ubench steelsh dispsh fullm',
Classic='armch sofa_a greench ottoman paint1 paint2 mirg chand bust v5 ency conso nightc coffo sofa2v sofa3v hutch chan2 chan3 wingc chaise banker tiff piano firepl picl sconf canop mantc grcl teas1 teas2 teas3 rugpr rugpb rugpc rugrm brcan gold1 gold2 gold3 gold4 spfr1 spfr2 ovmir curtv sofav pilvel dinc rtab2 buffet booken globew flrose flrosw oill gobl recln pbench',
Farmhouse='rtable ntable crate basket wbasket jars farmt dbench wheel wst1 wst2 pntab pnnig pnch1 pnch2 pnben pnsof pnsto pncab pncab2 pnshe rocker halltr rugrb ladder milkj jug bucke broom easel ladsh cubby wstool lantn wolan sideb smtab lgtab gallc gallt kettle pota herbs pherb dishr bmat dmat caniset mixbo consol estove watering wcan oldbk spinw',
Industrial='stool indt metald steels3 filing barst cage indpl indwl indws pipel msto2 stsh2 grshe toolb trcan chanl metal wire track industrial peg pcrate',
Beach='pend rugj curt frame_sea fanrat ppalm swing lounger whale shell neonw art1 rugs hammock egg rattan hamper strings plch foch fotab',
Boho='pend rattan rugm tapes hpoth hpear hspid wplant swing beanb teepe cork diya monstera pmonst paperl strings throw piltwo moonl rugsun poufs mushl wbas2 pcal panth',
Glam='sofav barcart vanityt vstool sputnik arc mirg nestt ubench acryl perfum makeup jewel chaise chan3 cluster',
Gothic='gbed gcab gcom gchair coffg chanl brcan',
Asian='csofa carm cstool ccab ccom cscr chanc teatb cconso pbons paperl bento teapo carvp eleph')
PE={'Antique':'armch sofa_a paint1 paint2 mirg v5 ency crate trech conso nightc coffo gbed gcab gcom gchair coffg chanl csofa carm cstool ccab ccom cscr chanc teatb cconso chan2 chan3 chand brcan oill brlan diya gold1 gold2 gold3 gold4 grcl mantc spinw teas1 teas2 teas3 gobl brpan brpot brpo2 jug hutch sofa3v rugpr rugpb rugpc bust carvp ovmir bucke wolan spfr2 gallt broom',
'Early 1900s':'greench rocker daybed schd schch wheel banker tiff piano recln wingc halltr sideb obed suitcase ladder candst filing pnch1 pnch2 pnben pnsof pnsto pntab pnnig pncab pncab2 pnshe canop farmt dinc rtab2 micro2 cam oldbk wtab2 chaise indt metald pota sofa2v',
'Mid-century':'egg lounge sputnik credenza tvst mushl tripod estove kettle micro telcl uke mirr globefl globew nestt cofw platf turnt recds barst nightm coffm2 plinth oldtv',
'Retro 70s to 90s':'lava boom casp oldtv2 oldlap vcam beanb swing tapes neonh neonm neonw plch rugsun gamep console hpoth cards skate wooden phones'}
def tag(K):
    st={i:[] for i in(e['id'] for e in K)};pe={}
    for k,l in ST.items():
        for i in l.split():
            if i in st:st[i].append(k)
    for k,l in PE.items():
        for i in l.split():pe[i]=k
    n={}
    for e in K:
        if 'refrigerator' in e['w'] and 'fridge' not in e['w']:e['w']+=' fridge'
        if e['g']=='Food' and 'food' not in e['w']:e['w']+=' food'
        if e.get('zs') and 'runner' not in e['w']:e['w']+=' rug carpet'+(' runner' if len(e['zs'])==5 else '')
        t=(e['n']+' '+e['w']).lower();r=[k for k,p in RW.items() if re.search(r'\b(%s)\b'%p,t)]
        for q in RG.get(e['g'],[]):
            if q not in r:r.append(q)
        if e['g'] in('Seating','Tables','Storage','Lamps','Little things') and not r:r=['Living','Bedroom']
        if e['g']=='Food':r=[x for x in r if x in('Kitchen','Dining')]
        if e['g']=='Stuff' and not r:r=['Kids','Living']
        if e['g'] in('Organizers','Electronics') and not r:r=['Living','Office'] if e['g']=='Electronics' else ['Closet','Kitchen','Office']
        e['r']=r
        if st[e['id']]:e['y']=st[e['id']]
        furn=e['g'] in('Seating','Tables','Storage','Lamps','Beds','Electronics','Rugs','Wall art','Little things','Kitchen')
        if e['id'] in pe:e['p']=pe[e['id']]
        elif furn:e['p']='Today'
        for x in r:n[x]=n.get(x,0)+1
    print(n)
