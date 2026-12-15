#version 330 core
uniform vec2 res;
uniform float t;
out vec4 frag;
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
int number(ivec2 c){int a[9]=int[9](4,9,2,3,5,7,8,1,6);return a[c.y*3+c.x];}
int pattern(int n){int a[9]=int[9](16,257,273,325,341,365,381,495,511);return a[n-1];}
vec2 scene(vec3 p){
 float floorD=p.y+0.20;
 vec2 cell=clamp(floor(p.xz+1.5),vec2(0),vec2(2)); vec2 q=p.xz-(cell-1.);
 float tile=1e3, stud=1e3;
 if(all(greaterThanEqual(cell,vec2(0)))&&all(lessThan(cell,vec2(3)))){
  tile=box(vec3(q.x,p.y,q.y),vec3(.459,.12,.459))-.017;
  int n=number(ivec2(cell));int mask=pattern(n);
  for(int bit=0;bit<9;bit++){if((mask & (1<<bit))!=0){vec2 ix=vec2(bit%3,bit/3);vec2 d=q-(ix-1.)*.225;stud=min(stud,length(vec3(d.x,(p.y-.151)*1.45,d.y))-.067);}}
 }
 vec2 v=vec2(floorD,0.); if(tile<v.x)v=vec2(tile,1.);if(stud<v.x)v=vec2(stud,2.);return v;
}
vec3 normal(vec3 p){vec2 e=vec2(.0015,0.);return normalize(vec3(scene(p+e.xyy).x-scene(p-e.xyy).x,scene(p+e.yxy).x-scene(p-e.yxy).x,scene(p+e.yyx).x-scene(p-e.yyx).x));}
float shadow(vec3 p,vec3 l){float s=1.,d=.02;for(int i=0;i<22;i++){float h=scene(p+l*d).x;s=min(s,10.*h/d);d+=clamp(h,.025,.32);if(h<.001||d>4.)break;}return clamp(s,0.,1.);}
void main(){vec2 uv=(2.*gl_FragCoord.xy-res)/res.y;float ang=.22+.18*sin(t*6.2831853);vec3 ro=vec3(3.9*sin(ang),4.2,4.0*cos(ang)),ta=vec3(0.,0.,0.);vec3 f=normalize(ta-ro),r=normalize(cross(f,vec3(0,1,0))),up=cross(r,f);vec3 rd=normalize(f*2.30+r*uv.x+up*uv.y);
 float d=0.;vec2 hit;for(int i=0;i<85;i++){hit=scene(ro+rd*d);if(hit.x<.0015||d>15.)break;d+=max(.001,hit.x*.77);}
 vec3 col=vec3(.012,.018,.016);if(d<15.&&hit.x<.0015){vec3 p=ro+rd*d,n=normal(p),l=normalize(vec3(-2.7,4.,-1.7)),l2=normalize(vec3(2.,2.,3.));float sh=shadow(p+n*.008,l);float dif=max(dot(n,l),0.);float sp=pow(max(dot(n,normalize(l-rd)),0.),hit.y==2.?44.:22.);float rim=pow(1.-max(dot(n,-rd),0.),3.);vec3 base=hit.y==0.?vec3(.037,.044,.039):(hit.y==1.?vec3(.20,.115,.057):vec3(.67,.43,.19));
 float grain=sin(p.x*94.+sin(p.z*17.)*2.)*.005+sin(p.z*76.)*.003; if(hit.y>0.)base+=grain;
 col=base*(.24+.76*dif*sh+.23*max(dot(n,l2),0.))+vec3(1.,.83,.55)*sp*sh*(hit.y>0.?.65:.06)+vec3(.35,.48,.44)*rim*.12;
 if(hit.y==0.)col=mix(vec3(.012,.018,.016),col,exp(-.14*dot(p.xz,p.xz)));
 }
 col=pow(clamp(col,0.,1.),vec3(.4545));col*=1.-.22*dot(uv*.52,uv*.52);frag=vec4(col,1.);}
