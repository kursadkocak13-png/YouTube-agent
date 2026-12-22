// At the forest line. The lit cabin remains still against four banks of firs.
#include "ridge.hpp"
V moon(V d,float t){
 float x=(d.x+.018f)/.085f,y=(d.y-.006f)/.085f;
 float r=sqrt(x*x+y*y);
 V c=mix(col(0x080f2a),col(0x336595),ss(.069f,-.067f,d.y));
 c+=V(.12f,.227f,.379f)*expf(-2.81f*abs(r-1));
 if(r<1.002f){
  V n(x,y,sqrt(sat(1-r*r)));
  float k=fbm3(n*3.2f,5);
  float h=fbm3(n*V(19,22,20),4);
  float mare=ss(-.09f,.37f,k+.21f*h+.37f*x+.107f);
  float shade=.902f+.11f*k+.078f*h-.317f*mare;
  float crater=length(V(x+.006f,y+.547f,0));
  shade+=.115f*gauss((crater-.029f)/.006f)-.142f*gauss(crater/.022f);
  float angle=atan2f(y+.547f,x+.006f);
  shade+=.105f*gauss(crater/.247f)*sat(.66f+noise(angle*7,crater*.67f));
  V land=V(.726f,.991f,1.23f)*(shade*(.86f+.22f*n.z+.085f*y));
  c=mix(c,land,ss(1.002f,.995f,r));
 }
 float cloud=fbm((d.x-.0019f*t)*9.7f,d.y*49.1f,4);
 float bank=ss(.303f,1.221f,cloud);
 c=mix(c,V(.067f,.13f,.196f),(.19f+.32f*ss(0,-.086f,d.y))*bank);
 float mountain=-.062f+.009f*fbm(d.x*18,37,5)+.157f*abs(d.x);
 float shade=ss(mountain+.008f,mountain-.006f,d.y);
 return mix(c,V(.036f,.087f,.131f),shade*.82f);
}
Frame skyfield(Stage&S,float t){
 Frame bg(S.w0,S.h0);
 for(int j=0;j<bg.h;j++)for(int i=0;i<bg.w;i++){
  V d=unit(S.eye.ray(2*i+1,2*j+1));
  bg(i,j)=moon(d,t);
 }
 RNG G{16265};
 for(int k=0;k<438;++k){
  V p(G.s()*.212f,G.span(-.01f,.13f),-1);
  float b=G.span(.06f,.56f)*(.66f+.33f*sin(2*t+k))*(1-ss(.079f,.093f,length(V(p.x+.018f,p.y-.006f,0)) )*.1f);
  int i=(S.eye.shiftX+dot(p,S.eye.u)*S.eye.f)/2,j=(S.eye.shiftY-dot(p,S.eye.v)*S.eye.f)/2;
  if(i<1||i>=bg.w-1||j<1||j>=bg.h-1||length(V(p.x+.018f,p.y-.006f,0))<.097f)continue;
  bg(i,j)+=rime*b;
 }
 return bg;
}

const V K=col(0x050917);
void cesnigir(Stage&S,float t){
 V o(-1.05f,0,0);
 auto P=[&](float x,float y){return o+V(x,y,0);};
 // kaftan eteği ve gövde
 S.pipe(10,18,[&](float u){return Point{P(.02f*u,-.25f-2.4f*u),K,.42f+.5f*u*u,HIDE};});
 S.oval(P(0,-.45f),V(.5f,.85f,.36f),K,HIDE);
 // baş, burun, sakal
 S.oval(P(.06f,.72f),V(.25f,.3f,.24f),K,HIDE);
 S.oval(P(.3f,.7f),V(.07f,.05f,.05f),K,HIDE);
 S.oval(P(.22f,.42f),V(.15f,.21f,.15f),K,HIDE,Axes{}.turn(Z,-.35f));
 // sarık + kavuk
 S.oval(P(-.02f,1.07f),V(.4f,.3f,.37f),K,HIDE);
 S.oval(P(-.04f,1.38f),V(.2f,.3f,.2f),K,HIDE);
 S.pipe(3,8,[&](float u){return Point{P(-.04f,1.62f+.12f*u),K,.06f*(1-u),HIDE};});
 // sol kol: sini tutar
 V sh=P(.2f,.15f),el=P(.62f,-.42f),hd=P(1.05f,-.45f);
 S.pipe(6,10,[&](float u){V q=u<.5f?mix(sh,el,u*2):mix(el,hd,u*2-1);return Point{q,K,.15f-.05f*u,HIDE};});
 V tr=P(1.45f,-.48f);
 S.oval(tr,V(.62f,.035f,.4f),K,HIDE);
 S.oval(tr+V(0,.04f,0),V(.42f,.1f,.3f),K,HIDE);
 // kapak: hafif kaldırılmış, eğik
 float lift=ss(.3f,2.f,t);
 Axes A=Axes{}.turn(Z,-.45f*lift);
 V cv=tr+V(.15f*lift,.08f+.35f*lift,0);
 S.mesh(24,8,[&](float u,float v){float a=u*TAU,r=.44f*sin(v*PI*.5f+.0001f),h=.36f*cos(v*PI*.5f);return Point{cv+A(V(r*cos(a),h,r*sin(a))),K,0,HIDE};});
 S.oval(cv+A(V(0,.4f,0)),V(.05f,.05f,.05f),K,HIDE);
 // sağ kol: kaşık sahandan ağza
 float bite=ss(2.2f,3.6f,t)-ss(4.6f,5.6f,t);
 V sh2=P(.05f,.12f);
 V spoon=mix(tr+V(-.05f,.12f,0),P(.33f,.55f),bite);
 V el2=P(.38f,-.55f+.35f*bite);
 S.pipe(6,10,[&](float u){V q=u<.5f?mix(sh2,el2,u*2):mix(el2,spoon+V(-.08f,-.06f,0),u*2-1);return Point{q,K,.15f-.06f*u,HIDE};});
 S.pipe(4,6,[&](float u){return Point{mix(spoon+V(-.12f,-.1f,0),spoon,u),K,.022f,HIDE};});
 S.oval(spoon+V(.03f,.02f,0),V(.06f,.025f,.04f),K,HIDE);
}
void palace(Stage&S){
 // sırt üstünde kubbe ve iki minare silueti
 for(int j=0;j<2;j++){
  float x=j?3.35f:-3.6f,z=4.63f,y=ridge(x,z)-.05f,k=j?.6f:1.f;
  S.oval(V(x,y+.55f*k,z),V(.62f,.55f,.5f)*k,black,WALL);
  S.face({V(x-.7f*k,y,z),black,0,WALL},{V(x+.7f*k,y,z),black,0,WALL},{V(x+.7f*k,y+.55f*k,z),black,0,WALL},{V(x-.7f*k,y+.55f*k,z),black,0,WALL});
  for(float d:{-1.f,1.f}){
   float mx=x+d*1.05f*k;
   S.pipe(4,8,[&](float u){return Point{V(mx,y+u*2.1f*k,z),black,.07f*k,WALL};});
   S.oval(V(mx,y+1.55f*k,z),V(.11f,.04f,.11f)*k,black,WALL);
   S.pipe(3,8,[&](float u){return Point{V(mx,y+2.1f*k+u*.45f*k,z),black,.08f*k*(1-u),WALL};});
  }
 }
}
void haze(Stage&S,float t){
 int w=S.w0/2,h=S.h0/2;
 Frame mistline(w,h);
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){
  float u=float(i)/w,v=float(j)/h;
  float layer=fbm(u*6-t*.139f,v*21,4);
  float cloud=ss(-.761f,.938f,layer)*ss(.524f,.846f,v)*ss(1.013f,.769f,v);
  float drift=ss(.54f,.806f,v)*ss(.998f,.82f,v)*(.76f+.24f*fbm(u*9-t*.331f,v*23,4));
  mistline(i,j)=V(.061f*cloud,.048f*drift,.022f*cloud);
 }
 for(int j=int(.511f*S.h);j<S.h;++j)for(int i=0;i<S.w;++i){
  int k=j*S.w+i;float z=S.z[k];
  V q=mistline.sample(i*.25f,j*.25f);
  S.image.px[k]+=V(.39f,.76f,1.21f)*(q.x*ss(20.13f,26.22f,z)+q.y*ss(21.74f,34.12f,z)+q.z*.27f);
 }
 // sahandan yükselen buhar
 RNG R{54681};
 V src=V(-1.05f+1.45f,-.38f,0);
 for(int i=0;i<90;i++){
  float born=R.span(-1.5f,6.f),dt=t-born;
  V speed=V(R.span(-.08f,.12f),R.span(.25f,.5f),R.span(-.1f,.1f));
  float radius=R.span(.04f,.12f),a=R.r();
  if(dt<0||dt>2.2f)continue;
  V p=src+speed*dt+V(.07f*sin(3*dt+a*TAU),0,0);
  V q=S.eye.scan(p);
  float size=radius*(1+dt*1.6f)*S.eye.f/q.z;
  float weight=ss(0,.3f,dt)*ss(2.2f,.6f,dt)*.11f;
  for(int j=max(0,int(q.y-size));j<min(S.h,int(q.y+size+1));j++)
  for(int i=max(0,int(q.x-size));i<min(S.w,int(q.x+size+1));i++){
   int k=j*S.w+i;float r=(sq(q.x-i)+sq(q.y-j))/sq(size);
   if(r>1||q.z>S.z[k])continue;
   V c=mix(V(.152f,.263f,.451f),V(.882f,1.132f,1.506f),ss(.09f,.47f,lum(S.image.px[k])));
   S.image.px[k]=mix(S.image.px[k],c,weight*sq(1-r));
  }
 }
}
void draw(int W,int H,int f){
 float t=f/24.f;
 Stage S(W,H,2);
 S.aim(V(-.069f+.14f*t/6,.014f,28),V(-.124f,.075f,0),15.5f-.6f*ss(.06f,5.61f,t));
 Frame sky=skyfield(S,t);
 cesnigir(S,t);ridgeLine(S);palace(S);flock(S,t);
 S.resolve([&](int k,V p,V N,V E,Film a){
  if(a.tag==LAMP)return a.c*1.43f;
  if(a.tag==FIR||a.tag==ROCK||a.tag==WALL)return mix(black,V(.013f,.030f,.056f),.91f*ss(6.59f,2.85f,p.z));
  if(a.tag==FEATHER)return V(.012f,.027f,.048f);
  float rim=sq(sat(1-dot(N,E)));
  float sky=sat(dot(N,unit(V(.26f,.69f,-.31f))));
  return a.c+rime*(rim*sky*.087f);
 },[&](V d){
  float z=dot(d,S.eye.n);
  return sky.sample((S.w*.5f+S.eye.f*dot(d,S.eye.u)/z)*.5f-.5f,(S.h*.5f-S.eye.f*dot(d,S.eye.v)/z)*.5f-.5f);
 });
 haze(S,t);
 S.print(28,0,8,.021f,.008f,.911f).write();
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 initNoise();
 int w=atoi(argv[2]),h=atoi(argv[3]),f=atoi(argv[4]),count=atoi(argv[5]);
 for(int i=0;i<count;++i)draw(w,h,f+i);
}
