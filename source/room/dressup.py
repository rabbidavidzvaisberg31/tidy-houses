"""Hangs fitting clothes on the empty rods of the houses (run once; --write)."""
import json,math,sys;from fixlib import Fix,C
PG={'closet':[(-.78,1.71,0),(-.67,1.71,0),(-.56,1.71,0),(-.45,1.71,0),(-.36,1.71,0),(.36,1.71,0),(.45,1.71,0),(.56,1.71,0),(.67,1.71,0),(.78,1.71,0)],'rail':[(x,1.565,0) for x in(-.465,-.335,-.205,-.075,.055,.185,.315,.445)]}
L={('bauh',98):'cl_rol/#2b2c2e cl_ltr cl_pol cl_vdj cl_bmb . cl_oxf cl_btn cl_vsw','x':0,
('brown',139):'cl_3gr cl_ovc cl_tux cl_vlg . cl_oxf cl_cbl cl_vsw',('bunkr',267):'cl_tux cl_seq cl_box cl_3pn',('bunkr',268):'cl_fbj cl_swp cl_hdb cl_trj',('bunkr',269):'cl_rnc cl_puf cl_flc cl_dns',('bunkr',294):'cl_trp cl_htd cl_sun cl_chm',
('camper',34):'cl_flc cl_rnc cl_dns . cl_btn cl_htd',('chalet',92):'cl_snw cl_cbl cl_flc cl_qzp',('craft',207):'cl_3tw cl_flc cl_crd cl_sun cl_chm',('eigh',100):'cl_bmb cl_sqd cl_pks cl_trj cl_bgj . cl_trp cl_rgb',('finca',94):'cl_max cl_lin cl_lnt cl_stl',
('jer',130):'cl_lin cl_max cl_lnt cl_cov',('lodge',157):'cl_flc cl_puf cl_ovc cl_qzp',('mobil',53):'cl_flc cl_dns cl_htd . cl_btn cl_swp',('palaf',85):'cl_rnc cl_cbl cl_lin cl_flc',('pomo',156):'cl_2db cl_pks cl_jmp cl_box . cl_oxf cl_pol cl_arg',('pomo',177):'cl_trj cl_hcb cl_bbj cl_bgj . cl_pkt cl_bsj',
('prair',183):'cl_3gl cl_trn cl_wrp cl_crd . cl_oxf cl_vst',('ranch',96):'cl_lin cl_dns cl_sun cl_chm',('riad',203):'cl_lin cl_max cl_lnt cl_swt . cl_btn cl_stl',('shot',62):'cl_srs cl_sun cl_wrp cl_sks . cl_lin cl_pol',
('sovi',62):'cl_ovc cl_wrp cl_crd . cl_btn cl_vsw',('sovi',88):'cl_3gr cl_ovr cl_flc . cl_pol',('sovi',116):'cl_pea cl_dns cl_cbl . cl_bgj',('sovi',170):'cl_trn cl_sks cl_rol . cl_oxf',('spanish',102):'cl_lnt cl_max cl_cov cl_srs',('splt',112):'cl_3gl cl_wrp cl_box . cl_oxf cl_arg',('splt',113):'cl_trj cl_dns cl_bsj . cl_btn',
('swah',88):'cl_lin cl_max cl_lnt cl_stl',('tent',43):'cl_rnc cl_qzp cl_dns . cl_flc cl_pfv',('vic',246):'cl_3pn cl_bal cl_vdj cl_lac cl_cap',('vien',267):'cl_tux cl_vlg cl_tls cl_seq cl_ovc . cl_vst cl_oxf',('villa',222):'cl_srs cl_max cl_lnt cl_wrp'}
L.pop('x')
def qm(a,A):B=[0,math.sin(a/2),0,math.cos(a/2)];return [B[3]*A[0]+B[1]*A[2],B[3]*A[1]+B[1]*A[3],B[3]*A[2]-B[1]*A[0],B[3]*A[3]-B[1]*A[1]]
F={};bad=0
for(h,u),txt in L.items():
    f=F.setdefault(h,Fix(h));f.group();r=f.row(u);
    if r[1]=='rackd':f._m(r);r[1]='rackn';txt=' '.join(txt.replace('.',' ').split()[:7])
    c=C[r[1]];pg=PG.get(r[1]) or r[1]!='closet' and [tuple(c['pg'][i:i+3]) for i in range(0,len(c['pg']),3)];ys=sorted({p[1] for p in pg},reverse=True);yw,(X,Y,Z)=r[4],r[3];co,si=math.cos(yw),math.sin(yw)
    if [q for q in f.L if q[6]==u]:print('not empty',h,u);continue
    for lv,part in enumerate(txt.split('.')):
        P=sorted(p for p in pg if p[1]==ys[min(lv,len(ys)-1)]);ids=part.split();st=len(P)/max(len(ids),1);floor=ys[1]+.06 if len(ys)>1 and lv==0 else .06
        for k,i in enumerate(ids):
            i,_,t=i.partition('/');
            if i not in C:print('no',i);bad=1;continue
            p=P[min(int((k+.5)*st),len(P)-1)];hs=C[i]['hs'];ln=C[i]['s'][2]/2-hs[2]
            if p[1]-ln<.03 or (len(ys)>1 and lv==0 and ln>p[1]-.10):print(h,u,i,'too long',round(ln,2),p[1]);bad=1;continue
            if len(ys)>1 and lv==1 and any(1 for _ in ()):pass
            # the piece turns a quarter round and hangs from its hook: local (x,y,z) -> (-? ) worked out from the quaternion
            q=[.5,.5,-.5,.5];x,y,z,w=q;v=hs;tx,ty,tz=2*(y*v[2]-z*v[1]),2*(z*v[0]-x*v[2]),2*(x*v[1]-y*v[0]);R=(v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx);d=(p[0]-R[0],p[1]-R[1],p[2]-R[2])
            tn=t or (C[i]['t'][(k*2+u)%len(C[i]['t'])] if C[i].get('t') else None);n=f.add(i,X+d[0]*co+d[2]*si,Y+d[1],Z-d[0]*si+d[2]*co,0,tn);o=f.row(n);o[4]=yw;o[5]=qm(yw,q);o[6]=u
if '--write' in sys.argv and not bad:[f.save() for f in F.values()]
