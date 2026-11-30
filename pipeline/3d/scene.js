import * as THREE from './node_modules/three/build/three.module.js';
const W=720,H=1280;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H); R.setPixelRatio(1); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFSoftShadowMap;
R.toneMapping=THREE.ACESFilmicToneMapping; R.outputColorSpace=THREE.SRGBColorSpace;
document.body.appendChild(R.domElement);
const cam=new THREE.PerspectiveCamera(40,W/H,0.1,500);
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,flatShading:true,roughness:0.85,...o});
const mesh=(g,m,cast=true)=>{const x=new THREE.Mesh(g,m);x.castShadow=cast;x.receiveShadow=true;return x};
const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647);

// ---------- builders ----------
function person({body=0x1f6f78,hat='sarik',hatc=0xf4f1ea,sash=0xb8262f,beard=false}={}){
  const g=new THREE.Group(), skin=M(0xd9a078), bm=M(body), dark=M(0x1a1420);
  const kaftan=mesh(new THREE.CylinderGeometry(0.26,0.5,1.25,10),bm); kaftan.position.y=0.95; g.add(kaftan);
  const s=mesh(new THREE.CylinderGeometry(0.33,0.36,0.12,10),M(sash)); s.position.y=1.2; g.add(s);
  const legs=[]; for(const x of[-0.14,0.14]){const p=new THREE.Group();p.position.set(x,0.42,0);const l=mesh(new THREE.CylinderGeometry(0.08,0.08,0.42,6),dark);l.position.y=-0.21;p.add(l);g.add(p);legs.push(p)}
  const arms=[]; for(const x of[-0.33,0.33]){const p=new THREE.Group();p.position.set(x,1.5,0);const a=mesh(new THREE.CylinderGeometry(0.075,0.07,0.6,6),bm);a.position.y=-0.3;p.add(a);const h=mesh(new THREE.SphereGeometry(0.09,6,5),skin);h.position.y=-0.62;p.add(h);g.add(p);arms.push(p)}
  const head=mesh(new THREE.SphereGeometry(0.22,10,8),skin); head.position.y=1.82; g.add(head);
  const must=mesh(new THREE.BoxGeometry(0.22,0.04,0.05),dark); must.position.set(0,1.76,0.2); g.add(must);
  for(const x of[-0.08,0.08]){const e=mesh(new THREE.SphereGeometry(0.03,5,4),dark);e.position.set(x,1.86,0.2);g.add(e)}
  if(beard){const b=mesh(new THREE.ConeGeometry(0.16,0.3,8),dark);b.rotation.x=Math.PI;b.position.set(0,1.62,0.1);g.add(b)}
  const hm=M(hatc);
  if(hat==='sarik'){const t=mesh(new THREE.SphereGeometry(0.3,10,8),hm);t.scale.set(1,0.62,1);t.position.y=2.05;g.add(t);const c=mesh(new THREE.SphereGeometry(0.1,6,5),M(0xb8262f));c.position.y=2.2;g.add(c)}
  if(hat==='kavuk'){const t=mesh(new THREE.SphereGeometry(0.38,12,10),hm);t.scale.set(1,1.15,1);t.position.y=2.2;g.add(t);
    const j=mesh(new THREE.SphereGeometry(0.07,6,5),M(0xe9b949,{metalness:0.6,roughness:0.3}));j.position.set(0,2.35,0.34);g.add(j);
    const pl=mesh(new THREE.ConeGeometry(0.06,0.5,6),M(0xb8262f));pl.position.set(0.05,2.65,0.3);pl.rotation.z=-0.3;g.add(pl)}
  if(hat==='fes'){const t=mesh(new THREE.CylinderGeometry(0.17,0.21,0.32,10),M(0xb8262f));t.position.y=2.08;g.add(t);const q=mesh(new THREE.CylinderGeometry(0.015,0.015,0.2,4),M(0x1a1420));q.position.set(0.1,2.15,-0.12);q.rotation.z=0.5;g.add(q)}
  if(hat==='bork'){const t=mesh(new THREE.CylinderGeometry(0.15,0.24,0.5,8),hm);t.position.set(0,2.2,-0.08);t.rotation.x=-0.5;g.add(t)}
  g.userData={legs,arms};
  return g;
}
function pose(p,{walk=null,arm=0}={}){const {legs,arms}=p.userData;
  const a=walk==null?0:Math.sin(walk)*0.5; legs[0].rotation.x=a; legs[1].rotation.x=-a; arms[0].rotation.x=-a*0.7;
  arms[1].rotation.x=a*0.7*(1-arm)-2.8*arm; p.children[0].position.y=0.95+(walk==null?0:Math.abs(Math.sin(walk))*0.05)}
function mosque(sc,x,z,s,c=0x2d2347){const m=M(c),g=new THREE.Group();
  const b=mesh(new THREE.BoxGeometry(6,2,6),m);b.position.y=1;g.add(b);
  const d=mesh(new THREE.SphereGeometry(2.6,16,8,0,Math.PI*2,0,Math.PI/2),m);d.position.y=2.6;g.add(d);
  const dr=mesh(new THREE.CylinderGeometry(2.6,2.6,0.7,16),m);dr.position.y=2.3;g.add(dr);
  for(const[dx,dz]of[[-3,0],[3,0],[0,-3],[0,3]]){const h=mesh(new THREE.SphereGeometry(1.2,12,6,0,Math.PI*2,0,Math.PI/2),m);h.position.set(dx,2,dz);g.add(h)}
  for(const[dx,dz]of[[-4,-4],[4,-4],[-4,4],[4,4]]){const t=mesh(new THREE.CylinderGeometry(0.2,0.25,9,8),m);t.position.set(dx,4.5,dz);g.add(t);
    const sf=mesh(new THREE.CylinderGeometry(0.4,0.4,0.2,8),m);sf.position.set(dx,7,dz);g.add(sf);const k=mesh(new THREE.ConeGeometry(0.25,1.4,8),m);k.position.set(dx,9.7,dz);g.add(k)}
  g.position.set(x,0,z);g.scale.setScalar(s);sc.add(g);return g}
function torch(sc,x,y,z,col=0xff8a3a){const g=new THREE.Group();g.position.set(x,y,z);
  const st=mesh(new THREE.CylinderGeometry(0.04,0.04,0.8,5),M(0x4a3326));g.add(st);
  const f=new THREE.Mesh(new THREE.ConeGeometry(0.12,0.35,6),new THREE.MeshBasicMaterial({color:0xffc060}));f.position.y=0.55;g.add(f);
  const l=new THREE.PointLight(col,6,9,1.6);l.position.y=0.7;g.add(l);sc.add(g);g.userData={f,l};return g}
function flicker(t,tr,i){const k=1+0.25*Math.sin(t*17+i*3)*Math.sin(t*7.3+i);tr.userData.l.intensity=6*k;tr.userData.f.scale.set(1,k,1)}
function tulip(col){const g=new THREE.Group();const st=mesh(new THREE.CylinderGeometry(0.03,0.04,1,5),M(0x3f7d3a));st.position.y=0.5;g.add(st);
  const lf=mesh(new THREE.ConeGeometry(0.12,0.6,4),M(0x3f7d3a));lf.position.set(0.1,0.3,0);lf.rotation.z=-0.4;g.add(lf);
  const h=new THREE.Group();h.position.y=1;const cup=mesh(new THREE.CylinderGeometry(0.17,0.08,0.3,6,1,true),M(col,{side:THREE.DoubleSide}));cup.position.y=0.15;h.add(cup);g.add(h);g.userData={h};return g}
function ground(sc,c,size=200){const p=mesh(new THREE.PlaneGeometry(size,size),M(c),false);p.rotation.x=-Math.PI/2;sc.add(p);return p}
function sky(sc,top,bot){sc.background=new THREE.Color(bot);
  const g=new THREE.SphereGeometry(200,32,16);const m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:new THREE.Color(top)},b:{value:new THREE.Color(bot)}},
  vertexShader:'varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'uniform vec3 a,b;varying float h;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-0.05,0.45,h)),1.);}'});sc.add(new THREE.Mesh(g,m))}
function sun(sc,c,i,pos){const d=new THREE.DirectionalLight(c,i);d.position.set(...pos);d.castShadow=true;d.shadow.mapSize.set(1024,1024);
  Object.assign(d.shadow.camera,{left:-20,right:20,top:20,bottom:-20,near:1,far:120});sc.add(d);return d}
const ease=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)}, lerp=(a,b,x)=>a+(b-a)*x;

// ---------- sets ----------
const SETS={};
SETS.city=(()=>{const sc=new THREE.Scene();sky(sc,0x2a1f4d,0xf2a65a);sc.fog=new THREE.Fog(0xe08a5a,30,140);
  sc.add(new THREE.HemisphereLight(0xffc89a,0x2a1f4d,0.9));sun(sc,0xffb070,2.2,[-30,12,-40]);
  const sea=mesh(new THREE.PlaneGeometry(400,400,60,60),M(0x8a5a7a,{roughness:0.25,metalness:0.3}),false);sea.rotation.x=-Math.PI/2;sc.add(sea);
  const land=mesh(new THREE.BoxGeometry(160,3,60),M(0x3a2a55));land.position.set(0,0,-55);sc.add(land);
  mosque(sc,-8,-40,1.6);mosque(sc,18,-52,1.2);mosque(sc,-30,-60,1.0);
  const r=rnd(7);for(let i=0;i<70;i++){const h=1+r()*4;const b=mesh(new THREE.BoxGeometry(2+r()*3,h,2+r()*3),M(0x4a3866));b.position.set(-70+r()*140,1.5+h/2,-30-r()*30);sc.add(b)}
  const s=new THREE.Mesh(new THREE.SphereGeometry(5,24,16),new THREE.MeshBasicMaterial({color:0xffd27a,fog:false}));s.position.set(25,10,-120);sc.add(s);
  return{sc,run(t,d){cam.position.set(lerp(-4,4,t/d),lerp(9,6,t/d),lerp(34,22,t/d));cam.lookAt(0,1,-40)}}})();
SETS.bazaar=(()=>{const sc=new THREE.Scene();sky(sc,0x88b4d8,0xf3e6c8);sc.fog=new THREE.Fog(0xe7c79a,15,60);
  sc.add(new THREE.HemisphereLight(0xfff0d8,0x8a5a3c,1.2));sun(sc,0xfff0d0,2.5,[8,14,6]);ground(sc,0x9a6a4a);
  const shut=[];for(const side of[-1,1])for(let k=0;k<6;k++){const z=-k*4;const g=new THREE.Group();g.position.set(side*4,0,z);
    const w=mesh(new THREE.BoxGeometry(0.6,4,3.8),M(0xa8714c));w.position.set(side*0.3,2,0);g.add(w);
    const aw=mesh(new THREE.BoxGeometry(1.4,0.1,3.6),M(k%2?0xb8262f:0x1f6f78));aw.position.set(-side*0.5,3.1,0);aw.rotation.z=side*0.35;g.add(aw);
    for(let j=0;j<3;j++){const p=mesh(new THREE.SphereGeometry(0.25,8,6),M(0xe9b949));p.position.set(-side*0.3,1.0,-1+j);g.add(p)}
    const sh=mesh(new THREE.BoxGeometry(0.08,2.8,3.6),M(0x4a3326));sh.position.set(-side*0.05,4.5,0);g.add(sh);shut.push(sh);sc.add(g)}
  const roof=mesh(new THREE.BoxGeometry(9,0.4,30),M(0x6e3f2a));roof.position.set(0,4.6,-10);sc.add(roof);
  const P=[person({body:0xb8262f,hatc:0xf3e6c8,sash:0xe9b949,beard:true}),person({body:0x6b4b8a,hat:'bork',hatc:0xd9d0c0}),person({body:0x2c3e74}),person({body:0x7a4d2c,hat:'bork',hatc:0xd9d0c0})];
  P.forEach(p=>sc.add(p));
  return{sc,run(t,d){shut.forEach((s,i)=>{const k=Math.floor(i%6);s.position.y=lerp(4.5,1.4,ease((t-0.4-k*0.55)/0.6))});
    const z=lerp(-18,-4,t/d);P.forEach((p,i)=>{p.position.set([0,-1,1,0][i],0,z-[0,1.4,1.6,2.8][i]);pose(p,{walk:t*7+i,arm:i==0?ease(t-0.5)*(0.6+0.4*Math.sin(t*3)):0})});
    cam.position.set(1.2,1.6,z+5.5);cam.lookAt(0,1.6,z-2)}}})();
SETS.name=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x1a0810);sc.fog=new THREE.Fog(0x1a0810,6,20);
  sc.add(new THREE.HemisphereLight(0xff9a7a,0x200810,0.5));const k=sun(sc,0xffd0a0,2.2,[3,5,6]);const rim=new THREE.PointLight(0xff2030,30,12);rim.position.set(-2,3,-2);sc.add(rim);
  ground(sc,0x2a0c14);const p=person({body:0xb8262f,hatc:0xf3e6c8,sash:0xe9b949,beard:true});sc.add(p);
  return{sc,run(t,d){pose(p,{arm:ease(t/0.6)});const a=lerp(-0.5,0.3,t/d);cam.position.set(Math.sin(a)*3.4,1.9,Math.cos(a)*3.4);cam.lookAt(0,1.7,0)}}})();
SETS.garden=(()=>{const sc=new THREE.Scene();sky(sc,0x0f1330,0x39457a);sc.fog=new THREE.Fog(0x1d2752,12,50);
  sc.add(new THREE.HemisphereLight(0x8899ff,0x101020,0.6));sun(sc,0x9aa8ff,0.8,[-6,10,8]);ground(sc,0x24402a);
  const pav=new THREE.Group();const base=mesh(new THREE.BoxGeometry(8,0.4,5),M(0xe8dcc0));base.position.y=0.2;pav.add(base);
  for(const x of[-3.5,-1.2,1.2,3.5])for(const z of[-2,2]){const c=mesh(new THREE.CylinderGeometry(0.15,0.15,3,8),M(0xe8dcc0));c.position.set(x,1.9,z);pav.add(c)}
  const roof=mesh(new THREE.ConeGeometry(5.5,2,4),M(0x8c2f39));roof.position.y=4.4;roof.rotation.y=Math.PI/4;roof.scale.z=0.65;pav.add(roof);pav.position.set(0,0,-8);sc.add(pav);
  const L=[];for(let i=0;i<8;i++){const g=new THREE.Group();const l=new THREE.Mesh(new THREE.SphereGeometry(0.22,10,8),new THREE.MeshBasicMaterial({color:0xffb050}));g.add(l);
    const pl=new THREE.PointLight(0xffa040,3,6,1.5);g.add(pl);g.position.set(-5+i*1.45,3.2+Math.sin(i)*0.3,-4.5);sc.add(g);L.push(g)}
  const T=[];const r=rnd(3);for(let i=0;i<120;i++){const tl=tulip([0xd12a3a,0xe9b949,0xe86a92][i%3]);tl.position.set(-7+r()*14,0,-5.5+r()*5);tl.scale.setScalar(0.7+r()*0.5);sc.add(tl);T.push(tl)}
  const P=[person({body:0x8b5fbf}),person({body:0xe9b949,hat:'kavuk',beard:true}),person({body:0x1f6f78})];P.forEach((p,i)=>{p.position.set(-2.2+i*2.2,0.4,-8);sc.add(p)});
  return{sc,T,run(t,d,wilt=0){T.forEach((tl,i)=>{tl.rotation.z=Math.sin(t*1.6+i)*0.08+wilt*(0.9+0.3*Math.sin(i));tl.userData.h.rotation.z=wilt*1.2});
    L.forEach((g,i)=>g.position.y=3.2+Math.sin(t*1.3+i)*0.1);P.forEach((p,i)=>pose(p,{arm:0.3+0.3*Math.sin(t*4+i)}));
    cam.position.set(lerp(-2,2,t/d),2.0,lerp(8,5.5,t/d));cam.lookAt(0,1.5,-6)}}})();
function crowdSet(withGate){const sc=new THREE.Scene();sky(sc,0x05060f,0x2a1020);sc.fog=new THREE.Fog(0x14081a,10,45);
  sc.add(new THREE.HemisphereLight(0x5060a0,0x100508,0.35));ground(sc,0x1c1418);
  if(withGate){const st=M(0x4a4060);const g=new THREE.Group();const wall=mesh(new THREE.BoxGeometry(16,6,2),st);wall.position.y=3;g.add(wall);
    for(const x of[-3.2,3.2]){const tw=mesh(new THREE.CylinderGeometry(1.4,1.5,9,8),st);tw.position.set(x,4.5,0.8);g.add(tw);const cn=mesh(new THREE.ConeGeometry(1.7,3.5,8),M(0x2a2140));cn.position.set(x,10.7,0.8);g.add(cn)}
    const door=mesh(new THREE.BoxGeometry(3,4.4,0.3),M(0x0b0914));door.position.set(0,2.2,1.05);g.add(door);g.position.z=-14;sc.add(g);const gs=new THREE.SpotLight(0xff9a60,45,40,0.5,0.7,1.2);gs.position.set(0,1,0);gs.target=wall;sc.add(gs);for(const x of[-2,2]){const tr=torch(sc,x,3.2,-12.8);sc.userData.gt=(sc.userData.gt||[]).concat(tr)}}
  else mosque(sc,0,-32,1.3,0x1a1430);
  const P=[],TR=[];const r=rnd(withGate?5:11);for(let i=0;i<60;i++){const p=person({body:[0x2a2030,0x3a2a28,0x202838][i%3],hat:i%2?'bork':'sarik',hatc:0x8a8070});
    p.position.set(-6+r()*12,0,-10+r()*14+(withGate?-2:0));p.rotation.y=Math.PI+(-0.3+r()*0.6);sc.add(p);P.push(p);
    if(i%4==0){const tr=torch(sc,0,0,0);tr.userData.owner=p;TR.push(tr)}}
  return{sc,run(t,d,n=60){P.forEach((p,i)=>{p.visible=i<n;pose(p,{arm:i%2?0.6+0.3*Math.sin(t*3+i):0})});
    TR.forEach((tr,i)=>{const o=tr.userData.owner;tr.visible=o.visible;tr.position.set(o.position.x+0.35,2.3,o.position.z);flicker(t,tr,i)});
    if(withGate){(sc.userData.gt||[]).forEach((tr,i)=>flicker(t,tr,i+9));cam.position.set(0,lerp(3,2.4,t/d),lerp(8,4,t/d));cam.lookAt(0,4,-14)}else{cam.position.set(lerp(3,-3,t/d),2.6,9);cam.lookAt(0,1.8,-6)}}}}
SETS.crowd=crowdSet(false); SETS.gate=crowdSet(true);
SETS.throne=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x120609);sc.fog=new THREE.Fog(0x120609,8,30);
  const hemi=new THREE.HemisphereLight(0xffb080,0x200810,0.5);sc.add(hemi);ground(sc,0x5a2433);
  const carpet=mesh(new THREE.BoxGeometry(2.4,0.02,14),M(0xb8262f),false);carpet.position.set(0,0.01,0);sc.add(carpet);
  for(const x of[-4,4])for(let k=0;k<4;k++){const c=mesh(new THREE.CylinderGeometry(0.35,0.4,7,10),M(0x6a2a3a));c.position.set(x,3.5,-k*3.5+2);sc.add(c)}
  const gold=M(0xe9b949,{metalness:0.7,roughness:0.35});const th=new THREE.Group();
  const seat=mesh(new THREE.BoxGeometry(2.2,0.9,1.6),gold);seat.position.y=0.45;th.add(seat);const back=mesh(new THREE.BoxGeometry(2,3,0.3),gold);back.position.set(0,2,-0.7);th.add(back);
  const cush=mesh(new THREE.BoxGeometry(1.6,2.4,0.1),M(0xb8262f));cush.position.set(0,2,-0.52);th.add(cush);const orb=mesh(new THREE.SphereGeometry(0.2,10,8),gold);orb.position.set(0,3.7,-0.7);th.add(orb);
  th.position.set(0,0.2,-6);sc.add(th);
  const spot=new THREE.SpotLight(0xffd090,120,25,0.5,0.5,1.5);spot.position.set(0,9,-2);spot.target=th;spot.castShadow=true;sc.add(spot);
  const S=person({body:0xe9b949,hat:'kavuk',beard:true});sc.add(S);const I=person({body:0x1f6f78,hat:'kavuk',sash:0xe9b949,beard:true});sc.add(I);
  I.traverse(o=>{if(o.material){o.material=o.material.clone();o.material.transparent=true}});
  return{sc,run(t,d,mode){if(mode==='sacrifice'){S.position.set(0,1.05,-5.9);S.scale.setScalar(1);pose(S,{arm:ease((t-0.8)/0.5)*0.7});
      const f=Math.max(0,1-ease((t-1.2)/1.2));I.visible=f>0.01;I.position.set(-2,0,-2);I.rotation.y=0.6;I.traverse(o=>{if(o.material)o.material.opacity=f});
      spot.intensity=120;cam.position.set(lerp(2.5,1.5,t/d),2.2,lerp(4,2.5,t/d));cam.lookAt(-0.5,1.8,-5)}
    else{I.visible=false;const w=ease((t-0.8)/(d-1));S.position.set(lerp(0,5,w),w>0?0:1.05,lerp(-5.9,-3,w));S.rotation.y=w>0?Math.PI/2:0;pose(S,{walk:w>0&&w<1?t*6:null});
      spot.intensity=lerp(120,25,ease(t/d));hemi.intensity=lerp(0.5,0.15,ease(t/d));cam.position.set(0,2.4,lerp(3,0.5,t/d));cam.lookAt(0,2,-6)}}}})();
SETS.wilt=(()=>{const g=SETS.garden;const petals=[];const r=rnd(9);
  for(let i=0;i<50;i++){const p=new THREE.Mesh(new THREE.CircleGeometry(0.08,6),new THREE.MeshBasicMaterial({color:i%2?0xd12a3a:0xe86a92,side:THREE.DoubleSide}));
    p.userData={x:-5+r()*10,z:-4+r()*7,s:0.6+r(),o:r()*6};g.sc.add(p);p.visible=false;petals.push(p)}
  return{sc:g.sc,run(t,d){g.run(t,d,ease(t/d));petals.forEach(p=>{p.visible=true;const u=p.userData;p.position.set(u.x+Math.sin(t*2+u.o)*0.4,4-((t*u.s+u.o)%4.5),u.z);p.rotation.set(t*2+u.o,t+u.o,0)});
    cam.position.set(0,1.6,lerp(5,3.5,t/d));cam.lookAt(0,0.8,-3)},cleanup(){petals.forEach(p=>p.visible=false)}}})();
SETS.door=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x050204);sc.fog=new THREE.Fog(0x050204,6,25);
  sc.add(new THREE.HemisphereLight(0x8070a0,0x050204,0.3));ground(sc,0x241818);
  const wall=mesh(new THREE.BoxGeometry(14,8,0.6),M(0x2a1b33));wall.position.set(0,4,-6);sc.add(wall);
  const glowp=new THREE.Mesh(new THREE.PlaneGeometry(3,5),new THREE.MeshBasicMaterial({color:0xffd27a}));glowp.position.set(0,2.5,-5.69);sc.add(glowp);
  const L=new THREE.PointLight(0xffc070,30,14,1.4);L.position.set(0,2.5,-4.6);sc.add(L);
  const dl=mesh(new THREE.BoxGeometry(1.5,5,0.2),M(0x3b1d14)),dr=dl.clone();sc.add(dl,dr);
  const p=person({body:0xb8262f,hatc:0xf3e6c8,sash:0xe9b949,beard:true});sc.add(p);
  return{sc,run(t,d){const w=ease(t/(d*0.45));p.position.set(0,0,lerp(1,-5.6,w));p.rotation.y=Math.PI;pose(p,{walk:w<1?t*7:null});
    const c=ease((t-d*0.62)/(d*0.2));dl.position.set(lerp(-2.25,-0.75,c),2.5,-5.4);dr.position.set(lerp(2.25,0.75,c),2.5,-5.4);L.intensity=30*(1-c*0.9);
    p.visible=c<0.98;cam.position.set(0,1.8,lerp(4.5,3,t/d));cam.lookAt(0,2,-6)}}})();


// ======== Genç Osman sets ========
function kavukMesh(){const g=new THREE.Group();const t=mesh(new THREE.SphereGeometry(0.38,12,10),M(0xf4f1ea));t.scale.set(1,1.15,1);g.add(t);
  const j=mesh(new THREE.SphereGeometry(0.07,6,5),M(0xe9b949,{metalness:0.6,roughness:0.3}));j.position.set(0,0.15,0.34);g.add(j);
  const pl=mesh(new THREE.ConeGeometry(0.06,0.5,6),M(0xb8262f));pl.position.set(0.05,0.45,0.3);pl.rotation.z=-0.3;g.add(pl);return g}
SETS.youngThrone=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x120a14);sc.fog=new THREE.Fog(0x120a14,8,30);
  sc.add(new THREE.HemisphereLight(0xffc0a0,0x200810,0.55));ground(sc,0x3a1a2a);
  const carpet=mesh(new THREE.BoxGeometry(2.4,0.02,14),M(0x2c3e74),false);carpet.position.y=0.01;sc.add(carpet);
  for(const x of[-4,4])for(let k=0;k<4;k++){const c=mesh(new THREE.CylinderGeometry(0.35,0.4,7,10),M(0x4a2a4a));c.position.set(x,3.5,-k*3.5+2);sc.add(c)}
  const gold=M(0xe9b949,{metalness:0.7,roughness:0.35});const th=new THREE.Group();
  const seat=mesh(new THREE.BoxGeometry(2.2,0.9,1.6),gold);seat.position.y=0.45;th.add(seat);const back=mesh(new THREE.BoxGeometry(2,3,0.3),gold);back.position.set(0,2,-0.7);th.add(back);
  const cush=mesh(new THREE.BoxGeometry(1.6,2.4,0.1),M(0x2c3e74));cush.position.set(0,2,-0.52);th.add(cush);th.position.set(0,0.2,-6);sc.add(th);
  const spot=new THREE.SpotLight(0xffe0b0,140,25,0.5,0.5,1.5);spot.position.set(0,9,-2);spot.target=th;spot.castShadow=true;sc.add(spot);
  const S=person({body:0x2c3e74,hat:'kavuk',sash:0xe9b949});sc.add(S);
  const K=kavukMesh();K.visible=false;sc.add(K);
  return{sc,runP(t,d,p){if(p.mode==='final'){S.visible=false;K.visible=true;const f=ease(t/1.0);
      K.position.set(lerp(0.3,0,f),lerp(4.5,1.45,f*f),-5.9+0.4*f);K.rotation.set(0,0,lerp(1.2,0.35,f));
      spot.intensity=lerp(140,40,ease(t/d));cam.position.set(0,lerp(2.6,2.0,t/d),lerp(1,-1.5,t/d));cam.lookAt(0,1.4,-6)}
    else{S.visible=true;K.visible=false;S.position.set(0,1.05,-5.9);pose(S,{arm:0});spot.intensity=140;
      const a=lerp(0.35,-0.15,t/d);const R2=lerp(7,5.8,t/d);cam.position.set(Math.sin(a)*R2,2.6,-5.9+Math.cos(a)*R2);cam.lookAt(0,2.3,-6)}}}})();
SETS.rain=(()=>{const sc=new THREE.Scene();sky(sc,0x3a4250,0x8a929e);sc.fog=new THREE.Fog(0x6a727e,8,45);
  sc.add(new THREE.HemisphereLight(0xb0b8c8,0x303030,1.0));sun(sc,0xc0c8d8,0.8,[5,12,8]);ground(sc,0x4a4438);
  const P=[];for(let r=0;r<6;r++)for(let c=0;c<3;c++){const p=person({body:[0x7a2030,0x2c3e74,0x5a4a3a][c],hat:'bork',hatc:0xe0dcd0});p.position.set(-1.6+c*1.6+(r%2)*0.3,0,-r*2.2);p.rotation.y=0;sc.add(p);P.push(p)}
  const N=1500,pos=new Float32Array(N*6),geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.BufferAttribute(pos,3));
  const rain=new THREE.LineSegments(geo,new THREE.LineBasicMaterial({color:0xcfd8e8,transparent:true,opacity:0.5}));sc.add(rain);const r=rnd(5);const base=[];for(let i=0;i<N;i++)base.push([-12+r()*24,r()*12,-20+r()*26,r()]);
  return{sc,runP(t,d){const z=t*1.1;P.forEach((p,i)=>{p.position.z=-Math.floor(i/3)*2.2+z;pose(p,{walk:t*5+i*0.7})});
    for(let i=0;i<N;i++){const[b,y,zz,o]=base[i];const yy=12-((y+t*14+o*12)%12);pos.set([b,yy,zz,b-0.05,yy-0.5,zz],i*6)}geo.attributes.position.needsUpdate=true;
    cam.position.set(2.5,1.4,z+5);cam.lookAt(0,1.4,z-4)}}})();
SETS.map=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x140c08);
  sc.add(new THREE.HemisphereLight(0xffd8a0,0x100804,0.4));const cnd=new THREE.PointLight(0xffb060,25,10,1.4);cnd.position.set(1.6,1.6,0.6);sc.add(cnd);
  const tbl=mesh(new THREE.BoxGeometry(6,0.2,4),M(0x4a2a18));tbl.position.y=0.9;sc.add(tbl);
  const cv=document.createElement('canvas');cv.width=1024;cv.height=1024;const g2=cv.getContext('2d');const tex=new THREE.CanvasTexture(cv);tex.colorSpace=THREE.SRGBColorSpace;
  const mp=new THREE.Mesh(new THREE.PlaneGeometry(3.6,3.6),new THREE.MeshStandardMaterial({map:tex,roughness:0.9}));mp.rotation.x=-Math.PI/2;mp.position.y=1.01;mp.receiveShadow=true;sc.add(mp);
  const fl=new THREE.Mesh(new THREE.ConeGeometry(0.06,0.18,6),new THREE.MeshBasicMaterial({color:0xffd070}));fl.position.set(1.6,1.45,0.6);sc.add(fl);
  const cs=mesh(new THREE.CylinderGeometry(0.07,0.07,0.4,8),M(0xf3e6c8));cs.position.set(1.6,1.15,0.6);sc.add(cs);
  const route=[[0.24,0.12],[0.34,0.28],[0.42,0.40],[0.55,0.45],[0.62,0.58],[0.66,0.72],[0.72,0.88]];
  function draw(pr){g2.fillStyle='#e6cf9c';g2.fillRect(0,0,1024,1024);g2.fillStyle='#9ec0c8';
    g2.beginPath();g2.moveTo(0,300);g2.bezierCurveTo(150,250,200,330,260,300);g2.bezierCurveTo(320,330,380,260,520,300);g2.lineTo(560,380);g2.bezierCurveTo(480,420,300,420,0,420);g2.fill(); // Mediterranean
    g2.beginPath();g2.moveTo(560,520);g2.lineTo(640,560);g2.lineTo(760,900);g2.lineTo(720,1024);g2.lineTo(690,1024);g2.lineTo(600,640);g2.fill(); // Red Sea
    g2.strokeStyle='rgba(90,60,30,0.5)';g2.lineWidth=6;g2.strokeRect(20,20,984,984);
    g2.strokeStyle='#b8262f';g2.lineWidth=10;g2.setLineDash([26,16]);g2.beginPath();const pts=route.map(([x,y])=>[x*1024,y*1024]);
    let L=0;const seg=[];for(let i=1;i<pts.length;i++){const l=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(l);L+=l}let rem=L*pr;g2.moveTo(...pts[0]);
    for(let i=1;i<pts.length&&rem>0;i++){const k=Math.min(1,rem/seg[i-1]);g2.lineTo(pts[i-1][0]+(pts[i][0]-pts[i-1][0])*k,pts[i-1][1]+(pts[i][1]-pts[i-1][1])*k);rem-=seg[i-1]}g2.stroke();g2.setLineDash([]);
    g2.fillStyle='#3a2410';g2.font='bold 44px DejaVu Serif';for(const[[x,y],n]of[[route[0],'İSTANBUL'],[route[route.length-1],'MEKKE']]){g2.beginPath();g2.arc(x*1024,y*1024,14,0,7);g2.fill();g2.fillText(n,x*1024+24,y*1024+14)}
    tex.needsUpdate=true}
  return{sc,runP(t,d){draw(ease((t-0.3)/(d-0.6)));const k=1+0.15*Math.sin(t*13)*Math.sin(t*5);cnd.intensity=25*k;fl.scale.set(1,k,1);
    cam.position.set(0,lerp(10.5,9.2,t/d),lerp(1.2,0.8,t/d));cam.lookAt(0,1,0)}}})();
SETS.kazan=(()=>{const sc=new THREE.Scene();sky(sc,0x10142a,0x4a2a3a);sc.fog=new THREE.Fog(0x201424,10,40);
  sc.add(new THREE.HemisphereLight(0x8090c0,0x201010,0.5));ground(sc,0x2a2220);
  const bar=mesh(new THREE.BoxGeometry(18,4,1),M(0x3a3048));bar.position.set(0,2,-9);sc.add(bar);
  const K=[];for(const x of[-2.2,0,2.2]){const g=new THREE.Group();const k=mesh(new THREE.SphereGeometry(0.6,14,10,0,Math.PI*2,Math.PI/2,Math.PI/2),M(0x2a2a2a,{metalness:0.6,roughness:0.4,side:THREE.DoubleSide}));
    k.position.y=0.6;g.add(k);const rim=mesh(new THREE.TorusGeometry(0.6,0.05,6,16),M(0x8a6a3a,{metalness:0.7}));rim.rotation.x=Math.PI/2;rim.position.y=0.6;g.add(rim);g.position.set(x,0,-2);sc.add(g);K.push(g)}
  const fire=[];for(const x of[-2.2,0,2.2]){const l=new THREE.PointLight(0xff7030,5,6,1.5);l.position.set(x,0.3,-2);sc.add(l);fire.push(l)}
  const P=[],TR=[];const r=rnd(21);for(let i=0;i<24;i++){const p=person({body:[0x7a2030,0x2c3e74,0x5a3a2a][i%3],hat:'bork',hatc:0xe8e4d8});const a=r()*Math.PI*2;
    p.position.set(-5+r()*10,0,-4.5+r()*6);if(Math.abs(p.position.z+2)<1.2&&Math.abs(p.position.x)<3.2)p.position.z-=2;p.rotation.y=Math.atan2(0-p.position.x,-2-p.position.z)*0+(-0.3+r()*0.6);sc.add(p);P.push(p);
    if(i%3==0){const tr=torch(sc,0,0,0);tr.userData.owner=p;TR.push(tr)}}
  return{sc,runP(t,d,p){const fT=p.flip||d*0.5;const f=ease((t-fT)/0.6);
    K.forEach((k,i)=>{k.rotation.z=f*Math.PI*(i%2?1:-1)*0.95;k.position.y=f*0.6*Math.sin(f*Math.PI)});
    fire.forEach((l,i)=>l.intensity=5*(1+0.2*Math.sin(t*15+i)));
    P.forEach((pp,i)=>pose(pp,{arm:f*(0.6+0.3*Math.sin(t*4+i))}));
    TR.forEach((tr,i)=>{const o=tr.userData.owner;tr.visible=f>0.05;tr.position.set(o.position.x+0.35,2.3,o.position.z);flicker(t,tr,i);tr.userData.l.intensity*=f});
    const sh=f>0&&f<1?0.05*Math.sin(t*40):0;cam.position.set(lerp(-1,1,t/d)+sh,lerp(2.2,2.8,t/d),lerp(5.5,4.5,t/d));cam.lookAt(0,1,-3)}}})();
SETS.yedikule=(()=>{const sc=new THREE.Scene();sky(sc,0x1a1430,0x6a4a5a);sc.fog=new THREE.Fog(0x2a2038,15,60);
  sc.add(new THREE.HemisphereLight(0x9a90c0,0x201820,0.6));sun(sc,0xffc0a0,1.0,[-10,8,10]);ground(sc,0x3a342c);
  const st=M(0x8a8070),rf=M(0x4a3a3a);const wall=mesh(new THREE.BoxGeometry(30,7,2),st);wall.position.set(0,3.5,-12);sc.add(wall);
  for(const x of[-11,-5.5,5.5,11]){const tw=mesh(new THREE.CylinderGeometry(1.8,2,12,10),st);tw.position.set(x,6,-11);sc.add(tw);const cn=mesh(new THREE.ConeGeometry(2.2,4,10),rf);cn.position.set(x,14,-11);sc.add(cn)}
  for(let i=-14;i<15;i+=1.2){const m=mesh(new THREE.BoxGeometry(0.6,0.7,2),st);m.position.set(i,7.35,-12);sc.add(m)}
  const arch=mesh(new THREE.BoxGeometry(3.4,4.6,2.2),M(0x0a0808));arch.position.set(0,2.3,-11.9);sc.add(arch);
  const dl=mesh(new THREE.BoxGeometry(1.7,4.6,0.2),M(0x3b2414)),dr=dl.clone();sc.add(dl,dr);
  const S=person({body:0x2c3e74,hat:null});sc.add(S);const G=[0,1,2,3].map(i=>{const p=person({body:0x7a2030,hat:'bork',hatc:0xe8e4d8});sc.add(p);return p});
  return{sc,runP(t,d){const w=ease(t/(d*0.7));const z=lerp(2,-10.5,w);S.position.set(0,0,z);S.rotation.y=Math.PI;pose(S,{walk:w<1?t*5:null});
    G.forEach((g,i)=>{g.position.set([-1,1,-1,1][i],0,z+(i<2?0.2:1.3));g.rotation.y=Math.PI;pose(g,{walk:w<1?t*5+i:null})});
    const c=ease((t-d*0.72)/(d*0.22));dl.position.set(lerp(-3.4,-0.85,c),2.3,-10.7);dr.position.set(lerp(3.4,0.85,c),2.3,-10.7);
    cam.position.set(lerp(4,1.5,t/d),lerp(3.5,2.8,t/d),lerp(15,9,t/d));cam.lookAt(0,5,-12)}}})();
SETS.dungeon=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x050507);
  sc.add(new THREE.HemisphereLight(0x405070,0x050505,0.25));const st=M(0x4a4650);
  const fl=mesh(new THREE.BoxGeometry(8,0.2,8),M(0x2a2828));sc.add(fl);for(const[x,z,ry]of[[0,-4,0],[-4,0,Math.PI/2],[4,0,Math.PI/2]]){const w=mesh(new THREE.BoxGeometry(8,6,0.4),st);w.position.set(x,3,z);w.rotation.y=ry;sc.add(w)}
  const win=new THREE.Mesh(new THREE.PlaneGeometry(0.9,0.7),new THREE.MeshBasicMaterial({color:0x9ab0d8}));win.position.set(1.5,4.4,-3.78);sc.add(win);
  for(let i=0;i<4;i++){const b=mesh(new THREE.BoxGeometry(0.05,0.7,0.05),M(0x111111));b.position.set(1.2+i*0.2,4.4,-3.76);sc.add(b)}
  const moon=new THREE.SpotLight(0x8aa0d0,40,15,0.35,0.6,1.2);moon.position.set(1.5,4.4,-3.6);moon.target.position.set(-0.5,0,1);sc.add(moon,moon.target);moon.castShadow=true;
  const cs=mesh(new THREE.CylinderGeometry(0.06,0.06,0.3,8),M(0xf3e6c8));cs.position.set(0.9,0.25,0.4);sc.add(cs);
  const fla=new THREE.Mesh(new THREE.ConeGeometry(0.05,0.16,6),new THREE.MeshBasicMaterial({color:0xffd070}));fla.position.set(0.9,0.48,0.4);sc.add(fla);
  const cl=new THREE.PointLight(0xffa050,10,8,1.3);cl.position.set(0.9,0.6,0.4);cl.castShadow=true;sc.add(cl);
  const S=person({body:0x2c3e74,hat:null});S.position.set(-0.4,0.1,-0.6);S.rotation.y=0.3;sc.add(S);
  return{sc,runP(t,d,p){let k=1+0.15*Math.sin(t*11)*Math.sin(t*4.3),out=0;
    if(p.mode==='struggle'){k=1+0.5*Math.sin(t*23)*Math.sin(t*7.1);out=ease((t-(d-1.0))/0.6)}
    cl.intensity=10*k*(1-out);fla.scale.setScalar(Math.max(0.001,k*(1-out)));moon.intensity=40*(1-0.6*out);
    pose(S,{arm:p.mode==='struggle'?0.4+0.4*Math.abs(Math.sin(t*6)):0});
    const sh=p.mode==='struggle'?0.03*Math.sin(t*31):0;cam.position.set(lerp(2.2,1.6,t/d)+sh,lerp(1.8,1.6,t/d),lerp(3.5,2.8,t/d));cam.lookAt(0,1.0,-0.6)}}})();


// ======== III. Selim sets ========
SETS.nizam=(()=>{const sc=new THREE.Scene();sky(sc,0x6a8ab0,0xe8d8b8);sc.fog=new THREE.Fog(0xd8c8a8,15,60);
  sc.add(new THREE.HemisphereLight(0xfff0d8,0x806040,1.1));sun(sc,0xfff0d0,2.2,[8,14,6]);ground(sc,0xb89a6a);
  const bar=mesh(new THREE.BoxGeometry(30,5,2),M(0xd8c8a8));bar.position.set(0,2.5,-14);sc.add(bar);
  for(let i=-12;i<13;i+=4){const r=mesh(new THREE.BoxGeometry(2,1.2,2.1),M(0x8c2f39));r.position.set(i,5.6,-14);r.rotation.y=Math.PI/4;sc.add(r)}
  const P=[],G=[];for(let r=0;r<3;r++)for(let c=0;c<6;c++){const p=person({body:0x2c4a8a,hat:'fes',sash:0xe9b949});p.position.set(-5+c*2,0,-2-r*2.2);sc.add(p);P.push(p);
    const gun=mesh(new THREE.CylinderGeometry(0.035,0.035,1.5,6),M(0x3a2414));sc.add(gun);G.push(gun)}
  const O=person({body:0xb8262f,hat:'kavuk',beard:true});O.position.set(-6.5,0,1.2);O.rotation.y=0.9;sc.add(O);
  return{sc,runP(t,d){const st=Math.floor(t*2)%2;P.forEach((p,i)=>{pose(p,{walk:(Math.floor(t*1.5)%2)?t*6:null});p.position.z=-2-Math.floor(i/6)*2.2+t*0.6;
      const g=G[i];g.position.set(p.position.x+0.33,1.6,p.position.z+0.05);g.rotation.x=-0.15});
    pose(O,{arm:0.5+0.3*Math.sin(t*4)});cam.position.set(lerp(7,4,t/d),2.2,lerp(7,5,t/d));cam.lookAt(0,1.4,-3)}}})();
SETS.ney=(()=>{const sc=new THREE.Scene();sc.background=new THREE.Color(0x0a0710);sc.fog=new THREE.Fog(0x0a0710,6,18);
  sc.add(new THREE.HemisphereLight(0x8070c0,0x0a0508,0.35));const L=new THREE.SpotLight(0xffd8a0,60,14,0.5,0.6,1.3);L.position.set(0,6,2);sc.add(L);L.castShadow=true;
  ground(sc,0x2a1a28);const cush=mesh(new THREE.BoxGeometry(2.2,0.35,1.2),M(0x8c2f39));cush.position.set(0,0.18,0);sc.add(cush);L.target=cush;
  const ney=mesh(new THREE.CylinderGeometry(0.045,0.05,2.1,10),M(0xc8a060,{roughness:0.5}));ney.rotation.z=Math.PI/2;ney.position.set(0,0.42,0);sc.add(ney);
  for(const x of[-0.4,-0.1,0.2,0.5]){const r=mesh(new THREE.TorusGeometry(0.052,0.01,6,12),M(0x6a4a2a));r.rotation.y=Math.PI/2;r.position.set(x,0.42,0);sc.add(r)}
  const ms=mesh(new THREE.CylinderGeometry(0.06,0.05,0.1,10),M(0xe0d0b0));ms.rotation.z=Math.PI/2;ms.position.set(-1.08,0.42,0);sc.add(ms);
  const cv=document.createElement('canvas');cv.width=128;cv.height=128;const g=cv.getContext('2d');g.fillStyle='#ffd27a';g.font='bold 110px DejaVu Sans';g.textAlign='center';g.fillText('♪',64,105);
  const tex=new THREE.CanvasTexture(cv);tex.colorSpace=THREE.SRGBColorSpace;const N=[];const r=rnd(13);
  for(let i=0;i<26;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:tex,transparent:true,depthWrite:false}));sp.userData={x:-1+r()*2,o:r()*5,s:0.5+r()*0.6,w:r()*6};sc.add(sp);N.push(sp)}
  return{sc,runP(t,d){N.forEach(sp=>{const u=sp.userData;const k=((t*u.s+u.o)%4)/4;sp.position.set(u.x+Math.sin(t*1.5+u.w)*0.4*k,0.6+k*3.6,Math.cos(u.w)*0.4);
      sp.scale.setScalar(0.18+0.12*k);sp.material.opacity=Math.sin(k*Math.PI)*0.9});
    cam.position.set(lerp(1.6,0.6,t/d),lerp(1.8,2.0,t/d),lerp(5.2,4.4,t/d));cam.lookAt(0,1.4,0)}}})();

const PLAN=window.PLAN; // [{start,end,set,mode,n}]
window.renderAt=(T)=>{let k=PLAN.findIndex(p=>T>=p.start&&T<p.end);if(k<0)k=PLAN.length-1;const p=PLAN[k],t=T-p.start,d=p.end-p.start,S=SETS[p.set];
  if(S.runP){S.runP(t,d,p);R.render(S.sc,cam);return true}
  if(p.set==='gate'&&SETS.wilt.cleanup)SETS.wilt.cleanup();
  if(p.set!=='wilt'&&SETS.wilt.cleanup)SETS.wilt.cleanup();
  if(p.set==='crowd')S.run(t,d,Math.round(lerp(4,60,ease(t/d))));else if(p.set==='throne')S.run(t,d,p.mode);else if(p.set==='garden')S.run(t,d,0);else S.run(t,d);
  if(p.set==='gate')S.run(t,d,60);
  R.render(S.sc,cam);return true};
window.READY=true;
