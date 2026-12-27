const {chromium}=require('/opt/npm-tools/node_modules/playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/scene.html');await p.waitForFunction('window.ready',null,{timeout:60000});
const jpg=async t=>Buffer.from((await p.evaluate(t=>render(t),t)).split(',')[1],'base64');
const at=process.argv.slice(2);
if(at.length){for(const [i,t] of at.entries()){const s=Date.now();fs.writeFileSync(`st${String(i).padStart(2,'0')}.jpg`,await jpg(+t));console.log(t,Date.now()-s,'ms')}}
else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-i',__dirname+'/../videos/001_octopus.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','copy','full.mp4'],{stdio:['pipe','inherit','inherit']});
ff.stdin.on('error',e=>{console.log(e);process.exit(1)});
for(let f=0;f<775;f++){if(!ff.stdin.write(await jpg(f/30)))await new Promise(r=>ff.stdin.once('drain',r));if(f%150==0)console.log('frame',f)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done')}
await b.close()})();
