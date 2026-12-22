// Divan Defteri — Çeşnigir, gravür baskı stili (cpp-3d-styles #305 motoru, MIT). Özgün sahneler.
// kullanım: ./render <çekim H|1|2|3|4> <w> <h> <ilk kare> <adet>   (30 fps, ham RGB stdout)
#include "a.hpp"
using namespace shigure;
static const V plaster=rgb(0xe9d6b0),copper=rgb(0xc8783a),rug=rgb(0x8a1629);

static void sky(Stage&s){s.grid(32,14,Sky,[&](float u,float v){return Point({(u-.5f)*40,14*(v-.1f),-12},paper,u,v);});}
static void floorp(Stage&s){s.grid(40,20,Bridge,[&](float u,float v){return Point({(u-.5f)*10,.3f,-1.6f+5.f*v},pine,u*6,v*3);});}
// sivri kemerli pencereli arka duvar
static void wall(Stage&s,float cx,float aw,float top){
    auto archX=[&](float v,float k){return k*(aw*(v<.6f?1:sqrt(pos(1-sq((v-.6f)/.4f)))));};
    for(int k:{-1,1}){
        s.grid(8,20,Harbor,[&](float u,float v){float y=.3f+top*v;return Point({cx+mix(archX(v,k),k*14.f,u),y,-1.6f},plaster,u,v);});
        cord(s,[&](float v){return V(cx+archX(v,k),.3f+top*v,-1.58f);},.03f,.03f,crimson,Braid,30,6);
    }
    s.grid(30,8,Harbor,[&](float u,float v){return Point({cx+(u-.5f)*56,.3f+top+8*v,-1.6f},plaster,u,v);});
    box(s,{cx,.55f,-1.57f},{28,.5f,.03f},azur,Bale);
    s.grid(24,24,Harbor,[&](float u,float v){return Point({cx+3.6f,-1+12*v,-1.6f+8*u},plaster,u,v);});box(s,{cx+3.58f,.55f,1.f},{.03f,.5f,2.6f},azur,Bale);
}
// Topkapı mutfak bacaları: sıra kubbeler ve uzun bacalar (uzakta)
static void chimneys(Stage&s,float T){
    for(int j=0;j<7;j++){
        V p={-3.f+1.f*j,.2f,-9.f};
        orb(s,p+Y*1.25f,{.45f,.4f,.3f},charcoal,Far,16);
        box(s,p+Y*.75f,{.5f,.5f,.25f},charcoal,Far);
        cylinder(s,p+Y*1.5f,p+Y*2.6f,.09f,.07f,charcoal,Far,8);
        orb(s,p+Y*2.65f,{.13f,.06f,.13f},charcoal,Far,8);
        for(int i=0;i<4;i++){float a=frac(T*.18f+i*.25f+j*.13f);orb(s,p+V(.3f*a+.05f*sn(j+i),2.7f+1.4f*a,0),gray(.12f+.25f*a),mist,Wake,10);}
    }
    for(int j=0;j<3;j++){V p={-2.6f+2.4f*j,.2f,-8.f};orb(s,p+Y*1.6f,{.16f,1.25f,.16f},rgb(0x1c3330),Far,12);}
}
static void dish(Stage&s,V tb){
    cylinder(s,tb,tb+Y*.42f,.07f,.07f,pine,Timber,12);
    cylinder(s,tb+Y*.42f,tb+Y*.47f,.46f,.46f,ochre,Timber,40);
    cord(s,[&](float u){return tb+Y*.47f+orient(u*tau,0,.46f);},.012f,.012f,pine,Braid,48,6);
    cylinder(s,tb+Y*.47f,tb+Y*.5f,.26f,.24f,rgb(0xd59a52),Timber,30);
    orb(s,tb+Y*.52f,{.2f,.05f,.2f},paper,Paper,20);
}
static void cover(Stage&s,Frame f){
    Local c(s,f);
    s.grid(30,10,Lamp,[&](float u,float v){return Point(orient(u*tau,.17f*(1-v*v),.26f*v),copper,u,v);},true);
    orb(s,{0,.19f,0},{.03f,.03f,.03f},ochre,Disk,10);
    cord(s,[&](float u){return orient(u*tau,0,.26f);},.01f,.01f,ochre,Braid,40,6);
}
static void steam(Stage&s,V p,float T,int n,float h){
    for(int i=0;i<n;i++){float a=frac(T*.35f+i/float(n));orb(s,p+V(.05f*sn(i*2.3f+T)+.08f*a,h*a,.05f*cs(i*1.7f)),gray(.025f+.06f*a),paper,Wake,10);}
}
static void fire(Stage&s,V p,float T,float w){
    for(int i=0;i<7;i++){float x=(i/6.f-.5f)*w;float h=.18f+.1f*sn(17*T+i*2.1f);orb(s,p+V(x,h*.5f,.04f*sn(i)),{.05f,h*.5f,.045f},i%2?persimmon:ochre,Flame,10);}
}
static void cushion(Stage&s,V p){ // padişahın boş minderi + yastık
    box(s,p+Y*.12f,{.75f,.12f,.45f},rug,Bale);
    cord(s,[&](float u){return p+V(-.75f+1.5f*u,.245f,.45f);},.015f,.015f,ochre,Braid,20,6);
    box(s,p+V(0,.48f,-.38f),{.72f,.28f,.1f},crimson,Bale);
    for(int k:{-1,1})orb(s,p+V(k*.42f,.38f,-.22f),{.16f,.12f,.09f},ochre,Braid,12);
}
// çeşnigir: g.whole konumu, lift = kapak, bite = kaşık ağızda
struct Taster{
    Stage&s;V tb;float lift,bite;
    void run(Gust g){
        Porter P(s,g);
        V mouth=P.head(0,-.066f,.11f);
        Frame cf=pose(tb+V(.05f+.35f*lift,.5f+.42f*lift,.08f*lift),0,0,-.5f*lift);
        if(bite>=0){
            P.ov=true;
            P.tgt[0]=cf(-.2f,-.02f,0);
            V bowl=mix(tb+V(-.02f,.56f,.02f),mouth,S(0,1,bite));
            V away=unit(V(.15f,-.55f,.35f));
            P.tgt[1]=bowl+away*.28f;
            P.run();
            s.stick(P.tgt[1],bowl,.009f,ochre,Handle,6);
            orb(s,bowl,{.035f,.014f,.028f},ochre,Disk,10);
        }else{
            g.shaft=cf;
            Porter Q(s,g);Q.run();
        }
        dish(s,tb);cover(s,cf);
    }
};
int main(int argc,char**argv){
    if(argc!=6)return 64;
    char shot=argv[1][0];int w=atoi(argv[2]),h=atoi(argv[3]),f0=atoi(argv[4]),n=atoi(argv[5]);
    for(int f=f0;f<f0+n;f++){
        float T=f/30.f;
        Stage s(w,h,2,.76f+.01f*sn(T*1.3f),'a');
        Gust g(.76f);g.whole=pose({});g.drain=0;g.catching=0;g.toss=.5f;
        V tb={.02f,.3f,.38f};
        if(shot=='H'||shot=='1'||shot=='3'||shot=='4'){
            float lift,bite=-1;V eye,focus;float sc;
            if(shot=='H'){ // kanca 4.07 sn: kapak hemen kalkar, kamera yaklaşır
                lift=S(0,1.6f,T);g.lean=.3f*lift;
                focus={.25f,1.2f,.15f};eye=focus+V(-2.2f+.4f*S(0,4,T),.45f,3.6f-1.1f*S(0,4,T));sc=2.75f;
            }else if(shot=='1'){ // 4.6 sn: kaşık ağza
                lift=1;bite=S(.6f,2.4f,T);g.lean=.3f;
                focus={.35f,1.45f,.2f};eye=focus+V(-1.7f+.2f*S(0,4.6f,T),.1f,2.6f-.4f*S(0,4.6f,T));sc=2.9f;
            }else if(shot=='3'){ // 4.41 sn: boş minderden tadıcıya pan
                lift=1;bite=S(1.6f,3.4f,T);g.lean=.3f;
                float p=S(0,3.f,T);
                focus=mix(V(-1.7f,.9f,.2f),V(.2f,1.1f,.2f),p);eye=focus+V(-.5f,.6f,5.2f-1.4f*p);sc=2.3f;
            }else{ // 4.2 sn: soru; kapak kapalı, yüze yavaş itiş
                lift=.15f;g.lean=.05f;
                focus={.45f,1.75f,.1f};eye=focus+V(-1.5f,-.1f,3.1f-1.f*S(0,4.2f,T));sc=3.f;
            }
            s.cam=View(s.W,s.H,eye,focus,sc);
            sky(s);floorp(s);wall(s,-.4f,.62f,2.9f);chimneys(s,T);
            Taster{s,tb,lift,bite}.run(g);
            cushion(s,{-1.75f,.3f,.15f});
            if(shot!='4')steam(s,tb+V(-.12f,.56f,-.12f),T,6,.3f);
            for(int k:{-1,1})cylinder(s,V(.95f*k-.4f,.3f,-1.5f),V(.95f*k-.4f,2.3f,-1.5f),.05f,.05f,ochre,Timber,10);
        }else{ // 2: Topkapı mutfağı, 5 sn — kazanlar, ateş, iki aşçı
            float p=S(0,5.f,T);
            V focus={-1.4f+2.8f*p,1.15f,-.6f};V eye=focus+V(-.3f,.7f,4.2f);
            s.cam=View(s.W,s.H,eye,focus,2.f);
            sky(s);floorp(s);wall(s,-.2f,.9f,3.4f);chimneys(s,T);
            for(int j=0;j<3;j++){
                V c={-1.4f+1.4f*j,.3f,-.7f};
                box(s,c+Y*.12f,{.45f,.12f,.4f},sumi,Timber);
                fire(s,c+V(0,.24f,.35f),T+j,.5f);
                cylinder(s,c+Y*.3f,c+Y*.78f,.3f,.38f,copper,Timber,28);
                cord(s,[&](float u){return c+Y*.78f+orient(u*tau,0,.38f);},.02f,.02f,ochre,Braid,40,6);
                orb(s,c+Y*.76f,{.34f,.03f,.34f},paper,Paper,16);
                steam(s,c+Y*.8f,T+j*.7f,8,.8f);
            }
            for(int j=0;j<2;j++){
                V c={-1.4f+2.8f*j,.3f,-.7f};
                // aşçı: kazanın önünde, kepçeyle karıştırır
                Frame F=pose(c+V(-.227f,0,-.093f),1.11f);
                float a=T*2.4f+j*1.7f;
                V top=c+V(.12f*cs(a),1.05f,.12f*sn(a));
                V low=c+V(.18f*cs(a),.7f,.18f*sn(a));
                {
                    Local L(s,F);
                    Gust q(.76f);q.whole=pose({});q.drain=0;q.catching=0;q.toss=.5f;q.lean=.35f;
                    q.shaft=pose(F.inverse(top));
                    Porter P(s,q);P.ov=true;P.tgt[0]=F.inverse(top);P.tgt[1]=F.inverse(mix(top,low,.45f));P.run();
                }
                s.stick(top+Y*.08f,low,.014f,pine,Handle,6);
            }
        }
        Block{s,g}.print();
        s.emit();
    }
}
