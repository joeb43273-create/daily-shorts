// Shared kit for Original Animation Style: figures, sets, camera shots, one-word captions.
import * as T from 'three';
export {T};
const gl=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,alpha:true});gl.setSize(1080,1920);gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;
export const back=new T.Scene(),front=new T.Scene();export const cam=new T.PerspectiveCamera(36,1080/1920,.1,200);
export const lights=[];
for(const s of[back,front]){const h=new T.HemisphereLight(0xfff2dc,0x6b5a7a,1.5),d=new T.DirectionalLight(0xffe2b0,2.2);d.position.set(-5,9,7);d.castShadow=true;d.shadow.mapSize.set(1024,1024);
 Object.assign(d.shadow.camera,{left:-12,right:12,top:14,bottom:-6});d.shadow.bias=-.001;s.add(h,d);lights.push([h,d])}
const ramp=new T.DataTexture(new Uint8Array([120,120,120,255,200,200,200,255,255,255,255,255]),3,1);ramp.needsUpdate=true;
export const toon=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:ramp,...o}),INK=new T.MeshBasicMaterial({color:0x1c1418}),WHITE=new T.MeshBasicMaterial({color:0xffffff});
const rim=w=>new T.ShaderMaterial({side:T.BackSide,uniforms:{w:{value:w}},vertexShader:'uniform float w;void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position+normalize(normal)*w,1.);}',fragmentShader:'void main(){gl_FragColor=vec4(.11,.07,.08,1.);}'});
export function mk(parent,geo,color,x=0,y=0,z=0,ink=.022){const m=new T.Mesh(geo,toon(color));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;if(ink)m.add(new T.Mesh(geo,rim(ink)));parent.add(m);return m}
export const box=(p,w,h,d,c,x,y,z,ink=.02)=>mk(p,new T.BoxGeometry(w,h,d),c,x,y,z,ink);
export const cyl=(p,rt,rb,h,c,x,y,z,ink=.02,n=24)=>mk(p,new T.CylinderGeometry(rt,rb,h,n),c,x,y,z,ink);
export const ball=(p,r,mat,x,y,z,s=[1,1,1])=>{const m=new T.Mesh(new T.SphereGeometry(r,32,20),mat);m.position.set(x,y,z);m.scale.set(...s);p.add(m);return m};
export const group=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
export const sm=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},mix=(a,b,u)=>a+(b-a)*u;
export function canvasTex(w,h,draw,repeat){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;if(repeat){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(repeat,repeat)}return t}
/* floor: cobbles, boards or tiles, with a shadow catcher for the figures */
export function floor(kind,hue=20){let s=3;const R=()=>(s=(s*16807)%2147483647)/2147483647;
 const map=canvasTex(512,512,x=>{x.fillStyle='#6d5c55';x.fillRect(0,0,512,512);const [w,h]={cobble:[46,32],boards:[256,48],tiles:[128,128]}[kind];
  for(let r=0;r<512/h;r++)for(let i=-1;i<=512/w;i++){const px=i*w+(r%2)*w/2,py=r*h;x.fillStyle=`hsl(${hue+R()*14},${kind==='tiles'?18:24}%,${kind==='tiles'?(r+i)%2?72:58:46+R()*14}%)`;x.beginPath();x.roundRect(px+2,py+2,w-4,h-4,kind==='cobble'?9:3);x.fill()}},kind==='tiles'?8:12);
 const f=new T.Mesh(new T.PlaneGeometry(60,60),toon(0xffffff,{map}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;back.add(f);
 const f2=new T.Mesh(new T.PlaneGeometry(60,60),new T.ShadowMaterial({opacity:.28}));f2.rotation.x=-Math.PI/2;f2.position.y=.01;f2.receiveShadow=true;front.add(f2);return[f,f2]}
export function house(p,x,z,w,h,wall,roof,ry=0){const g=group(p,x,0,z);g.rotation.y=ry;box(g,w,h,2.4,wall,0,h/2,0);box(g,w+.3,.28,2.7,roof,0,h+.1,0);box(g,w+.1,.16,2.5,0xf3e3c3,0,2.55,0);
 for(let y=3.4;y<h-.7;y+=1.55)for(let dx=-w/2+.75;dx<=w/2-.6;dx+=1.15){box(g,.72,1.02,.1,0xf6e7c4,dx,y,1.22);box(g,.56,.86,.12,0x54708f,dx,y,1.23,0);box(g,.05,.86,.14,0xf6e7c4,dx,y,1.23,0);box(g,.56,.05,.14,0xf6e7c4,dx,y,1.23,0);box(g,.8,.1,.24,0xd8c6a6,dx,y-.57,1.3)}
 box(g,1,1.85,.12,0x5c3626,-w/4,.93,1.22);box(g,w*.4,1.2,.12,0xffd98a,w/5,1.25,1.22);box(g,.07,1.2,.14,0x5c3626,w/5,1.25,1.23,0);
 for(let i=0;i<6;i++)box(g,w*.075,.08,.7,i%2?0xf7efe0:roof,w/5-w*.19+i*w*.075,2.1,1.5,0).rotation.x=.45;return g}
/* a figure: big round head, thin black limbs, small coat. head() can be replaced by animal heads */
const ARMS={down:[[.6,1.3,.05],[.58,.92,.15]],hip:[[.68,1.35,.05],[.36,1.15,.3]],up:[[.85,2.0,.1],[.95,2.75,.2]],reach:[[.55,1.55,.55],[.3,1.55,1.05]],chin:[[.7,1.55,.3],[.35,1.95,.72]],out:[[.8,1.6,.1],[1.25,1.7,.2]],hold:[[.62,1.3,.45],[.24,1.45,.85]]};
export function figure({coat=0x23305c,tie,hat,hatColor=0x2b2430,stache,skin=0xfdeed2,hair,parent=front,animal,shoes}={}){
 const g=group(parent);const tubes=[];
 const tube=(pts,r=.055)=>{const m=new T.Mesh(new T.BufferGeometry(),INK);m.castShadow=true;g.add(m);const set=p=>{m.geometry.dispose();m.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(p.map(v=>new T.Vector3(...v))),20,r,8)};set(pts);return set};
 const legs=[-1,1].map(d=>{const set=tube([[d*.17,.95,0],[d*.2,.5,.03],[d*.24,.08,0]]);const foot=ball(g,shoes?.17:.13,shoes?toon(shoes[(d+1)/2]):INK,d*.27,.07,.07,[1.25,.6,1.5]);return{set,foot,d}});
 cyl(g,.23,.46,.95,coat,0,1.33,0,.035,28);
 if(tie){mk(g,new T.ConeGeometry(.17,.34,3),0xfbf6ea,0,1.62,.29,0).rotation.x=Math.PI;box(g,.08,.42,.05,tie,0,1.48,.37,0).rotation.x=-.22}else for(let i=0;i<3;i++)ball(g,.035,INK,0,1.62-i*.22,.3+i*.05);
 const head=group(g,0,2.5,0);const skull=mk(head,new T.SphereGeometry(.78,48,32),skin,0,0,0,.04);skull.scale.set(1.04,.94,.96);
 const eyeZ=animal?.74:.73;
 for(const d of[-1,1]){if(animal?.patch)ball(head,.2,animal.patch,d*.27,.02,.68,[1,1.25,.45]);if(animal?.bigEyes)ball(head,animal.eyes?.[(d+1)/2]??.2,toon(animal.bigEyes,{emissive:animal.eyeGlow??0}),d*.26,.02,.69,[1,1,.35]);
  ball(head,.085,INK,d*.25,.02,animal?.patch||animal?.bigEyes?.78:eyeZ,[1,1.3,.45]);if(animal?.patch)ball(head,.04,WHITE,d*.25,.02,.82,[1,1,.3]);ball(head,.026,WHITE,d*.25+.03,.06,animal?.patch||animal?.bigEyes?.83:.775)}
 const brows=[-1,1].map(d=>{const b=mk(head,new T.CapsuleGeometry(.036,.24,4,8),0x1c1418,d*.27,.25,.72,0);b.rotation.z=Math.PI/2;return b});
 if(stache)for(const d of[-1,1])mk(head,new T.CapsuleGeometry(.05,.2,4,8),0x2a1a14,d*.13,-.23,.75,0).rotation.z=Math.PI/2+d*.3;
 if(hair){const h=mk(head,new T.SphereGeometry(.81,40,24,0,Math.PI*2,0,1.05),hair,0,.02,-.04,.03);h.rotation.x=-.22;for(const d of[-1,1])mk(head,new T.CapsuleGeometry(.17,.7,6,12),hair,d*.74,-.25,-.1,.03).rotation.z=d*.12}
 const my=animal?.mouthY??-.35,mz=animal?.mouthZ??.74;
 const smile=new T.Mesh(new T.TorusGeometry(.13,.028,8,24,Math.PI),INK),open=ball(head,.12,INK,0,my,mz-.03,[1,1.15,.5]);head.add(smile);
 if(hat==='bowler'){cyl(head,.72,.72,.07,hatColor,0,.58,0,.022,36);mk(head,new T.SphereGeometry(.48,32,16,0,7,0,1.57),hatColor,0,.58,0);cyl(head,.485,.485,.1,0x8a2f2a,0,.65,0,0,32)}
 if(hat==='cap'){mk(head,new T.SphereGeometry(.66,32,16,0,7,0,1.35),hatColor,0,.34,0).scale.y=.75;box(head,.66,.07,.4,hatColor,0,.52,.66)}
 if(hat==='chef'){cyl(head,.4,.34,.55,0xffffff,0,.92,0);mk(head,new T.SphereGeometry(.48,28,18),0xffffff,0,1.27,0).scale.y=.8}
 if(animal?.build)animal.build(head);
 const arms=[-1,1].map(d=>{const set=tube([[d*.26,1.68,0],[d*.6,1.3,.05],[d*.58,.92,.15]]);const hand=ball(g,.11,animal?toon(animal.paw??skin):INK,0,0,0);return{set,hand,d}});
 /* mood: happy sly worried angry shocked. l/r: an ARMS name or [[elbow],[hand]] as for the right side. o: {talk, walk, t} */
 function pose(mood='happy',l='down',r='down',o={}){const t=o.t||0;
  brows.forEach((b,i)=>{const d=i?1:-1;b.rotation.z=Math.PI/2+d*({happy:.03,sly:-.22,worried:-.4,angry:.45,shocked:.05}[mood]);b.position.y=(mood==='shocked'?.34:mood==='sly'&&i?.33:.25)+(animal?.browUp??0)});
  const talking=!!o.talk&&Math.sin(t*19)>-.1;open.visible=mood==='shocked'||talking;open.scale.setScalar(mood==='shocked'?1.15:.75);open.scale.z=.45;
  const down=mood==='worried'||mood==='angry';smile.visible=!open.visible;smile.rotation.z=down?0:Math.PI+(mood==='sly'?.35:0);smile.position.set(0,down?my-.12:my,mz);
  [l,r].forEach((a,i)=>{const{set,hand,d}=arms[i],[e,h]=(ARMS[a]||a).map(v=>[v[0]*d,v[1],v[2]]);set([[d*.26,1.68,0],e,h]);hand.position.set(...h)});
  legs.forEach(({set,foot,d})=>{if(o.sit){set([[d*.17,.9,0],[d*.22,.86,.55],[d*.24,.08,.62]]);foot.position.set(d*.27,.07,.7);return}const s=o.walk?Math.sin(t*11+(d>0?Math.PI:0)):0,fy=Math.max(0,s)*.22,fz=s*.3;set([[d*.17,.95,0],[d*.2,.52+fy*.4,.03+fz*.5],[d*.24,.08+fy,fz]]);foot.position.set(d*.27,.07+fy,.07+fz)})}
 pose();function freeze(on){g.traverse(m=>{const c=m.material;if(c&&c.isMeshToonMaterial){c.userData.c??=c.color.clone();c.color.copy(c.userData.c);if(on){const l=c.color.r*.3+c.color.g*.5+c.color.b*.2;c.color.lerp(new T.Color(l*.6,l*.85,l*1.3),.8)}}})}
 return{g,head,pose,freeze,hands:arms.map(a=>a.hand)}}
/* captions and frame */
const out=document.getElementById('out').getContext('2d');
export function text(s,y,size,color='#fff',pop=1,x=540){out.save();out.translate(x,y);out.scale(pop,pop);out.font=`900 ${size}px Inter,"DejaVu Sans",sans-serif`;out.textAlign='center';out.textBaseline='middle';out.lineJoin='round';
 const w=out.measureText(s).width;if(w>960)out.scale(960/w,960/w);out.lineWidth=size*.17;out.strokeStyle='#15101a';out.strokeText(s,0,0);out.fillStyle=color;out.fillText(s,0,0);out.restore()}
export const TM=window.TM,D=window.D;
export const say=(w,n=1)=>TM.filter(q=>q[2].toLowerCase().replace(/[^a-z]/g,'')===w)[n-1][0];
export const S=[...new Set(TM.map(q=>q[3]))].map(n=>TM.find(q=>q[3]===n)[0]);
/* shots: [start, camX,camY,camZ, lookX,lookY,lookZ, push] ; hard cut at each start, slow push-in inside */
export function finish(t,shots,{sky=['#7fb4e0','#ffd9b0'],hook,blur}={}){
 let j=0;while(j<shots.length-1&&t>=shots[j+1][0])j++;const [a,x,y,z,lx,ly,lz,push=.07]=shots[j],end=shots[j+1]?.[0]??D,u=(t-a)/(end-a);
 cam.position.set(lx+(x-lx)*(1-push*u),ly+(y-ly)*(1-push*u),lz+(z-lz)*(1-push*u));cam.lookAt(lx,ly,lz);
 const close=Math.hypot(x-lx,y-ly,z-lz)<8;
 const g=out.createLinearGradient(0,0,0,1920);g.addColorStop(0,sky[0]);g.addColorStop(1,sky[1]);out.fillStyle=g;out.fillRect(0,0,1080,1920);
 gl.setClearColor(0,0);gl.render(back,cam);out.filter=`blur(${blur??(close?9:3)}px)`;out.drawImage(gl.domElement,0,0);out.filter='none';
 gl.render(front,cam);out.drawImage(gl.domElement,0,0);
 const v=out.createRadialGradient(540,900,600,540,960,1400);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(40,15,30,.4)');out.fillStyle=v;out.fillRect(0,0,1080,1920);
 if(hook&&t<(S[1]??3))hook.forEach((s,i)=>text(s,300+i*135,116,i?'#ffd83d':'#fff',1+.14*Math.max(0,1-t*4)));
 let w=null;for(const q of TM)if(t>=q[0]-.03)w=q;
 if(w&&t<w[1]+.45)text(w[2].replace(/[.,!?]+$/,''),1430,100,'#fff',.85+.15*sm(0,.09,t-w[0]+.03));
 return document.getElementById('out').toDataURL('image/jpeg',.93)}
