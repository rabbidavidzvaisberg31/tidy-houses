shader_type spatial; render_mode unshaded, cull_back, ambient_light_disabled;
// a flat mirror: shows the picture taken by a camera standing where your reflected eye would be.
// eo is where the eye was at that moment. When it has moved on since, what is seen in the glass is shifted as things two metres behind it would be, so that it keeps still between two pictures
uniform sampler2D mt : filter_linear, repeat_disable; uniform vec3 mo; uniform vec3 mu; uniform vec3 mv; uniform vec3 eo; uniform vec3 mn; uniform float ms = 1.0; varying vec3 w;
void vertex(){ VERTEX+=NORMAL*0.0008; w=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; }
void fragment(){
	vec3 e=CAMERA_POSITION_WORLD; vec3 v=w-e; float a=max(-dot(v,mn),0.001); float b=max(dot(eo-w,mn),0.001);
	vec3 p=w+v*(2.0/a); vec3 q=eo+(p-eo)*(b/(b+2.0)); vec3 o=q-w; float l=length(o); vec3 d=w+o*(1.0-smoothstep(0.12,0.45,l/ms))-mo;
	float k=0.022*smoothstep(0.002,0.01,l);   // past the edge of the picture its last bit is drawn out, but not the shine of the frame
	ALBEDO=textureLod(mt,clamp(vec2(dot(d,mu),dot(d,mv)),k,1.0-k),0.0).rgb*vec3(0.965,0.975,0.97);
}
