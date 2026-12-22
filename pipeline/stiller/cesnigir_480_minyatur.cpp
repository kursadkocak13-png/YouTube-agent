// Çeşnigir — Divan Defteri için özgün sahne (minyatür stili, cpp-3d-styles #480 teknikleriyle, MIT)
// Kemerli saray odası; çeşnigir bakır sininin kapağını kaldırır, kaşıkla ilk lokmayı tadar; yanda padişahın boş minderi.
#include "src/35/atelier.hpp"
#include "src/35/orange.hpp"
using namespace orange;
static void cover(Stage&s,V p,float lift,float tiltA){
 Local c(s,pose(p+Y*(.05f+.55f*lift),0,tiltA,0));
 loft(s,{{0,.30,.30},{.06,.29,.29},{.16,.24,.24},{.24,.15,.15},{.28,.05,.05},{.33,.04,.04}},rgb(0xc8783a),GOLD,26);
 torus(s,{0,.02f,0},.30f,.30f,.018f,gold,GOLD,26);
 s.egg({0,.36f,0},{.045f,.045f,.045f},gold,GOLD,10,7);
}
static void table(Stage&s,V p){
 Local t(s,pose(p));
 for(int i=0;i<6;i++){float a=i*tau/6;spindle(s,{.36f*sn(a),0,.36f*cs(a)},{.30f*sn(a),.42f,.30f*cs(a)},.03f,.03f,rosewood,WOOD,8);}
 loft(s,{{.42,.56,.56},{.45,.58,.58},{.47,.56,.56}},gold,GOLD,32);           // bakır sini
 torus(s,{0,.47f,0},.57f,.57f,.02f,rosewood,LINE,32);
 for(int j=0;j<3;j++){float a=j*2.1f+.6f;V b={.33f*sn(a),.47f,.33f*cs(a)};
   Local bw(s,pose(b));loft(s,{{0,.07,.07},{.04,.11,.11},{.08,.12,.12}},j?turq:cream,TILE,16);
   s.egg({0,.07f,0},{.1f,.025f,.1f},j==1?berry:clay,CREAM,12,6);}
}
static void cushion(Stage&s,V p){
 block(s,p+Y*.18f,{1.6f,.36f,.9f},berry,FIELD);
 block(s,p+V(0,.62f,-.38f),{1.6f,.55f,.18f},plum,SILK);
 for(float e:{-1.f,1.f}){block(s,p+V(e*.55f,.5f,-.2f),{.42f,.28f,.16f},plum,SILK);torus(s,p+V(e*.55f,.5f,-.11f),.2f,.02f,.012f,gold,GOLD,16);}
}
int main(int argc,char**argv){
 if(argc!=5)return 64;
 int w=atoi(argv[1]),h=atoi(argv[2]),first=atoi(argv[3]),count=atoi(argv[4]);
 for(int i=first;i<first+count;i++){
  Stage s(w,h,2,i/143.f,'b');float t=s.t;
  float width=7.6f-.5f*S(0,1,t);
  s.cam=View(s.W,s.H,{.12f*t,4.6f,14.4f},{0,1.45f,.3f},14.34f/width);
  s.def=parchment;
  // oda
  block(s,{0,2.6f,-1.25f},{9,6,.12f},parchment,BRICK);
  portal(s,{0,0,-1.05f},3.1f,3.9f,lapis,indigo,TILE,true);
  for(float d:{-1.f,1.f}){tree(s,{d*.55f,0,-1.12f},2.4f,77+int(d));portal(s,{d*2.35f,0,-1.0f},1.2f,2.6f,turq,sea,TILE,false);}
  block(s,{0,-.09f,.9f},{9,.18f,4.2f},rgb(0xf4c193),GROUND);
  block(s,{0,.28f,-1.12f},{9,.56f,.1f},indigo,TILE);
  cushion(s,{1.55f,0,-.2f});
  flowers(s,{-1.45f,0,.1f},.9f,45);
  pot(s,{-1.0f,0,.5f},.8f,plum,true);
  // sini ve kapak
  V tbl={.42f,0,.55f};table(s,tbl);
  float lift=S(.08f,.32f,t),taste=g(t,.62f,.12f)+S(.5f,.62f,t)*(1-S(.74f,.86f,t));
  cover(s,tbl+V(.45f*lift,.47f,0),lift,.5f*lift);
  // çeşnigir
  float look=S(.8f,.95f,t);
  Actor c{s,0,{-.38f,0,.6f},rgb(0x1f6f5c),shimmer,cream,1,.08f+.10f*taste,.25f+.3f*S(.4f,.6f,t)-.2f*look,.55f-.5f*look,.15f*taste,.05f};
  c.body();
  V mouth=c.neck+V(.13f,.12f,.2f);
  V bowl=tbl+V(-.02f,.6f,.05f);
  V spoon=mix(mix(bowl,mouth,S(.45f,.62f,t)),bowl+V(.1f,.2f,.1f),S(.78f,.95f,t));
  c.hand(1,spoon,V(.3f,.9f,.2f),.7f);
  c.hand(-1,mix(tbl+V(.2f,.62f,-.1f),tbl+V(.55f,1.0f,0),lift),V(.6f,.4f,0),.5f);
  trace(s,spoon,spoon+V(.05f,-.03f,0),spoon+V(.12f,-.07f,0),spoon+V(.2f,-.1f,0),.012f,.01f,gold,GOLD,8);
  s.egg(spoon+V(.24f,-.11f,0),{.05f,.02f,.035f},gold,GOLD,10,6);
  s.develop([&](Surface a,int x,int y){return paint(s,a,x,y);});
  tooth(s,4,2.41f,.027f);
  s.emit();
 }
}
