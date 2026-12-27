"""Flues, ducts and pipes that the game carries on up to the ceiling of the room.
item -> [x, z, half width (or radius), half depth (0: round), how far below the item's top it ends, material, tint]; x, z from the middle of the piece, from the wall for wall pieces"""
CU='#d08a5a'
UP=dict(furn=[[-.314,-.024,.15,.17,0,'alu',0],[.119,-.024,.2,.2,.23,'alu',0],[.359,.356,.027,0,.03,'plas',0],[.454,.176,.013,0,.19,'black',0]],
 wheat1=[[-.022,-.034,.05,0,0,'alu',0],[-.152,-.034,.0115,0,.06,'brass',CU],[.108,-.034,.0115,0,.06,'brass',CU],[.228,.086,.009,0,.31,'brass','#f0d050']],
 wheat2=[[-.152,-.004,.0115,0,0,'brass',CU],[.108,-.004,.0115,0,0,'brass',CU]],
 boilr=[[.047,-.176,.09,0,.02,'alu',0],[.227,.084,.016,0,0,'brass',CU],[.447,.084,.016,0,0,'brass',CU]],
 wstov=[[.045,-.119,.074,0,0,'black',0]],pbell=[[0,-.083,.065,0,0,'black',0]],kachl=[[0,-.112,.06,0,0,'black',0]],
 epanl=[[x,.05,.014,0,0,'alu',0] for x in(-.1,0,.11)],epanl_o=[[x,.05,.014,0,0,'alu',0] for x in(-.071,.029,.139)],tankl=[[0,.10,.05,0,0,'alu',0]],hoodc=[[0,.14,.16,.14,0,'steel',0]],
 cs_fir=[[0,-.305,.33,.155,.03,'stonef','#d9cdb8']],sv_fir=[[0,0,.080,0,0,'black',0]],vstove=[[0,-.272,.075,0,0,'black',0]],gw_ran=[[0,-.235,.065,0,0,'black',0]],vn_rng=[[-.36,-.246,.065,0,0,'plas',0]],bs_rng=[[0,-.251,.075,0,0,'black',0]],ky_kam=[[0,-.19,.065,0,0,'black',0]],
 wsoft=[[x,-.182,.0115,0,0,'brass',CU] for x in(-.25,-.15)],cg_stv=[[0,-.33,.074,0,.01,'black',0]],th_stv=[[0,-.05,.075,0,.01,'black',0]],lh_stv=[[0,-.102,.062,0,0,'black',0]],dfire=[[0,0,.1,0,.01,'enamel',0]],
 bk_air=[[-.28,-.108,.129,0,.01,'alu','#dcddde'],[.28,-.108,.129,0,.01,'alu','#dcddde']],bk_wat=[[.5,-.058,.020,0,.02,'steel','#dcddde']],cf_fog=[[.52,-.288,.069,0,.01,'steel','#a09c9a']],pl_stv=[[-.3,-.233,.073,0,.01,'black','#505050']],
 cg_hod=[[0,.339,.087,0,.01,'steel','#dadbdd']],ri_hod=[[0,.142,.296,.130,.004,'matte','#f3eee3']],tu_hod=[[0,.143,.376,.142,.006,'brass','#93573a']])
