"""Where each thing belongs: rooms, style, period, kind -> added to the catalogue for sorting"""
import re,json
from up import UP as _U
RW=dict(Living='living|piano|sofa|couch|coffee|tv|television|mantel|hearth|media|armchair|recliner|music|ottoman|lounge|bookshelf|fireplace',Kitchen='kitchen|refrigerator|pantry|cooking|baking|breakfast|counter|freezer|sink dish|appliance|oven',Dining='dining|table wood round|china|hutch|formal|tablecloth|buffet|silverware|dessert',Bedroom='bedroom|bed|bedside|sleep|nightstand|dressing|dresser|night|makeup',Kids='kids|toy|teen|nursery|baby|school|gaming|play|stuffed',Bathroom='bathroom|bath|shower|toothbrush|beauty|vanity|towels|scent',Office='office|desk|study|work|computer|library|craft',Laundry='laundry|cleaning|cleaner|garage|ironing',Entry='entry|hallway|coat|shoes|hooks|umbrella|console|keys',Closet='closet|clothes|clothing|shoes|hat|purse|bag|hanger|jewelry',Outdoors='patio|deck|outdoor|garden|sport|yard|driveway|roof|pool',Workshop='workshop|garage|tool|tools|toolbox|ladder|soldering|woodworking|welding')
RG=dict(Food=['Kitchen'],Dishes=['Kitchen','Dining'],Kitchen=['Kitchen'],Bathroom=['Bathroom'],Beds=['Bedroom'],Kids=['Kids'],Plants=['Living'],Rugs=['Living','Bedroom'],Art=['Living'],**{'Wall art':['Living','Bedroom'],'Soft things':['Living','Bedroom']})
ST=dict(Modern='mk_wrip mk_wrol mk_wrom mk_wmin grandp digpi tvw tvarm tvart sbar wspk wcd pscreen projc wfire minis thermo whub dclock pframe wcam bell sofa sofa2 sofac teddy pouf lounge coffee sidet desk cofm cofw booktall bookw booklow credenza rail shelfo shelfw bed flamp arc tlamp globe tv lap fan3 fanbl flush drump linear cluster track sconu sconb ledst neonh neonm neonw torch globefl mirr mirf frame_sea frame_tree frame_hills frame_wood officec gamec beanb stott acryl nestt sdesk tvst platf monit monitw pctow art0 art1 art2 rugc rugg toast coffm airf dtable dchair bstool lounger coffm2 ptray vanity mirw closet wardr shoecb smart speak rugb wboard ubench steelsh dispsh fullm',
Classic='mk_wpin mk_wpel mk_wbrs mk_wshu mk_wcaf mk_wven grandp babyg parlor pstool armch sofa_a greench ottoman paint1 paint2 mirg chand bust v5 ency conso nightc coffo sofa2v sofa3v hutch chan2 chan3 wingc chaise banker tiff piano firepl picl sconf canop mantc grcl teas1 teas2 teas3 rpma rpmb rpmc rpmd rpme rpmf rpva rpvb rpvc rpvd rpve rpvf rpga rpgb rpgc rpgd rpge rpgf rpba rpbb rpbc rpbd rpbe rpbf rpsa rpsb rpsc rpsd rpse rpsf rugrm brcan gold1 gold2 gold3 gold4 spfr1 spfr2 ovmir curtv sofav pilvel dinc rtab2 buffet booken globew flrose flrosw oill gobl recln pbench',
Farmhouse='mk_wtab mk_wcaf mk_wirn rtable ntable crate basket wbasket jars farmt dbench wheel wst1 wst2 pntab pnnig pnch1 pnch2 pnben pnsof pnsto pncab pncab2 pnshe rocker halltr rugrb ladder milkj jug bucke broom easel ladsh cubby wstool lantn wolan sideb smtab lgtab gallc gallt kettle pota herbs pherb dishr bmat dmat caniset mixbo consol estove watering wcan oldbk spinw',
Industrial='mk_wrol mk_wmin stool indt metald steels3 filing barst cage indpl indwl indws pipel msto2 stsh2 grshe toolb trcan chanl metal wire track industrial peg pcrate',
Beach='mk_wbam mk_wshu mk_wrom pend rugj curt frame_sea fanrat ppalm swing lounger whale shell neonw art1 rugs hammock egg rattan hamper strings plch foch fotab',
Eclectic='pend rattan rugm tapes hpoth hpear hspid wplant swing beanb teepe cork diya monstera pmonst paperl strings throw piltwo moonl rugsun poufs mushl wbas2 pcal panth',
Glam='sofav barcart vanityt vstool sputnik arc mirg nestt ubench acryl perfum makeup jewel chaise chan3 cluster',
Gothic='gbed gcab gcom gchair coffg chanl brcan',
Chinese='csofa carm cstool ccab ccom cscr chanc teatb cconso paperl carvp')
PE={'Antique':'parlor armch sofa_a paint1 paint2 mirg v5 ency crate trech conso nightc coffo gbed gcab gcom gchair coffg chanl csofa carm cstool ccab ccom cscr chanc teatb cconso chan2 chan3 chand brcan oill brlan diya gold1 gold2 gold3 gold4 grcl mantc spinw teas1 teas2 teas3 gobl brpan brpot brpo2 jug hutch sofa3v rpma rpmb rpmc rpmd rpme rpmf rpva rpvb rpvc rpvd rpve rpvf rpga rpgb rpgc rpgd rpge rpgf rpba rpbb rpbc rpbd rpbe rpbf rpsa rpsb rpsc rpsd rpse rpsf bust carvp ovmir bucke wolan spfr2 gallt broom',
'Early 1900s':'greench rocker daybed schd schch wheel banker tiff piano recln wingc halltr sideb obed suitcase ladder candst filing pnch1 pnch2 pnben pnsof pnsto pntab pnnig pncab pncab2 pnshe canop farmt dinc rtab2 micro2 cam oldbk wtab2 chaise indt metald pota sofa2v',
'Mid-century':'wphone wrecp egg lounge sputnik credenza tvst mushl tripod estove kettle micro telcl uke mirr globefl globew nestt cofw platf turnt recds barst nightm coffm2 plinth oldtv',
'Retro 70s to 90s':'lava boom casp oldtv2 oldlap vcam beanb swing tapes neonh neonm neonw plch rugsun gamep console hpoth cards skate wooden phones'}
# small things that truly belong in each room, for a pile that fits the room
PILE=dict(Living='pillin pilvel piltwo pillum thrpl throw books books2 bookr bookr2 ency booken v1 v2 v3 v5 v4 candle cam chess horse eleph bust phones cards mug whale shell mantc spfr1 spfr2 photof carvp tablet phone smart speak recds hourg gamep reedd diffu casp globew lap uke basket tray fltul gold1 gold3',
Dining='plates bowls glass mug bowl placeset gobl teas1 teas2 teas3 teapo jug bowl2 cutl brcan candle candst v1 v3 fltul flrose ccake cake bdayc cupck cooki donut salad bread bagel bagmt baglx pizza waterb brpot',
Kitchen='mug bowl pota kettle board plates bowls glass pan pot jug wspoo cutl teapo cutlc mixbo caniset bento lunchb bakesh knifb toast coffm standm blend airf papert spices jars jar jarl lazys cbins apple lemon banan milkj oj eggs butter chees cereal pasta bread bagel bagas bagmt tomat pepr carro brocc cucum honey ketch mayo oliveo flour sugar soda6 cansn cooki chips waterb',
Bedroom='pillin pilvel piltwo pillum throw tee tees jeans sweat alarm books books2 specs watch phones phone tablet jewel perfum makeup polish candle photof spfr2 tissue hairdr handb hat sneak gbox noteb mug ringd diffu hamper',
Kids='bear bunny blocks ball bball bball2 fball toypi paints noteb pens cards gamep backpk sneak tee sweat cap skate duck books piltwo phones globew bottle boom gloves uke',
Bathroom='towel towelr pump soapd tbrush shamp tissue hairdr makeup polish perfum ringd duck tp scale diffu reedd candle psucc cbins basket clean spray2 jewel',
Closet='htee hkid hshirt hdenj hknit hhood hcard hblaz htrou hjean hskir hsund hgwood hgvel hgplas hgclip hgwire tee tees jeans sweat hat cap tote handb backpk sneak boots gbox cbin cbins cbinl pbin suitcase basket gloves specs watch jewel towel ringd',
Office='lap kbm tablet phone phones printr pens noteb clip bindr stapl statn tapem magf cup deskor ptray books books2 bookr ency dlamp globew magni micro2 postc pads specs mug paints cbins',
Entry='tote hat cap gloves handb backpk sneak boots watch specs basket tray phone ball postc bball2 wcan',
Laundry='hgwire hgplas hshirt towel towelr tee tees jeans sweat deterg iron lbask hamper clean clean2 spray2 bucke dustp papert basket cbin cbinl pbin tapem toolb pcrate milk cereal cracker pasta cansn cansb cansv flour riceb soda6 spark jarp bagas',
Outdoors='cooler umbb ball bball fball bball2 gloves wcan bucke potcl gnome catst yogam dumbb psucc paloe pcact lantn plav sneak shell')
import kit2 as _K
ARCH={}   # furniture made for one kind of architecture
for _i,_s in _K.STYLE12.items():ARCH.setdefault({'Beach modern':'Beach'}.get(_s,_s),[]).append(_i)
FIT=dict(Victorian='parlor armch sofa_a grandp chand picl canop mantc tiff hutch chaise wingc grcl teas1 teas2 teas3 rpma rpva rpba rpmc rpvd gold1 gold2 gold3 gold4 spfr1 spfr2 ovmir booken paint1 paint2 chan2 chan3 dinc buffet firepl obed parlor pstool curtv flrose brcan sofa3v panth',
Craftsman='tiff recln piano grcl mantc halltr kettle firepl banker daybed rpsa rpsb rpsf rpgc rocker pota hearth flrose lantn sideb',
Mediterranean='gcom gbed gchair hpear rugm rpsf rpgf rpvf rpbe lantn wolan olive v5 gold4 terra pota mantc brcan urnpl hpoth',
Beach='')
for _s in FIT:ST[_s]=(ST.get(_s,'')+' '+FIT[_s]+' '+' '.join(ARCH.get(_s,[]))).strip()
ST['Modern']+=' '+' '.join(ARCH.get('Beach',[]))
ST['Industrial']+=' '+' '.join(ARCH.get('Industrial',[]))+' turnt recds oldtv neonw psnake pfern prubber pmonst pfiddle bikea skate pingp dartb uke rpsd rpbb tripod'
ST['Cottage']=' '.join(ARCH.get('Cottage',[]))+' ts_dr1 ts_dr2 ts_cu1 ts_cu2 ts_cu3 daybed strings lantn firwd basket kettle rugrb quilt laddr mladd wallpot potcl pothg pbell pan mug jarl candle throw thrpl booken books2'
ST['Gothic']=' '.join(ARCH.get('Gothic',[]))+' books2 booken candle rugrb throw thrpl urn wreath gclock globe chess potpl fern'
ST['Rustic lodge']=' '.join(ARCH.get('Rustic lodge',[]))+' wstov pbell firwd canoe lantn vstove quilt throw thrpl rugw rugrb basket mug kettle booken books2 boots ct_wood ct_lant radc s_jug a_andes a_sculls candle fern cooler tent fishr'
ST['Art Nouveau']=' '.join(ARCH.get('Art Nouveau',[]))+' clawt piano grandp books books2 booken fern palm pfern v5 candle radc radcl gold1 gold2 kettle a_iris8 a_wave easel gobl teas1 teas2 teas3'
ST['Art Deco']=' '.join(ARCH.get('Art Deco',[]))+' rugar rugar1 rugar2 rugar4 rugar5 rugdr rugdr1 rugdr2 rugdr4 grandp piano books books2 booken recds perfum jewel barcart candle prubber palm wheat1 gobl smokd'
ST['Glasgow Style']=' '.join(ARCH.get('Glasgow Style',[]))+' '+' '.join(a+b for a in('rugro','rugsk') for b in('','1','2','4','5'))+' grandp piano books books2 booken bookr globew candle coals firwd perfum jewel hatbx ferns wheat1 ct_quil'
ST['Prairie']=' '.join(ARCH.get('Prairie',[]))+' '+' '.join(a+b for a in('rugsq','rugtg') for b in('','1','2','4','5'))+' parlor pstool grandp books books2 booken bookr globew candle firwd perfum jewel ferns wheat1 typew'
ST['Kyoto']=' '.join(ARCH.get('Kyoto',[]))+' '+' '.join(a+b for a in('rugrs','rugwv') for b in('','1','2','4','5'))+' pbons paperl bento teapo a_wave a_iris8 basket ferns booken koi'
ST['Secession']=' '.join(ARCH.get('Secession',[]))+' '+' '.join(a+b for a in('rugvc','rugvk') for b in('','1','2','4','5'))+' a_mada grandp piano easel kachl books2 booken globew perfum jewel hatbx pfern ferns no_mus chess'
ST['Eastlake']=' '.join(ARCH.get('Eastlake',[]))+' '+' '.join(a+b for a in('rugbs','rugbf') for b in('','1','2','4','5'))+' parlor pstool grandp piano books books2 booken globew candle coals cfirt firwd perfum jewel hatbx pfern ferns quilt gclock vgram typew chess hoopw'
ST['Moroccan']=' '.join(ARCH.get('Moroccan',[]))+' '+' '.join(a+b for a in('rugrd','rugsw') for b in('','1','2','4','5'))+' books books2 booken candle coals firwd perfum jewel basket tlemo olive kilim paloe agave urnpl spoon'
ST['Alpine']=' '.join(ARCH.get('Alpine',[]))+' '+' '.join(a+b for a in('ruglr','rugrg') for b in('','1','2','4','5'))+' lo_ski lo_sno lo_bnk lo_hok lo_shf lo_rck kachl firwd ct_wood ct_stol quilt throw sv_fnd chess fbox2 ct_wbox ps_box ferns basket boots mjug kc_cop vstove picnic th_log'
ST['Spanish Revival']=' '.join(ARCH.get('Spanish Revival',[]))+' '+' '.join(a+b for a in('rugm','rpvf') for b in('',))+' frcha frcar savon banco refec tilet tilec mednt medsb medbk medch medbd ironc ironc2 ironl irons ironf oljar oljas plat5 mrang mdeskv mvanit mcons mbist marmo mplat mladd mcuru march mmurl msunm mjug mlemb mtmir moliv mlemt mboug mherb mvine mtben agave paloe pear tu_flo drcas'
ST['Coffee farm']='hammk rugrr ruglr rugj oljar oljas moliv mboug mherb mvine tilec banco mladd mednt basket wbskt mmoka cg_mug vfig agave rubpl monst banan palm bop fern'
ST['Island stilt house']='rugrr ruglr st_lom lh_rok wbskt basket firwd kayak canoe rugg pnben wolan'
ST['Jerusalem courtyard']='ri_tra ri_puf ri_jar ri_btb ri_bch ri_olv ri_lan ri_bra mvine tlemo grape oliveo coffct books books2 booken basket terj agave banco mednt tilet lant2 cf_ham '+' '.join(a+b for a in('rugrd','rugsw') for b in('','1','2','4','5'))
ST['Swahili coast']='palmw pagave ri_btb ri_org rugsi basket wbskt terj cf_ham'
ST['Houseboat']='lh_ott lh_cof lh_che lh_war lh_bks lh_oar lh_sng lh_bnk lh_lan lh_chd lh_sco lh_shp lh_rng lh_whl lh_clk lh_por lh_knt lh_bel lh_bas lh_frg lh_tub lh_toi lh_shi lh_bot lh_rop lh_dor lh_anc lh_fen kayak canoe supbd cooler'
ST['Fifties']=ST.get('Fifties','')+' car_classic drgas '+' '.join(x for x in 'sl_tub sl_van sl_dry sl_din sl_trs sl_crd sl_chr sl_sof sl_bar sl_bas sl_bs2 sl_snk sl_ckt sl_ovn sl_upr sl_hod sl_tv sl_prj sl_scn sl_tlm sl_trn sl_pld sl_bwl sl_rec dsofa dsof2 dlnch dstoo dlawn dcoff dside dtabl ddesk dnigh dcred ddres dtall dbedd dcone dtlam dpend dbull dclok drays dfrid drang dhifi dcofw recds'.split())
ST['Ocean sailboat']='bo_map bo_vst lh_map lh_whl lh_clk lh_knt lh_rop lh_oar lh_bel kayak supbd cooler my_dsl my_gen my_ful my_wat my_gry my_mkr my_bat my_blg my_air my_sea my_fir my_pan'
ST['Yacht']='my_dsl my_gen my_ful my_wat my_gry my_mkr my_bat my_blg my_air my_sea my_fir my_pan drysw drysg bo_eng bo_hel bo_chr bo_sof bo_bar bo_bed bo_sun bo_map bo_fnd bo_tnd bo_jet bo_vst sofa cofm odine ochair osofa osofa3 ocoff slounge hottub platf lh_rng lh_whl lh_clk lh_map kayak supbd'
SEAT_G=' pswin mtben go_ben lo_adi bc_bnc bc_gch de_dck gr_icb gw_gbn pm_gbn no_bnc pr_gbn vn_gbn vn_arb bs_gbn ri_bch cg_lou tu_gbn sv_lwn ps_bch lh_ych hammk cp_hmk pk_ben swngs swng3 pr_hal sb_bch kchair lr_cch lr_sst pk_sp1 pk_sp2 pk_saw '
def seat_(e):   # what a walker can do with it: 1 sit facing its front, 2 lie down, 3 sit facing its middle, 4 sit facing any way, 5 sit in it like a bath
    i,n,g=e['id'],e['n'].lower(),e['g']
    if i.endswith('_o') or i in('crib','gr_cra','bs_cra','ky_fol'):return 0
    if i in('picnic','cp_din','sl_crd','pk_chs','th_cfr'):return 3
    if i in('pbench','pstool','cches','st_stl'):return 4
    if f' {i} ' in SEAT_G:return 1
    if g=='Beds':return 2
    if g=='Seating':return 4 if re.search(r'stool|pouf|ottoman|floor pillow',n) or i in('bench','dbench','lo_bnc','ubench','lf_bnc','tu_bnc','ky_bnc','mcuru','pm_ben') else 1
    if i in('hottub','sv_htb') or g=='Bathroom' and re.search(r'\b(bathtub|bath|tub)$|^(tub|bath|bathtub)\b|tub (in|on|with)|bath (in|on|with)',n) and not re.search('mat|stool|stand|bathing',n):return 5
    if g=='Bathroom' and re.search('toilet',n) and 'paper' not in n:return 1
    return 0
ST['Park']='picnic obench birdb bfeed lantp dmat'
ST['Cabin']='mladd gr_lad ky_chr cp_wsh rugrb ct_rug firwd lantn'
ST["Neoclassical"]="gr_man gr_urn gr_bkc gr_lib gr_ped gr_cha gr_arm gr_mir lb_str lb_st2 lb_lad"
ST['Public library']=' '.join(ARCH.get('Public library',[]))+' lb_str lb_st2 lb_lad sc_tab sc_tb2 sc_din sc_crd sc_sid sc_map sc_bnc sc_wst ne_atl ne_stp ne_ped globew gr_ast vn_new booken books books2 lh_tel sc_orr'
ST['Recreation center']=' '.join(ARCH.get('Recreation center',[]))+' gm_tmil gm_bike gm_dumb gym_kbr gym_med gym_rck gym_mir gym_brr gym_brf gym_bal gym_blb lf_tb4 ddinc schch drysg drfir'
ST['Earth house']="lo_cof lo_sid drifl bell2 plamp"
ST['Geodesic dome']="dm_sof dm_so2 dm_pap dm_spl dm_pnd dm_pn3 dm_shl dm_sun dm_pln dm_mod"
ST['Shepherd’s hut']='hu_bed hu_kit hu_cup hu_shl hu_crk hu_bsk hu_chn hu_stl hu_hur hu_trg drwsta'
ST['Railway caboose']='rr_dsk rr_ben rr_sea rr_bed rr_tbl rr_crt rr_lan rr_sig rr_wal rr_flg rr_map rr_pot rr_crk'
ST['Cape Cod']="cd_win cd_bed cd_bd1 cd_fir cd_oni cd_stk cd_hul cd_bar cd_shf lh_sof lh_arm lh_win lh_din lh_tab lh_rnd lh_cht lh_dre lh_wrk ct_rug ct_rugl rugrb gr_khe gr_cup gr_pis gr_tcl spinw drpan drgar car_wagon car_woody fpick"
ST['Gravity-defying']='gv_ten gv_tes gv_tab gv_lev gv_crd gv_gyr gv_brd gv_mon gv_arc gv_mob gv_swg gv_hou gv_bed gv_lea gv_drs gv_shl gv_stn'
ST['Contemporary Japanese']='tk_tub tk_stl tk_toi tk_van tk_dru tk_wsh tk_kit tk_frg tk_upk tk_bed tk_lof tk_lay tk_mbx tk_bik tk_hrb tk_cap tk_trn tk_bag tk_hif tk_cat ky_zab ky_zai ky_low ky_cha ky_tal ky_fut ky_fu1 ky_fol ky_dsk ky_tan ky_pen ky_rnd ky_flo ky_and ky_tbl ky_arm ky_bnc ky_tea ky_ket ky_bon ko_sho ko_com ko_chr ko_din kc_ric drsho'
ST['Marina']='mr_slp mr_cat mr_bow mr_cab mr_pow mr_rng mr_box mr_crt mr_day mr_yak mr_wet mr_cou mr_ice mr_tab mr_chr mr_dsk mr_bag mr_sim mr_pad mr_wnd mr_flg mr_lmp surfb surfr kayak canoe supbd volly bo_vst bo_fnd bo_jet tc_lfg tc_cab tc_tow tc_sho slounge umbb umbp oc_nav lh_cht lh_map lh_rng lh_knt lh_tel cd_stk cd_hul bistro ps_par on_plt drgla'
ST['Modern']+=' ac_whl ac_pwr ac_rol ac_rmp ac_gbr ac_gbf ac_shb ac_tsr ac_snk ac_cru ac_bel pt_cbd pt_dbd pt_crt pt_lit pt_ham pt_bwl ki_cry ki_jig ki_din ki_sli ki_str ki_tor'
ST['Sydney terrace']='sy_bnc sy_tbl sy_chr sy_clo sy_chi sy_man sy_ovr sy_str sy_vwa sy_vfl sy_bnk sy_kpw sy_bod sy_bwl sy_rok sy_pie sy_gas qu_tea qu_pav qu_lam qu_man qu_cri qu_elk qu_lea qu_saf bs_set ferns balch csofa surfb drpan drfla'
ST['Ethiopian highland castle']='et_cha et_arm et_set et_stl et_mes et_rtb et_tab et_dsk et_nst et_bed et_sgl et_chs et_war et_scr et_bas et_kit et_snk et_mit et_cof et_jar et_brz et_inj et_hon et_shm et_boa et_bsk et_wea et_kra et_mas et_was et_geb et_loo et_gol et_chd et_cei et_sco et_lan et_flo et_lmp'
ST['New Zealand villa']='nz_cha nz_arm nz_set nz_ver nz_stl nz_tab nz_ktb nz_occ nz_dsk nz_nst nz_bed nz_sgl nz_war nz_dch nz_sid nz_hal nz_box nz_drs nz_kit nz_snk nz_rng nz_saf nz_fir nz_fi2 nz_cop nz_tub nz_jar nz_cak nz_scn nz_tin nz_tea nz_gum nz_fox nz_cri nz_lin nz_cab nz_fer nz_flx nz_hyd nz_prt nz_shl nz_chd nz_pen nz_cei nz_sco nz_owl nz_flo nz_lmp'
ST['Haitian gingerbread house']='hg_cha hg_chp hg_arm hg_rok hg_set hg_bnc hg_par hg_tab hg_dsk hg_nst hg_bed hg_sgl hg_war hg_sid hg_scr hg_bas hg_shf hg_kit hg_snk hg_pil hg_cof hg_bwl hg_sou hg_man hg_hou hg_met hg_fis hg_pnt hg_bnz hg_mnb hg_kay hg_osl hg_mar hg_hib hg_chd hg_pen hg_cei hg_sco hg_lan hg_flo hg_lmp'
ST["Old Sana'a"]='sn_mat sn_ma2 sn_ma3 sn_mas sn_ms2 sn_ms3 sn_arm sn_cha sn_ach sn_low sn_tab sn_dsk sn_nst sn_bed sn_bd3 sn_sgl sn_sg2 sn_war sn_chs sn_scr sn_bsk sn_nic sn_shl sn_kit sn_snk sn_tan sn_jar sn_gra sn_hon sn_sal sn_bin sn_cof sn_qan sn_try sn_sil sn_rug sn_run sn_qam sn_gam sn_chd sn_lan sn_cei sn_sco sn_owl sn_flo sn_lmp sn_wel sn_vin'
ST['Singapore shophouse']='ng_arm ng_bat ng_bed ng_bld ng_bnc ng_cap ng_cei ng_cha ng_con ng_cup ng_dre ng_dsk ng_fan ng_fiv ng_flo ng_frg ng_fru ng_jar ng_kit ng_kop ng_kte ng_kue ng_lmp ng_low ng_mat ng_mor ng_ndl ng_nst ng_orc ng_orh ng_owl ng_pan ng_pen ng_rnd ng_sco ng_set ng_sgl ng_sid ng_sli ng_snk ng_stl ng_stv ng_tab ng_tif ng_til ng_top ng_war'
ST['Buenos Aires patio house']='ba_cha ba_car ba_arm ba_set ba_stl ba_pch ba_pbn ba_tab ba_cen ba_ptb ba_dsk ba_nst ba_bed ba_sgl ba_war ba_dre ba_sid ba_coa ba_kit ba_snk ba_rng ba_gri ba_alj ba_par ba_emp ba_alf ba_med ba_mat ba_sif ba_tru ba_sap ba_crt ba_boc ba_ban ba_ger ba_gep ba_fig ba_nis ba_jaz ba_fil ba_chd ba_pen ba_cei ba_sco ba_owl ba_flo ba_lmp'
ST['Old Havana']='cu_cha cu_arm cu_set cu_rok cu_cen cu_con cu_nst cu_dom cu_bed cu_sgl cu_war cu_scr cu_kit cu_snk cu_wsh cu_chd cu_lan cu_cei cu_sco cu_lmp cu_tre cu_cng cu_bon cu_prc cu_caf cu_foo cu_jug cu_jar cu_hat cu_bas cu_til'
ST['Beijing courtyard']='si_hat si_rnd si_sid si_squ si_drm si_cou si_sst si_stb si_fis si_rck si_pom si_tab si_lon si_sdt si_low si_cof si_dsk si_nst si_kan si_bed si_sgl si_war si_sde si_chs si_cur si_kit si_snk si_hng si_pen si_cei si_flo si_lmp si_sco si_owl si_qin si_erh si_tan si_bur si_dia si_jia si_scr si_scl si_swa si_vas si_gin si_brs si_tea si_haw si_noo si_bao si_htr hi_bad drgeh drwbrd'
ST['Seoul hanok']='hi_cus hi_flc hi_sof hi_arm hi_din hi_tab hi_sob hi_dsk hi_tea hi_nst hi_yo hi_yos hi_bed hi_sgl hi_ban hi_non hi_mun hi_shv hi_chs hi_war hi_bks hi_kit hi_snk hi_hng hi_pen hi_cei hi_flo hi_lmp hi_sco hi_owl hi_gay hi_jng hi_yut hi_bad hi_gon hi_jeg hi_sea hi_jar hi_jrs hi_pyg hi_scr hi_pat hi_kte hi_cel hi_mon hi_tea2 hi_dsh hi_bib ko_kim drmun drsho'
ST['Lagos 1890s']='lg_din lg_arm lg_set lg_eas lg_rok lg_stl lg_par lg_tab lg_nst lg_dsk lg_cut lg_bed lg_sgl lg_cnt lg_rck lg_sid lg_war lg_kit lg_snk lg_hng lg_pen lg_cei lg_flo lg_lmp lg_sco lg_owl lg_jol lg_puf lg_fru lg_stk lg_rib lg_pat lg_qul lg_mng wr_owa treadl dj_mor gm_foos gourds ppalm ferns fan5 drfla'
ST['Tel Aviv 1930s']='tb_arm tb_sof tb_din tb_stl tb_bch tb_tab tb_low tb_nst tb_dsk tb_bed tb_day tb_sid tb_war tb_gls tb_kit tb_snk tb_stv tb_wck tb_pen tb_cei tb_flo tb_lmp tb_owl tb_sco tb_pad tb_til tb_sal tb_mel tb_jug tb_prs tb_enl tb_lin tb_art tb_ldy tb_pla tb_try'
ST['Scottish tower house']='ab_arm ab_chr ab_set ab_sof ab_eas ab_tab ab_tb2 ab_low ab_sid ab_dsk ab_bed ab_box ab_kst ab_cup ab_war ab_boo ab_fir ab_fi2 ab_khe ab_kit ab_snk ab_rng ab_ket ab_crk ab_cst ab_brm ab_pip ab_hrp ab_dia ab_doo ab_skp ab_oat ab_bro ab_crn ab_rug ab_rg2 ab_thr ab_th2 ab_scr ab_hng ab_chd ab_lan ab_cei ab_flo ab_lmp ab_sco ab_owl'
ST['Thai teak']='ta_bed ta_be1 ta_day ta_khr ta_tri ta_mat ta_sof ta_arm ta_chr ta_bnc ta_low ta_din ta_sid ta_ree ta_dsk ta_vty ta_cup ta_war ta_chs ta_bsk ta_kit ta_snk ta_stv ta_mor ta_ste ta_rab ta_pin ta_cel ta_fru ta_cur ta_jar ta_ja3 ta_boa ta_trp ta_mak ta_kmk ta_khi ta_kt1 ta_kt2 ta_sil ta_hat ta_her ta_orc ta_lmp ta_sml ta_tab ta_flo ta_wal wr_tak wr_tkb wr_orc wr_lot hammk'
ST['Puebla']='mx_cha mx_arm mx_sof mx_so1 mx_ban mx_low mx_din mx_dsk mx_sid mx_bed mx_be1 mx_war mx_chs mx_tra mx_kit mx_snk mx_stv mx_cop mx_hod mx_cly mx_mol mx_pan mx_lmp mx_str mx_cnd mx_sco mx_mir mx_pla mx_pap mx_jar mx_vas mx_ora mx_aga mx_ger mx_wrk mx_rck mx_lot mx_top mx_pin wr_mil pcact hammk'
ST['Niger river towns']='dj_sof dj_so1 dj_cha dj_stl dj_low dj_din dj_bed dj_be1 dj_cst dj_wdr dj_shl dj_bsk dj_lmp dj_pnd dj_can dj_mor dj_sto dj_cal dj_tea dj_jar dj_mat dj_sew dj_cot dj_kor dj_mil wr_loo wr_owa wr_yam wr_wir gm_foos qu_man treadl'
ST['Hanoi tube house']='hn_sof hn_arm hn_stl hn_stk hn_tab hn_din hn_bed hn_be1 hn_war hn_cab hn_rck hn_fan hn_wfn hn_hob hn_phi hn_tra hn_pho hn_ban hn_nem hn_vas hn_hat hn_lac hn_rkt hn_shu hn_zit hn_kum hn_drg hn_hrb hn_pmp minis v5 mot_scoot wr_oan badmn kc_ric kc_wok pbons wr_lot dryrk bunk schd'
ST['Queenslander']='qu_squ qu_chr qu_tab qu_tea qu_sid qu_bkc qu_war qu_saf qu_tub qu_lin qu_tan qu_bbq qu_fra qu_lam qu_pav qu_man qu_cri qu_elk qu_lea cn_wsf cn_wch wrock ec_be2 no_bed bs_tre no_drs gr_dre gr_lad gr_lam sc_pen sc_flu no_gas no_frn vstove treadl cf_ham lh_tub lh_van drgla drpan'
ST['Gulf tower']='gy_sof gy_arm gy_chr gy_ice gy_tab gy_din gy_nst gy_bed gy_con gy_chd gy_pen gy_prf gy_spl gy_cty gy_sld gy_snw gy_scp gy_rob gy_vas gy_aqu gy_fal gy_kit gy_mir ko_sho ko_foo gv_arc gv_mob eg_cof oa_dat ps_par on_flo'
ST['Sahara oasis']='oa_mat oa_mt2 oa_cha oa_low oa_din oa_bed oa_be1 oa_che oa_cup oa_shl oa_bas oa_pen oa_pn2 oa_tlm oa_tea oa_dat oa_bow oa_mir ri_puf ri_pil ri_ja2 jo_tnk jo_tea jo_lam'
ST['Granada palace']='na_pol na_hdg na_bwl na_div na_hip na_cup na_che na_bed na_lan na_ln2 na_jar na_jr2 na_dsh na_bth ri_ban ri_bn2 ri_arm ri_tra ri_tea ri_stl ri_sco ri_flo ri_fir ri_buf ri_lut ri_org ps_ort'
ST['Andalusian']='an_cha an_arm an_set an_bnc an_cam an_bed an_be1 an_cup an_lan an_pot an_ger an_wel an_wfo an_fan an_bli an_cas an_bot an_ora an_gaz an_tor ri_rng ri_buf ri_day ri_arc ri_che ri_mir ri_wov ps_ort je_ger no_gui'
ST['Old Cairo']='eg_div eg_dv2 eg_trn eg_lan eg_ln2 eg_che eg_cup eg_bed eg_be1 eg_jug eg_cof eg_kos eg_brd eg_man eg_oud eg_fnt eg_tnt ri_stl ri_puf ri_pil ri_sid ri_nst ri_arc ri_drs ri_cha ri_des ri_bks ri_scr ri_shl ri_tbl ri_ja2 ri_org je_bkg je_ger'
ST['Levant coast']='lv_set lv_arm lv_con lv_tab lv_buf lv_bed lv_be1 lv_wsh lv_sop lv_net lv_orn lv_mez lv_lan je_div je_inc je_tbl je_cha je_nst je_war je_cof je_sid je_pot je_olw je_ger vn_caf vn_cft mlemt ri_org'
ST['Jordan highlands']='jo_mat jo_mt2 jo_bed jo_bin jo_bn3 jo_che jo_coo jo_sup jo_tea jo_cof jo_try jo_rol jo_wel jo_tnk jo_lam je_sto je_cha je_sid je_cof je_pot je_olw je_oil je_spk je_ger je_pom je_lin je_sol je_htr'
ST['Persian']='pe_how pe_hos pe_fig pe_pom pe_rug pe_ru1 pe_rgb pe_run pe_tak pe_psh pe_ps2 pe_bol pe_kor pe_tab pe_bed pe_be2 pe_nic pe_nis pe_che pe_scr pe_san pe_pol pe_pmg pe_sam pe_tea pe_box pe_vas pe_jar pe_bac pe_set pe_lal pe_lus pe_mir pe_til pe_fir hv_low hv_tab hv_chr hv_set hv_arm hv_mir hv_nst hv_cup hv_dsk hv_lan hv_cei uz_dru uz_jug drwdia drwbrd je_ger'
ST['Old Tashkent']='uz_nic uz_niq uz_nis uz_san uz_shl uz_kor uz_korb uz_korg uz_kob uz_kol uz_bol uz_das uz_dsm uz_snd uz_kur uz_bed uz_be2 uz_pal uz_pa2 uz_osh uz_non uz_mel uz_tea uz_jug uz_tap uz_tan uz_hrt uz_scr uz_vin uz_apr uz_qui uz_ros uz_lut uz_dru uz_suz uz_su2 hv_low hv_tab hv_chr hv_mir hv_nst hv_cup hv_lan hv_cei drwdia drwbrd je_pom je_ger'
ST['Seoul modern']='ko_kim ko_jar ko_jas ko_jrs ko_gri ko_pin ko_wai ko_str ko_sob ko_din ko_dsk ko_car ko_mat ko_ma2 ko_rol ko_bed ko_bdc ko_sho ko_tvc ko_com ko_par ko_ben ko_sof ko_chr ko_sto ko_mas ko_air ko_tan ko_pum ko_swi ko_kar ko_tam ko_moo ko_shp ko_sli ko_foo ko_rec ko_cat ko_ven ko_sal ko_lan ko_cei ko_rin ko_doo'
ST['Rajasthan sandstone']='hv_set hv_arm hv_chr hv_mch hv_tak hv_cus hv_swg hv_low hv_lov hv_tab hv_dsk hv_nst hv_che hv_cup hv_bkc hv_chd hv_wat hv_spi hv_jar hv_bed hv_be2 hv_chp hv_prt hv_sco hv_lan hv_cei hv_clo hv_mir'
ST['Himalayan stone and cedar']='hl_sof hl_arm hl_chr hl_sto hl_mat hl_low hl_tab hl_nst hl_che hl_chd hl_cup hl_bas hl_dre hl_bed hl_be2 hl_stv hl_lom hl_fol hl_app hl_nut hl_lan hl_cei hl_sco hl_sha'
ST['Colonial Revival']="cn_sof cn_set cn_chr cn_arm cn_wsf cn_wch cn_hib cn_low cn_tlt cn_wag cn_pan cn_rad cn_tel cn_trn cn_bnj gr_fou gr_ped gr_sid gr_tcl gr_sec gr_man gr_chd gr_hal gr_sco gr_cup gr_pgl gr_mir gr_wis gr_win drwsix drgas car_sedan car_classic boxball topiary hedgl"
ST['Wave house']="on_sof on_so2 on_arm on_chr on_stl on_bnc on_ham on_cof on_din on_sid on_dsk on_bed on_bd1 on_cre on_shl on_nst on_isl on_pnd on_pn2 on_pn3 on_flo on_tab on_sco on_tub on_van on_mir on_rel on_fir on_plt on_bwl drgasw minis tpalm pmonst surfb surfr cp_hmk slounge"
ST['A-frame cabin']="af_sof af_sng af_bnc af_tab af_shr af_shl af_low af_skr af_dry af_wod af_tri af_bed af_lmp af_pnd af_pn3 af_map af_coc sv_fir sv_fnd lo_ski ch_sld bunk tr_sof firwd ct_wood th_log ruglr rugrg wl_ben wl_sto wl_buc throw basket chess"
ST['Apartment tower']='ph_fir ph_cha ph_des ph_box ph_tel ph_per ph_ban og_lad '+' '.join(k for k in ARCH.get('Art Deco',[]))+' rugar rugar1 rugar2 rugar4 rugar5 rugdr rugdr1 rugdr2 rugdr4 grandp barcart globew'
ST['Dacha']="da_stv da_kam da_sof da_rok da_pol da_bed da_be2 da_tab da_buf da_prs da_vlk da_wsh da_tub da_sam da_bas da_msh da_csk da_lam da_whk da_dry vn_caf vn_cof vn_arm vn_lou wrock treadl vgram obed ps_irn ch_stv hammk badmn gd_cld greeh gr_wel sunfr tappl tbirc drysw"
ST['Arctic']="ar_stv ar_hex ar_flu ar_hrv ar_sof ar_arm ar_chr ar_dab ar_tab ar_bed ar_be1 ar_bot ar_grw ar_prk ar_mit ar_hlm ar_snm ar_sld ar_sgn ar_cot ar_lmp ar_rug ar_bks ar_bk2 af_bnc af_dry af_skr af_coc sv_fnd lo_ski lo_sno og_tel ph_tel binoc bh_cei bh_flr dm_pap flrose rugrg ruglr hu_shl drwfou drfla bt_wood"
ST['Turf farm']="tf_chm tf_lo1 tf_hex tf_bed tf_be1 tf_set tf_cup tf_chs tf_sgs tf_swt tf_tls tf_lom tf_frg tf_anv tf_ask tf_sky tf_brd tf_lmp tf_fsh tf_rhu tf_spr tf_wod tn_skn spinw st_yrn lh_din lh_rnd lh_tab lh_stl lh_rge lh_drw lh_nst lh_dsk gr_chn gr_box hu_shl hu_crk hu_chn hu_stl hu_kit af_bnc af_tab af_skr tu_bel wd_dsk wd_peg ct_quil ct_rug ct_rugl ct_enam"
ST['English cottage']="ec_ing ec_sof ec_arm ec_bed ec_be2 ec_jam ec_wel ec_tru ec_tea ec_lam ec_air ec_mol ec_bun mladd tu_wel tu_bks tu_dsk tu_sid tu_bas tu_bs2 tu_eng tu_hod tu_snk tu_cei tu_hiv tu_arb ct_quil grcl gr_win gr_wis du_gat rugrb rugrg rugro flrose bs_boo"
ST['Windmill']="wm_mod wm_sac wm_whl wm_tab wm_din wm_shl wm_bin wm_ben wm_pul wm_rug wm_til wm_mir du_kas du_bed du_hrt du_fot du_chr du_arm du_lea du_tab du_gat du_chd du_tul du_jar du_mir du_snk du_bas du_drw du_upr du_plt gr_lad"
ST['Octagon house']="og_tab og_sta og_set og_lad og_clo og_tel og_rng og_fil og_dum og_rug og_lam og_man bs_ctr bs_din bs_buf bs_lib bs_bks bs_tub bs_nst vbedd vnigh gchr balch faint marbt ferns gasol gaswl treadl gr_dry gr_sle"
ST['Painted row house']="sf_bay sf_fan sf_man sf_scr sf_umb sf_sea sf_dre sf_bed sf_fog sf_pop sf_trm sf_mod bs_hal bs_sof bs_arm bs_chr bs_rok bs_ctr bs_tbl bs_flo bs_gas bs_din bs_dtb bs_buf bs_bks bs_pie bs_mus ferns parlor"
ST['Dutch canal house']="du_kas du_bed du_hrt du_fot du_chr du_arm du_lea du_tab du_gat du_chd du_tul du_jar du_pic du_mir du_snk du_bas du_drw du_upr du_plt"
ST['Crescent']="gr_man gr_arm gr_cha gr_sof gr_rec gr_urn gr_mir gr_sid gr_lib gr_bkc gr_chd gr_hal ne_chd ne_lad ne_atl ne_urn lb_str lb_st2"
ST["Venetian"]="medbk savon frcar refec a_venice a_marco mamph ironl chan3"
ST['Montreal']='bs_sof bs_bd1 bs_bd2 no_fir gr_chd bistro foch no_nst ct_enam'
ST['Orchestra']='or_vio or_vla or_cel or_flu or_obo or_eng or_bcl or_bsn or_rec or_hrn or_flg or_eup or_tim or_bdr or_snr or_cym or_tam or_mar or_xyl or_vib or_glo or_chm or_trp or_cst or_hps or_org or_pod or_std or_chr no_fid no_bas no_cla no_sax no_tru no_tro no_tub cs_hrp grandp no_mus';ST['Band and studio']='el_gtr el_hol el_bas el_vio el_amp el_stk el_ped el_kit el_edr el_syn el_2ti el_ktr el_mod el_drm el_smp el_the el_dj el_con el_mon el_mic el_cnd el_foa keybd digpi speak turnt';
ST['Spa']='gym_mas gym_sna hottub poolp towlw';ST['Club']='tennn slounge umbp poolr pooll mirw bistro foch'
ST['Community garden']='raisedb plntb plntb2 potcl barro wcan rakel raked shovl hosrl beehv coop greeh pherb mherb'
ST['Camping']='ct_camp lantn cooler th_tnt th_cfr th_mug kayak canoe picnic th_fen lo_cht pmat fsto tn_bed tn_lan tn_lit tn_lic tn_skn tn_bun drcnv drcnvw drcnvq drlin drlinw drlinq'
ST['Underground']='platf cofm sofac egg arc drblst rn_bed rn_sc1 lb_crv lb_lad mushl kdraw2 kbase2 island closet hottub gym_sna pscreen projc solr4 wheat1 fridge'
ST['Panel apartment']='tu_chs pl_acc no_ktb no_acc ct_sink ct_drw vn_bul ch_sld lo_ski prubber turnt globew sv_can wardr'
ST['Mobile home']='sv_sof sv_tv sv_rng sv_frg sv_snk sv_lwn sv_mac sv_owl sv_clk sv_tel sv_crt gnome picnic'
ST['Eighties']='pm_gam pm_cas pm_pho sv_bag gym_mir cooler skate'
ST['Bauhaus']='st_lom prubber psnake pcact easel'
ST['Lighthouse']=' '.join(ARCH.get('Lighthouse',[]))+' '+' '.join(a+b for a in('ruglc','ruglr') for b in('','1','2','4','5'))
ST['Paris']=' '.join(ARCH.get('Paris',[]))+' '+' '.join(a+b for a in('rugpg','rugpr') for b in('','1','2','4','5'))
ST['Castle']=' '.join(ARCH.get('Castle',[]))+' '+' '.join(a+b for a in('rugcs','rugdg') for b in('','1','2','4','5'))
ST['Seventies']=' '.join(ARCH.get('Seventies',[]))+' '+' '.join(a+b for a in('rugsh','rugar7') for b in('','1','2','4','5'))+' beanb turnt recds casp hpoth hspid pmonst'
ST['Treehouse']=' '.join(ARCH.get('Treehouse',[]))+' '+' '.join(a+b for a in('ruglf','rugrn') for b in('','1','2','4','5'))+' books books2 candle globew chess firwd ferns pfern basket canoe hammk sleepb'
ST['Tudor']=' '.join(ARCH.get('Tudor',[]))+' '+' '.join(a+b for a in('rugtp','rugtu') for b in('','1','2','4','5'))+' grandp piano books books2 booken globew candle coals firwd chess pfern ferns quilt gclock vgram typew perfum jewel hatbx basket roser hydrb'
ST['Upcycled']=' '.join(ARCH.get('Upcycled',[]))+' '+' '.join(a+b for a in('rugdn','rugrg') for b in('','1','2','4','5'))+' turnt recds books booken candle cork pens backpk bikek hammk raisedb psucc psnake pothos lf_spo lf_rck'
ST['New Orleans']=' '.join(ARCH.get('New Orleans',[]))+' '+' '.join(a+b for a in('rugrr','rugmg') for b in('','1','2','4','5'))+' cswin wrock parlor pstool vgram fanrat fern pfern ferns candle coals quilt books2 booken perfum jewel hatbx mug teas1 wdamask piano keybd grandp cutlc gr_toi vstove'
ST['Postmodern']=' '.join(ARCH.get('Postmodern',[]))+' '+' '.join(a+b for a,q in(('rugcf',('','1','2','4','5')),('rugpz',('','1','2','4'))) for b in q)+' boom casp drang oldtv2 turnt recds grandp globew prubber monst pcact skate lava'
ST['New England coast']=' '
ST['California modern']=' '
ST['Bohemian castle']=' ';ST['French château']=' ';ST['Bavarian']=' '.join(ARCH.get('Alpine',[]))+' lo_nig lo_shl lo_bnc lo_hok lo_la2 lo_tlp lo_drs lo_wst lo_snk lo_bas lo_drw firwd'
ST['Federal']=' '.join(ARCH.get('Federal',[]))+' '+' '.join(a+b for a in('rughk','rugwr') for b in('','1','2','4','5'))+' grandp books books2 booken globew candle coals cfirt firwd rugrb ct_quil hatbx wheel vicebx perfum jewel a_delaw a_emmav a_merien a_harvest a_moon a_pitcher ferns'
ST['Schoolhouse']=' '.join(ARCH.get('Schoolhouse',[]))+' schd schch micro2 globew chalk grcl cork pens cup books books2 booken backpk lunchb hoopw bhoop tethr piano radc bench hitlt crang indpl pscreen projc easel s_mors s_wrig s_tric s_mamm a_iris8 pfern bikek'
ST['Desert modern']=' '.join(ARCH.get('Desert modern',[]))+' sputnik arc swamp flush cluster globefl tripod wphone turnt recds oldtv pcact psucc paloe psnake foch bistro lava olive ptree wspk'
for _p,_s in(('Antique','Victorian'),('Antique','Federal'),('Early 1900s','Craftsman'),('Mid-century','Desert modern'),('Early 1900s','Schoolhouse'),('Early 1900s','Art Nouveau'),('Early 1900s','Art Deco'),('Early 1900s','Glasgow Style'),('Early 1900s','Prairie'),('Early 1900s','Kyoto'),('Early 1900s','Secession'),('Retro 70s to 90s','Postmodern'),('Early 1900s','New Orleans'),('Antique','Eastlake'),('Antique','Moroccan'),('Early 1900s','Tudor')):PE[_p]+=' '+' '.join(ARCH.get(_s,[]))
for _k,_v in dict(Classic='s_garf s_teddy s_chr1 s_chr2 s_chr3 radc radcs radcl kfan',Industrial='wstov pbell ductr boilr radc bxfan epanl',Modern='tankl radp radpt towlw prtac purif hoodc hoodu acout spout humid sphtr',Farmhouse='wstov pbell s_jug hoodk hoodp usink a_harvest a_emmav a_merien',Victorian='radc radcs radcl regvi kfan dfanb pbell s_teddy s_garf s_chr1 s_chr2 s_chr3 a_madx a_dance a_vgself a_gpiano a_bubble a_moon a_horses a_andes a_delaw a_sculls epanl',Craftsman='radc radcs wstov regvi kfan dfanb s_jug s_mors s_wrig a_wave a_iris8 a_sculls a_jatte epanl hoodk',Mediterranean='kachl hoodp hoodk s_kylx a_toledo a_merien a_venice a_marco a_wheat a_apples a_harvest a_pitcher a_boating',Beach='a_boating a_lilies a_irises spout winac',Eclectic='a_lion a_iris8 a_mada a_fbat').items():ST[_k]=(ST.get(_k,'')+' '+_v).strip()
PE['Antique']+=' s_kylx s_jug s_chr1 s_chr2 s_chr3 s_mask s_garf kachl pbell regvi '+' '.join('a_'+x for x in'wave pitcher remb harvest horses delaw andes rocky venice moon toledo iris8 fbat pupils emmav bubble merien marco'.split())
PE['Antique']+=' '+' '.join('a_'+x for x in'basket oyster rialto woodrd winter rhine wheatr hunter lute stoke whaler'.split())+' '
PE['Victorian' if 'Victorian' in PE else 'Antique']+=' '+' '.join('a_'+x for x in'sunfl cypr olean roses olive orchrd shoes vetern violin lgeorg thundr seasid marsei ginger calves ferry calmse applbl rosfru rosbwl teapot peony strawb mongar montma rouen shore peach bridge pines graywe adress hayst vethe'.split())+' '
PE['Early 1900s']+=' a_genera a_redbou a_pinkfl a_stars '
PE['Early 1900s']+=' radc radcs radcl kfan dfanb s_teddy s_wrig boilr a_mada a_lion'
for _h,_s in dict(hanoi='Hanoi tube house',vic='Victorian',craft='Craftsman',villa='Mediterranean',beach='Modern',ranch='Desert modern',tiny='Cottage',lodge='Rustic lodge',school='Schoolhouse',factory='Industrial',barca='Art Nouveau',deco='Art Deco',greek='Federal',glas='Glasgow Style',pomo='Postmodern',shot='New Orleans',prair='Prairie',kyoto='Kyoto',vien='Secession',brown='Eastlake',riad='Moroccan',cargo='Upcycled',tudor='Tudor',treeh='Treehouse',seven='Seventies',castle='Castle',paris='Paris',lhouse='Lighthouse',singa='Singapore shophouse',baire='Buenos Aires patio house',auck='New Zealand villa',sanaa="Old Sana'a",haiti='Haitian gingerbread house',gonda='Ethiopian highland castle',haban='Old Havana',beij='Beijing courtyard',hanok='Seoul hanok',lagos='Lagos 1890s',telav='Tel Aviv 1930s',scot='Scottish tower house',thai='Thai teak',sydn='Sydney terrace',pueb='Puebla',djen='Niger river towns',nasr='Granada palace',andal='Andalusian',gyre='Gulf tower',oasis='Sahara oasis',cairo='Old Cairo',levan='Levant coast',jord='Jordan highlands',tokyo='Contemporary Japanese',stak='Gravity-defying',queen='Queenslander',persi='Persian',tashk='Old Tashkent',hoop='Seoul modern',havel='Rajasthan sandstone',onda='Wave house',cape='Cape Cod',colon='Colonial Revival',himal='Himalayan stone and cedar',recre='Recreation center',libr='Public library',svalb='Arctic',torf='Turf farm',marin='Marina',pent='Apartment tower',cotta='English cottage',dacha='Dacha',mill='Windmill',octa='Octagon house',sheph='Shepherd’s hut',cabo='Railway caboose',afram='A-frame cabin',sanfr='Painted row house',earth='Earth house',dome='Geodesic dome',dutch='Dutch canal house',cresc='Crescent',chato='French château',bavar='Bavarian',bohem='Bohemian castle',calco='California modern',neco='New England coast',farmh='Farmhouse',neocl='Neoclassical',venez='Venetian',montr='Montreal',wald='Cabin',club='Club',sailb='Ocean sailboat',jer='Jerusalem courtyard',grdn='Community garden',prk='Park',splt='Fifties',van='Camping',camper='Camping',tent='Camping',yach='Yacht',hbot='Houseboat',bunkr='Underground',sovi='Panel apartment',mobil='Mobile home',eigh='Eighties',bauh='Bauhaus',swah='Swahili coast',palaf='Island stilt house',finca='Coffee farm',spanish='Spanish Revival',chalet='Alpine').items():ST[_s]+=' mod_'+_h
for _s,_v in {'Rajasthan sandstone': 'wr_car wr_spi wr_lot wr_ast', 'Himalayan stone and cedar': 'wr_bag wr_car', 'Seoul modern': 'wr_go wr_yut wr_ong wr_aba', 'Kyoto': 'wr_go wr_ken wr_sor wr_lot', 'Contemporary Japanese': 'wr_go wr_ken wr_sor', 'Old Cairo': 'wr_lof wr_pap wr_ast', 'Swahili coast': 'sw_bao wr_spi wr_dho wr_orc', 'Moroccan': 'wr_zel wr_ast wr_ros', 'Sahara oasis': 'wr_str wr_ast', 'Persian': 'wr_ros wr_stl wr_ast wr_str', 'Old Tashkent': 'wr_mel wr_ast wr_str wr_ros', 'Andalusian': 'wr_ast wr_zel wr_mor', 'Granada palace': 'wr_ast wr_str wr_ros wr_zel', 'Coffee farm': 'wr_sap wr_orc wr_mil wr_cor', 'Island stilt house': 'wr_ray wr_pot wr_sap', 'Wave house': 'wr_cor wr_orc wr_dom', 'Queenslander': 'wr_nat', 'Dutch canal house': 'wr_sjo wr_mor', 'Windmill': 'wr_sjo', 'Dacha': 'wr_gor', 'Panel apartment': 'wr_gor wr_dom', 'French château': 'wr_pet', 'Paris': 'wr_pet', 'Castle': 'wr_mor', 'Bavarian': 'wr_mor', 'Alpine': 'wr_mor', 'Arctic': 'wr_kub', 'Turf farm': 'wr_kub wr_mor', 'Levant coast': 'wr_ros wr_mor', 'Jordan highlands': 'wr_str', 'Gulf tower': 'wr_dho wr_car wr_str', 'Recreation center': 'wr_tak wr_tkb wr_car wr_sjo wr_kub wr_gor wr_pet wr_sap wr_ray', 'Public library': 'wr_go wr_owa wr_sun wr_oan wr_fan wr_tan wr_aba wr_sor wr_str wr_ast wr_cor wr_wir wr_bag', 'Community garden': 'wr_mil wr_yam wr_pot wr_spi wr_ros wr_mel wr_nat', 'Park': 'wr_pet wr_kub wr_dom wr_lot'}.items():ST[_s]+=' '+_v
T0={i:c for c,q in {'#33506b':'ws_drl ws_imp ws_rot ws_nai ws_pln ws_brl ws_bxs ws_com ws_chg ws_dst','#2f6a5a':'ws_crc ws_jig ws_orb ws_rou ws_tsw ws_msw ws_mst ws_jnt ws_dpr ws_bdp','#a83f38':'ws_chr ws_wld ws_vac ws_crp ws_pnt','#d07a2c':'ws_ang ws_hgu ws_bgr ws_bsn ws_ear ws_stf','#5d7468':'ws_lat ws_bsw ws_scr ws_rtr'}.items() for i in q.split()}   # the colors tools start out in
_WL=set('ws_pbe ws_pbn ws_slt ws_fak ws_drb ws_ext ws_vac ws_glv ws_bfd ws_shd ws_pbt ws_brl ws_chr'.split())
RGT='#ffffff #8e2a2e #b5583a #b98a35 #d8c9a6 #7f8f62 #2f6148 #2f7077 #2b3f66 #7d9bb5 #6a3b5e #b9848a #7a5a44 #3f4247'.split()
_M=json.load(open('site/mats.json'))
import matv
MV=dict(w='oak walnut grainw pine bamboo butcher cherry ebony floor0 floor1 floor2 floor3 blackoak darkpl widep greywash trencw',m='steel alu brass carsil led blade trencc',g='clear mirror carglass',f='linen cotton velvet cord canvas terry teddy denim wool knit shade loop shag plush',l='leather',s='stone stonef marbt concr brick slate terra fstone terraz traver granite quartz nero verde bluest limest plast ctop pebble cobble',c='ceramic',r='rattan jute basketw sisal',p='plas rubber tyre',a='gloss enamel white front',k='paper card')
MV={m:k for k,l in MV.items() for m in l.split()}
VW=dict(w=r'wood|wooden|oak|walnut|pine|timber|teak|cedar|plank|bamboo',m=r'metal|iron|steel|brass|copper|aluminum|chrome|bronze|tin',g=r'glass|mirror|crystal',f=r'fabric|velvet|linen|upholstered|wool|cotton|canvas|quilt|blanket|curtains?|rugs?',l=r'leather',s=r'stone|marble|granite|concrete|brick|slate|clay|terracotta',c=r'ceramic|porcelain|china|pottery|tile',r=r'wicker|rattan|cane|woven|basket',p=r'plastic|rubber|vinyl',k=r'paper|cardboard|book')
MX=dict(q.split(':') for q in 'armch:wf sofa_a:wf greench:w barst:wm plinth:w steels3:mw drawc:w credenza:w suitcase:l daybed:mf globe:gm chand:mg fan:mw dlamp:m paint1:w paint2:w clock:w alarm:m uke:w boom:p chess:w horse:m eleph:w oldtv:wg pcrate2:w hat:f clip:w specs:g watch:m gloves:l casp:p cam:pm binoc:pm clean:p pota:m kettle:m board:w micro:m pan:m chan2:m pipel:m nightc:w coffo:w coffg:w teatb:w cconso:w'.split())
def made_of(e,D):   # letters for what a thing is made of: measured on the model, and for scanned things taken from its words
    r=D.get(e['id'],[0,{}])[1];q={}
    for m,v in r.items():
        k=MV.get(m) or('f' if m.startswith(('pic_rug','pic_rp')) or m in('pic_kyplm',) else '')
        if k:q[k]=q.get(k,0)+v
    out=[k for k,v in sorted(q.items(),key=lambda x:-x[1]) if v>=(.10 if k in 'gm' else .16)];t=(e['n']+' '+e['w']).lower()
    if r.get('black',0)>.15 and re.search(r'\b(iron|metal|steel)\b',t) and 'm' not in out:out.append('m')
    if e['id'] in MX:return MX[e['id']]
    if any(m[0]=='@' for m in r) or not out:out+=[k for k,p in VW.items() if k not in out and re.search(r'\b(%s)\b'%p,t)]
    return ''.join(out)
def RGM(i):
    k='pic_'+(i if 'pic_'+i in _M else i[:-1]);return k if _M.get(k,{}).get('rg') else None
_MG={**{i:'Gym' for i in 'yogam dumbb plybx gm_tmil gm_bike gm_bnch gm_dumb gm_mat'.split()},**{i:'Art studio' for i in 'paints easel spinw ps_maq lf_bob'.split()}}   # filed with their own kind
def tag(K):
    st={i:[] for i in(e['id'] for e in K)};pe={}
    for k,l in ST.items():
        for i in l.split():
            if i in st:st[i].append(k)
    for k,l in PE.items():
        for i in l.split():pe[i]=k
    n={};_D=matv.load([e['id'] for e in K])
    for e in K:
        if e['id'] in _MG:e['g']=_MG[e['id']]
        e['v']=made_of(e,_D) if e['id'][:3]!='mk_' else 'f' if e['g']=='Soft things' and e['mm'] in('linen','cotton','velvet') else 'm' if e['mm']=='alu' else 'a' if e['mm']=='white' else 'w'
        if e['id'] in T0:e['t0']='='+T0[e['id']]
        q=seat_(e)
        if q:e['q']=q
        else:e.pop('q',None)
        if 'refrigerator' in e['w'] and 'fridge' not in e['w']:e['w']+=' fridge'
        if e['g']=='Food' and 'food' not in e['w']:e['w']+=' food'
        if e.get('zs') and e['g']=='Rugs' and 'runner' not in e['w']:e['w']+=' rug carpet'+(' runner' if len(e['zs'])==5 else '')
        if e['g']=='Rugs' and RGM(e['id']):e['mm']=RGM(e['id']);e['t']=RGT   # the color goes into the pattern, not into the fringe
        t=(e['n']+' '+e['w']).lower();r=[k for k,p in RW.items() if re.search(r'\b(%s)\b'%p,t)]
        if e['g'] in('Cars','Trucks and buses','Motorcycles','Garden','Water','Outdoor lights','Driveway','Roof','Fences','Outdoor sports','Play','Tools'):r=['Outdoors']
        for q in RG.get(e['g'],[]):
            if q not in r:r.append(q)
        if e['g']=='Heating and cooling':
            i=e['id']
            if i in('emetr','gmetr','acout','spout'):r=['Outdoors'];e['w']+=' outdoors yard'
            else:
                r=[x for x in r if x!='Outdoors']
                if any(q in t for q in('mechanical','basement','hvac')):r=['Laundry']+[x for x in r if x!='Laundry']
                if not r:r=['Living','Bedroom']
        if e['g']=='Workshop':r=['Workshop']+(['Office'] if 'electronics' in t else [])+(['Laundry'] if e['id'] in _WL else [])
        if e['g']=='Art studio':r=['Art studio','Office']+(['Kids'] if re.search(r'pencil|marker|watercolor|toy|glue',t) else [])+(['Laundry'] if 'sewing' in t else [])
        if e['g']=='Gym':r=['Gym']+(['Outdoors'] if re.search(r'battle|kettlebell$|vault',t) else [])
        if e['g']=='Art':r=list(dict.fromkeys(['Living','Office','Entry']+r))
        if e['g'] in('Seating','Tables','Storage','Lamps','Little things') and not r:r=['Living','Bedroom']
        if e['g']=='Food':r=[x for x in r if x in('Kitchen','Dining')]
        if e['g']=='Stuff' and not r:r=['Kids','Living']
        if e['g'] in('Organizers','Electronics') and not r:r=['Living','Office'] if e['g']=='Electronics' else ['Closet','Kitchen','Office']
        if e['g']=='Clothes':r=['Closet']+[x for x in('Bedroom','Entry','Kids') if (x=='Bedroom' and e['k']=='h') or (x=='Entry' and e['id'] in('hdenj','hblaz','hgwood')) or (x=='Kids' and e['id'] in('hkid','hgplas'))]
        if e['g']=='Personal care':r=['Bathroom','Bedroom']
        if e['g']=='Doors':r=['Living','Bedroom','Entry','Closet','Bathroom']
        if e.get('fe'):   # holiday things: where people really put them
            t2=t+' '+e['n'].lower();r=['Dining','Kitchen','Living'] if e.get('rt')==1 or re.search(r'food|dessert|sweet|drink|plate|tray|dumpling|bread|cookies|bun',t2) else ['Entry','Living','Bedroom'] if e.get('rt')==2 else ['Outdoors'] if e['id'] in('hj_suk','hj_su2','hc_snm','hc_dee','hc_ico','hx_hay','ha_koi','hc_hun') else ['Living','Entry','Dining']
        e['r']=r;e.pop('b',None);b=[k for k,l in PILE.items() if e['id'] in l.split()]
        if b:e['b']=b
        if st[e['id']]:e['y']=st[e['id']]
        else:e.pop('y',None)
        if e['id'] in _K.STYLE12:e['a']=1
        if e['id'].removesuffix('_o') in _U:e['up']=_U[e['id'].removesuffix('_o')]
        else:e.pop('up',None)
        furn=e['g'] in('Seating','Tables','Storage','Lamps','Beds','Electronics','Music','Rugs','Wall art','Little things','Kitchen','Art','Heating and cooling')
        if e['id'] in pe:e['p']=pe[e['id']]
        elif furn:e['p']='Today'
        for x in r:n[x]=n.get(x,0)+1
    print(n)
    import fires;fires.run(K);import water;water.run(K)

