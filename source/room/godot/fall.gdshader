shader_type spatial; render_mode unshaded, blend_mix, depth_draw_never, cull_disabled, world_vertex_coords, ambient_light_disabled;
global uniform vec3 d_amb; global uniform vec3 d_out; global uniform vec4 d_wx;
// rain and snow: a box of drops that travels with the camera; none under a roof
uniform int md=1;   // 1 rain, 2 snow, 3 leaves, 4 sand
uniform bool snow=false; uniform float amt=0.5; uniform vec3 wind=vec3(0.2,0.0,0.1); uniform int bn=0; uniform vec4 bx[48]; uniform vec2 by[48]; uniform mat4 hw=mat4(1.0); uniform float gy=0.0; uniform float nt=0.0; uniform float fw=4.5; uniform float rg=1.0;   // from indoors the box stands farther ahead, outside the windows
const vec3 BOX=vec3(15.0,9.0,15.0); varying float k; varying float al; varying float rr;
void vertex(){
	vec3 cam=CAMERA_POSITION_WORLD; vec3 f=-INV_VIEW_MATRIX[2].xyz; vec3 c=cam+vec3(f.x,0.0,f.z)*fw+vec3(0.0,1.0,0.0); float r=UV2.y; float sp=md==4?0.5+0.5*r:snow?0.75+0.5*r:7.5+1.5*r; float T=TIME; vec3 v=vec3(wind.x,-sp,wind.z); if(md==4) v.xz*=9.0;
	vec3 p=VERTEX*BOX+mod(v*T,BOX); if(snow) p.xz+=vec2(sin(T*(0.7+r)+r*40.0),cos(T*(0.6+r)+r*70.0))*0.18; p=c+mod(p-c,BOX)-BOX*0.5;
	float on=UV2.x<amt&&p.y>gy?1.0:0.0; vec3 h=(hw*vec4(p,1.0)).xyz; for(int i=0;i<bn;i++) if(h.x>bx[i].x&&h.z>bx[i].y&&h.x<bx[i].z&&h.z<bx[i].w&&h.y<by[i].y) on=0.0;
	vec3 q=p-cam; float d=length(q); q/=max(d,0.001); al=smoothstep(0.35,1.2,d)*(1.0-smoothstep(BOX.x*0.42*rg,BOX.x*0.80*rg,d)); vec2 u=UV-0.5; k=u.y; rr=fract(r*7.3);
	if(snow){ float s=(md==3?0.075+0.03*r:md==4?0.0045+0.004*r:0.034+0.030*r)*max(1.0,d*0.22); if(md==3){ float w=T*(1.3+r*1.7)+r*50.0; u=vec2(u.x*cos(w)-u.y*sin(w),u.x*sin(w)+u.y*cos(w)); u.y*=0.35+0.65*abs(cos(w*1.3)); } if(md==4) p+=normalize(v)*u.x*s*26.0*on+INV_VIEW_MATRIX[1].xyz*u.y*s*on; else p+=(INV_VIEW_MATRIX[0].xyz*u.x+INV_VIEW_MATRIX[1].xyz*u.y)*s*on; } else { vec3 a=normalize(v); vec3 b=cross(a,q); p+=(normalize(b+vec3(1e-5))*u.x*(0.0065+0.0026*d)+a*u.y*(0.30+0.24*r))*on; }
	VERTEX=p;
}
void fragment(){ vec2 u=UV*2.0-1.0; float a=snow?smoothstep(1.0,0.25,length(u))*0.95:(1.0-abs(u.x))*(1.0-u.y*u.y)*0.75; if(md==3) a=smoothstep(0.98,0.86,length(u*vec2(1.0,1.6))+0.10*sin(atan(u.y,u.x)*5.0)); vec3 c=(md==3?(rr<0.4?vec3(0.95,0.52,0.06):rr<0.75?vec3(0.85,0.24,0.03):vec3(0.42,0.20,0.07)):md==4?vec3(0.74,0.60,0.44):snow?vec3(1.9,1.98,2.1):vec3(0.86,0.96,1.06))*max(d_amb,vec3(0.16))*0.62; ALBEDO=pow(clamp(c*d_out/(1.0+c*d_out*0.45)*1.15,0.0,1.0),vec3(0.4545)); ALPHA=a*al*(md==4?0.45:1.0); }
