// 3D renderer. Run 'npm i three@0.170' in this folder first. A scene is an .html file here that defines window.render(t) -> 1080x1920 JPEG data URL.
//   node shoot.js scene.html voice.mp4 out.mp4       full video; length and audio come from voice.mp4, audio copied untouched
//   node shoot.js scene.html voice.mp4 out.mp4 0 4.5  stills at those seconds (st00.jpg, ...), to look at first
const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
(async()=>{const [scene,voice,out,...at]=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();let bad=0;p.on('pageerror',e=>{bad=1;console.log('ERR',e.message)});
await p.goto('file://'+path.resolve(scene));await p.waitForFunction('window.ready',null,{timeout:60000});
const jpg=async t=>Buffer.from((await p.evaluate(t=>render(t),t)).split(',')[1],'base64');
if(at.length){for(const [i,t] of at.entries())fs.writeFileSync(`st${String(i).padStart(2,'0')}.jpg`,await jpg(+t))}
else{const n=Math.round(30*execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',voice]));
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-i',voice,'-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<n;f++){if(!ff.stdin.write(await jpg(f/30)))await new Promise(r=>ff.stdin.once('drain',r));if(f%150==0)console.log('frame',f,'of',n)}
ff.stdin.end();if(await new Promise(r=>ff.on('close',r)))bad=1;console.log(bad?'FAILED':'done')}
await b.close();process.exit(bad)})();
