"""Music bed for the 3D version, then every line is checked again: env/bin/python three003/music.py"""
import ast, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit, stick
src = open(f'{kit.ROOT}/episodes/003_extra_minute_3d.py').read()
exec(src[src.index('src = open'):src.index('def plain')])
keys = KEYS
# quiet music bed, a tick under the frozen parts and a swish on each picture change, mixed under the verified narration
import json,subprocess,numpy as np,soundfile as sf
_,tm,D=json.load(open(f'{kit.ROOT}/003_voice3d.wav.json'))
if 'stills' not in sys.argv:
    mix,put=stick.soundtrack(D)
    for i,at in enumerate(np.arange(0,D-1,.33)):
        n=(196,233,294,233,175,220,262,220)[i%8]; put(at,stick.tone(n,n,.34,7)+.3*stick.tone(2*n,2*n,.34,12),.5)
        if i%3==0: put(at,stick.tone(2400,2400,.04,60),.25)
    S=[next(q[0] for q in tm if q[3]==i) for i in range(len(LINES))]
    for at in S[1:]: put(max(0,at-.15),stick.whoosh(),.8)
    out=f'{kit.ROOT}/videos/003_extra_minute_3d.mp4'; bed=f'{kit.ROOT}/003_bed_3d.wav'
    for n in (6,7):  # no music under these two lines: it blurred "bench" and "thirty" last time
        w=[q for q in tm if q[3]==n]; mix[int((w[0][0]-.2)*stick.SR):int((w[-1][1]+.25)*stick.SR)]=0
    peak=np.abs(mix).max(); sf.write(bed,mix/peak*.035,stick.SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-i',bed,'-i',f'{kit.ROOT}/003_voice3d.wav','-filter_complex','[2:a]loudnorm=I=-15:TP=-1.5,aresample=48000[v];[1:a]aresample=48000[b];[v][b]amix=inputs=2:duration=first:normalize=0[a]',
        '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart',out+'.tmp.mp4'],check=True)
    os.replace(out+'.tmp.mp4',out)
    bad=kit.said(out,tm,LINES,keys.split())
    assert not bad, f'Music hides words, do not publish: {bad}'
    print('music mixed, words still clear')
