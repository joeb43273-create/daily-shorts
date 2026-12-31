// Shared stage for the Iffy show: sets, placing, tags, puffs and the shot runner. A scene gives play() its shots; everything registered with hide() starts each frame hidden.
import {T,back,front,cam,lights,floor,house,box,cyl,ball,mk,group,toon,WHITE,sm,mix,text,finish,TM,S,D} from './kit.js';
export * from './kit.js';export {iffy,SKIN,GOLD} from './iffy.js';
let seed=7;export const R=(a=0,b=1)=>a+(b-a)*((seed=(seed*16807)%2147483647)/2147483647);
export const V=(x,y,z)=>new T.Vector3(x,y,z);
const hidden=[];export const hide=(...o)=>{hidden.push(...o);return o[0]};
const sets={};export const addSet=(name,...o)=>sets[name]=o;
/* room: blurred walls, window, picture and shelf */
const [boards]=floor('boards',22),room=group(back),wall=box(room,30,16,.2,0x6f7fd8,0,8,-4.2,0);box(room,30,.35,.3,0xf3e3c3,0,.18,-4.05,0);
const win=group(room,-2,4.2,-4),pane=box(win,2.1,2.4,.1,0x9fdcff,0,0,0);for(const[w,h]of[[.1,2.4],[2.1,.1]])box(win,w,h,.14,0xf4efe4,0,0,.06,0);box(win,2.4,.15,.4,0xf4efe4,0,-1.3,.15);for(const d of[-1,1])box(win,.5,2.8,.2,0xc2555f,d*1.35,0,.15);
box(room,1.6,1.2,.1,0xf6e7c4,1.9,4.6,-4.05);box(room,1.3,.9,.12,0x6fb0a0,1.9,4.6,-4.02,0);
const shelf=group(room,-3.6,0,-3.6);box(shelf,1.3,2.6,.5,0x8a5a32,0,1.3,0);for(let r=0;r<3;r++)for(let i=0;i<6;i++)box(shelf,.13,.45+R(0,.15),.3,[0xd13b3f,0x2f86e0,0xf5bd2a,0x3fae63][(i+r)%4],-.45+i*.18,.7+r*.75,.2,0);
addSet('room',boards,room);
/* unseen ground: things in front of the camera are cut off where they go below the floor */
{const g=new T.Mesh(new T.PlaneGeometry(60,60),new T.MeshBasicMaterial({colorWrite:false}));g.rotation.x=-Math.PI/2;g.position.y=-.03;g.renderOrder=-1;front.add(g)}
export const clean=s=>s.toLowerCase().replace(/[^a-z']/g,'');
export const w=(word,line)=>{const q=TM.find(q=>q[3]===line&&clean(q[2])===word);if(!q)throw new Error('no word '+word+' in line '+line);return q[0]};
export const at=(p,x,z=0,ry=0,y=0,s=1,n=0)=>{p.g.visible=true;p.g.position.set(x,y,z);p.g.rotation.set(0,ry,0);p.g.scale.setScalar(s);p.num?.(n)};
export const put=(g,x,y,z,ry=0,s=1)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(0,ry,0);g.scale.setScalar(s);return g};
export const pop=k=>k<=0?.001:k>=1?1:1+Math.sin(k*3.14)*.35-(1-k)*(1-k);
const puffs=[...Array(12)].map((_,i)=>{const b=ball(front,.3,new T.MeshBasicMaterial({color:i%3?0xffffff:0xffe88a}),0,0,0);b.userData=i/12*6.283;return hide(b)});
export const poof=(x,y,z,k,s=1)=>puffs.forEach(b=>{const a=b.userData;b.visible=k>0&&k<1;b.position.set(x+Math.cos(a)*(.4+k*1.6)*s,y+Math.sin(a)*(.4+k*1.6)*s,z);b.scale.setScalar((1-k)*1.2*s)});
const tags=[];export const tag=(x,y,z,s,col='#ffd83d',size=64)=>tags.push([V(x,y,z),s,col,size]);
export const C=(z,y=2.4,x=0,ly=2.2,lx=0)=>[x,y,z,lx,ly,0];
export const DAY=['#3fb4ff','#d8f6ff'],NIGHT=['#0d1038','#3a2f70'];
/* shots: [start,(t,u)=>[camera,{set,wall,light,sky,pane},label]] ; hook: two lines shown until the second sentence */
export function play(shots,hook,every=()=>{}){
 window.render=t=>{hidden.forEach(o=>o.visible=false);tags.length=0;every(t);
  let j=0;while(j<shots.length-1&&t>=shots[j+1][0])j++;
  const a=shots[j][0],b=shots[j+1]?.[0]??D,u=Math.min(1,Math.max(0,(t-a)/(b-a))),[c,set,label]=shots[j][1](t,u),light=set.light??1;
  for(const n in sets)sets[n].forEach(o=>o.visible=n===set.set);if(set.wall)wall.material.color.set(set.wall);pane.material.color.set(set.pane??0x9fdcff);
  for(const[h,d]of lights){h.intensity=1.5*light;d.intensity=2.2*light}
  finish(t,[[0,...c,0]],{sky:set.sky??DAY});
  for(const[v,s,col,size]of tags){const p=v.project(cam);text(s,(1-p.y)*960,size,col,1,(p.x+1)*540)}
  if(t<S[1]){const k=1+.1*Math.max(0,1-t*5);text(hook[0],225,138,'#fff',k);text(hook[1],362,152,'#ffd83d',k)}
  else if(label)text(label,255,112,'#ffd83d',1+.12*Math.max(0,1-(t-a)*5));
  return document.getElementById('out').toDataURL('image/jpeg',.93)};
 window.SHOTS=shots.map(s=>s[0]);window.ready=true}
/* street: houses, trees and a cobbled road */
{const [cob,sh]=floor('cobble');front.remove(sh);const street=group(back),gr=new T.Mesh(new T.PlaneGeometry(60,30),toon(0x55ab5c));gr.rotation.x=-Math.PI/2;gr.position.set(0,.02,-18.5);gr.receiveShadow=true;street.add(gr);
 house(street,-5.6,-9,3.8,6.5,0xf0b98a,0xa8443a,.3);house(street,5.8,-9.5,3.8,7.5,0x8fc7b4,0x7c3f34,-.3);house(street,.3,-13,4,8,0xe9d99b,0x3f6673);
 for(const[x,z]of[[-2.9,-5.5],[3,-6]]){cyl(street,.18,.24,1.7,0x6a4024,x,.85,z);for(const[dx,dy,r]of[[0,2.3,1],[-.6,1.9,.65],[.6,1.9,.65]])mk(street,new T.SphereGeometry(r,20,14),0x2e9b57,x+dx,dy,z)}
 addSet('street',cob,street)}
/* see-through people; keep = parts that stay solid */
export const ghost=(root,op,keep=[])=>{const go=m=>{if(keep.includes(m))return;if(m.isMesh){const u=m.userData;u.solid??=m.material;if(u.solid.isShaderMaterial)m.visible=op>=1;else{if(!u.thin){u.thin=u.solid.clone();u.thin.transparent=true}u.thin.opacity=op;m.material=op>=1?u.solid:u.thin;m.castShadow=op>=1}}m.children.forEach(go)};go(root)};
