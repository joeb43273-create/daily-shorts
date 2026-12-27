# Soft tune under the verified narration of episode 001. Usage: python music.py voice_only.mp4  (writes videos/001_octopus.mp4)
import ast,json,subprocess,sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import kit,stick
src,out,bed=sys.argv[1],f'{kit.ROOT}/videos/001_octopus.mp4',f'{kit.ROOT}/001_bed.wav'
D=25.83; STEP=.29
NOTE={'C':262,'D':294,'E':330,'F':349,'G':392,'A':440,'c':523,'-':0}
SONG='CEGEAGE-DFAFGED-CEGAcAG-FEDEC---'
mix,put=stick.soundtrack(D)
for i,at in enumerate(np.arange(0,D-.6,STEP)):
    f=NOTE[SONG[i%len(SONG)]]
    if f: put(at,stick.tone(f,f,.5,7)+.25*stick.tone(2*f,2*f,.5,14),.5)
    if i%4==0: b=(131,147,131,175)[i//8%4]; put(at,stick.tone(b,b,1.0,3),.35)
(_,keys,_),tm,_=json.load(open(f'{kit.ROOT}/001_octopus.wav.json'))
Q=3  # no music under this line: the line check flags "octopus" there even on the bare voice
w=[q for q in tm if q[3]==Q]; a,b=int((w[0][0]-.25)*stick.SR),int((w[-1][1]+.2)*stick.SR); r=int(.15*stick.SR)
mix[a-r:a]*=np.linspace(1,0,r); mix[a:b]=0; mix[b:b+r]*=np.linspace(0,1,r)
n=int(stick.SR*1.0); mix=mix[:int(D*stick.SR)]; mix[-n:]*=np.linspace(1,0,n)
mix=mix/np.abs(mix).max()*.035  # peak -29 dBFS, the level used on episode 003
sf.write(bed,mix,stick.SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',bed,'-filter_complex','[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]',
    '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart',out],check=True)
src_py=open(f'{kit.ROOT}/episodes/001_octopus.py').read()
LINES=next(ast.literal_eval(s.value) for s in ast.parse(src_py).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id','')=='LINES')
rest=[n for n in range(len(LINES)) if n!=Q]  # line Q has no music, so it is the verified narration as it was
bad=kit.said(out,[[u,v,word,rest.index(n)] for u,v,word,n in tm if n!=Q],[LINES[n] for n in rest],keys)
print('music bed rms dB',round(float(20*np.log10(np.sqrt((mix**2).mean()))),1))
assert not bad, f'Music hides words, do not publish: {bad}'
print('music mixed, words still clear')
