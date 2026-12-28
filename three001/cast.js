// Original AimedLiving "bean people" for story videos. Eyes never change size; mood is brows and mouth only.
import * as T from 'three';
const ramp=new T.DataTexture(new Uint8Array([90,90,90,255,165,165,165,255,235,235,235,255,255,255,255,255]),4,1);ramp.needsUpdate=true;
export const toon=c=>new T.MeshToonMaterial({color:c,gradientMap:ramp});
const INK=new T.MeshBasicMaterial({color:0x23121c}),WHITE=new T.MeshBasicMaterial({color:0xffffff});
const rimMat=new T.ShaderMaterial({side:T.BackSide,vertexShader:'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position+normalize(normal)*.035,1.);}',fragmentShader:'void main(){gl_FragColor=vec4(.14,.07,.11,1.);}'});
export const solid=(geo,color,x=0,y=0,z=0,ink=true)=>{const m=new T.Mesh(geo,toon(color));m.position.set(x,y,z);if(ink)m.add(new T.Mesh(geo,rimMat));return m};
const dot=(r,mat,x,y,z,sy=1)=>{const m=new T.Mesh(new T.SphereGeometry(r,24,16),mat);m.position.set(x,y,z);m.scale.set(1,sy,.5);return m};
const hats={chef:g=>g.add(solid(new T.CylinderGeometry(.42,.34,.55,24),0xffffff,0,2.72,0),solid(new T.SphereGeometry(.48,24,16),0xffffff,0,3.05,0)),
 cap:g=>{const c=solid(new T.SphereGeometry(.56,24,12,0,7,0,1.5),0x2f6fd6,0,2.5,0);g.add(c,solid(new T.BoxGeometry(.6,.08,.4),0x2f6fd6,0,2.6,.55))},
 top:g=>g.add(solid(new T.CylinderGeometry(.62,.62,.07,32),0x2b2233,0,2.66,0),solid(new T.CylinderGeometry(.4,.4,.72,32),0x2b2233,0,3.02,0))};
/* person({skin,shirt,hat}) -> {group, pose(mood, armLeft, armRight)}; moods: happy, shocked, angry, sly, sad; arm angle 0 = down, 2.6 = raised */
export function person({skin=0xf2b889,shirt=0xe8553f,hat}={}){
 const g=new T.Group();
 g.add(solid(new T.CapsuleGeometry(.55,.55,8,28),shirt,0,.95,0),solid(new T.SphereGeometry(.7,40,28),skin,0,2.05,0));
 for(const d of[-1,1]){g.add(solid(new T.CapsuleGeometry(.17,.2,6,16),0x3b3550,d*.25,.17,0));
  g.add(dot(.17,WHITE,d*.25,2.12,.66,1.15),dot(.095,INK,d*.25,2.11,.735,1.15),dot(.032,WHITE,d*.25+.035,2.16,.79))}
 const brows=[-1,1].map(d=>{const b=new T.Mesh(new T.CapsuleGeometry(.035,.22,4,8),INK);b.position.set(d*.26,2.41,.66);b.rotation.z=Math.PI/2;g.add(b);return b});
 const smile=new T.Mesh(new T.TorusGeometry(.17,.035,8,24,Math.PI),INK),open=dot(.13,INK,0,1.78,.68,1.25);smile.position.set(0,1.84,.67);g.add(smile,open);
 const arms=[-1,1].map(d=>{const a=new T.Group();a.position.set(d*.55,1.3,0);a.add(solid(new T.CapsuleGeometry(.13,.5,6,16),shirt,0,-.34,0),solid(new T.SphereGeometry(.18,20,14),skin,0,-.75,0));g.add(a);return a});
 if(hat)hats[hat](g);
 function pose(mood='happy',l=.25,r=.25){
  const tilt={happy:[0,.02],shocked:[0,.1],angry:[-.38,-.02],sly:[-.25,.04],sad:[.35,0]}[mood];
  brows.forEach((b,i)=>{const d=i?1:-1;b.rotation.z=Math.PI/2+d*(mood==='sly'&&i?.15:tilt[0]);b.position.y=2.41+(mood==='sly'&&i?.09:tilt[1])});
  open.visible=mood==='shocked';smile.visible=!open.visible;const down=mood==='angry'||mood==='sad';smile.rotation.z=down?0:Math.PI+(mood==='sly'?.3:0);smile.position.y=down?1.73:1.87;
  arms[0].rotation.z=-l;arms[1].rotation.z=r}
 pose();return{group:g,pose}}
