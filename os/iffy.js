// Iffy, the channel's mascot (owner, 2026-12-30). Never change his look: turquoise head, one eye bigger than the other,
// orange hoodie, one red and one yellow shoe, and a golden question mark over his head that becomes "!" when he is shocked.
import {T,front,figure,ball,mk,box,toon,group,canvasTex} from './kit.js';
export const SKIN=0x1cb4f2,GOLD=0xffcf1f;
const Q=[[-.27,.52],[-.2,.77],[.03,.88],[.25,.73],[.21,.5],[.04,.34],[0,.12]],B=Q.map((_,i)=>[0,.98-i*.143]);
const nums={},numTex=n=>nums[n]??=canvasTex(256,256,x=>{x.beginPath();x.arc(128,128,122,0,7);x.fillStyle='#1c1418';x.fill();x.beginPath();x.arc(128,128,108,0,7);x.fillStyle='#fff';x.fill();x.fillStyle='#1c1418';x.font='900 150px Inter,"DejaVu Sans"';x.textAlign='center';x.textBaseline='middle';x.fillText(n,128,138)});
export function iffy(parent=front){
 const p=figure({coat:0xff6a1f,skin:SKIN,parent,shoes:[0xe0263c,GOLD],animal:{bigEyes:0xffffff,eyeGlow:0x3a3a48,eyes:[.29,.225],browUp:.13,paw:SKIN}});
 for(const d of[-1,1])box(p.g,.035,.26,.03,0xffffff,d*.09,1.52,.33,0).rotation.x=-.24;
 const mark=group(p.head,0,.95,0);mk(mark,new T.SphereGeometry(.125,20,14),GOLD,0,0,0,.035);
 const hook=mk(mark,new T.BufferGeometry(),GOLD,0,0,0,.035),tips=[0,1].map(()=>mk(mark,new T.SphereGeometry(.105,16,12),GOLD,0,0,0,.035));let was=-1;
 const set=e=>{if(e===was)return;was=e;const v=Q.map((q,i)=>new T.Vector3(q[0]+(B[i][0]-q[0])*e,q[1]+(B[i][1]-q[1])*e+.12,0)),g=new T.TubeGeometry(new T.CatmullRomCurve3(v),28,.105,10);
  hook.geometry.dispose();hook.geometry=hook.children[0].geometry=g;tips[0].position.copy(v[0]);tips[1].position.copy(v.at(-1))};
 const badge=new T.Mesh(new T.PlaneGeometry(.62,.62),new T.MeshBasicMaterial({transparent:true}));badge.position.set(0,1.3,-.47);badge.rotation.set(.24,Math.PI,0,'YXZ');badge.visible=false;p.g.add(badge);
 const base=p.pose;p.pose=(mood='happy',l,r,o={})=>{base(mood,l,r,o);set(mood==='shocked'?1:0);mark.rotation.z=mood==='shocked'?0:-.1+Math.sin((o.t||0)*4+p.g.position.x)*.09};
 p.num=n=>{badge.visible=!!n;if(n){badge.material.map=numTex(n);badge.material.needsUpdate=true}};
 p.mark=mark;p.pose();return p}
