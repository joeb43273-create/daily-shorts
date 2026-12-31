"""python os/make.py EP voice   records and checks the narration (episodes/EP_os.py: LINES, KEYS, SFX), writes os/EP.timing.js
   python os/make.py EP video   renders os/EP.html, adds music and effects, re-checks every word -> videos/EP_os.mp4
   python os/make.py EP mix     the same without rendering again. QUIET = [line numbers] in the episode silences the music under those lines"""
import importlib.util, json, os, subprocess, sys
import numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import kit, stick
ep, step = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location('ep', f'{ROOT}/episodes/{ep}_os.py'); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
if not os.path.exists(f'{ROOT}/os/node_modules/three'):   # fresh machine
    subprocess.run(['npm', 'i', 'three@0.170'], cwd=f'{ROOT}/three001', check=True)
    if not os.path.lexists(f'{ROOT}/os/node_modules'): os.symlink('../three001/node_modules', f'{ROOT}/os/node_modules')
if step == 'voice' and getattr(E, 'VOICE', '') == 'town':   # owner's sped-up "In this town" narrator: faster and higher together
    import librosa
    from huggingface_hub import hf_hub_download
    kit.VOICE = os.path.relpath(hf_hub_download('kyutai/tts-voices', 'voice-donations/BrokenHypocrite.wav'), ROOT)
    kit.EMOTION, kit.PITCH, base = .35, (135, 240), kit.record
    def town(text):
        a, sr, p = base(text); k = 1.22/1.03*1.15
        return librosa.resample(a, orig_sr=round(sr*k), target_sr=sr), sr, p*k
    kit.record = town
    import soundfile as sf
    words_at = kit.align
    def slowed(wav, words):   # the word timer fails on the fast voice, so time a copy slowed back to natural speed
        k = 1.22/1.03*1.15; x, sr = librosa.load(wav, sr=None); tmp = wav+'.slow.wav'
        sf.write(tmp, librosa.resample(x, orig_sr=sr, target_sr=round(sr*k)), sr)
        seg = words_at(tmp, words); os.remove(tmp)
        return [(a/k, b/k) for a, b in seg]
    kit.align = slowed
name, cut, timing = f'{ep}_os_voice', f'{ROOT}/{ep}_os_cut.m4a', f'{ROOT}/os/{ep}.timing.js'
if step == 'voice':
    def plain(x, t, S, say): x.set_source_rgb(0, 0, 0); x.paint()
    kit.run(name, E.LINES, plain, E.KEYS, holds={n: getattr(E, 'HOLDS', {}).get(n, -.16) for n in range(len(E.LINES))}, cap=lambda *a: None)
    _, tm, D = json.load(open(f'{ROOT}/{name}.wav.json'))
    A, D2 = .2, round(D-.2-.45, 2)   # trim the silent head and tail so the loop is tight
    tm = [[round(a-A, 3), round(b-A, 3), w, n] for a, b, w, n in tm]
    open(timing, 'w').write(f'window.TM={json.dumps(tm)};window.D={D2};')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(A), '-i', f'{ROOT}/{name}.wav', '-t', str(D2), '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', '-b:a', '160k', cut], check=True)
    print(D2, 's', [next(q[0] for q in tm if q[3] == n) for n in range(len(E.LINES))])
else:
    raw = f'{ROOT}/{ep}_os_render.mp4'
    if step != 'mix': subprocess.run(['node', f'{ROOT}/three001/shoot.js', f'{ROOT}/os/{ep}.html', cut, raw], check=True, cwd=f'{ROOT}/os')
    s = open(timing).read(); tm = json.loads(s.split('window.TM=')[1].split(';window.D=')[0]); D = float(s.split('window.D=')[1].rstrip(';'))
    NOTE = {'C':262,'D':294,'E':330,'F':349,'G':392,'A':440,'c':523,'-':0}; SONG = 'CEGEAGE-DFAFGED-CEGAcAG-FEDEC---'
    mix, put = stick.soundtrack(D)
    for i, at in enumerate(np.arange(0, D-.3, .29)):
        f = NOTE[SONG[i % len(SONG)]]
        if f: put(at, stick.tone(f, f, .5, 7)+.25*stick.tone(2*f, 2*f, .5, 14), .5)
        if i % 4 == 0: b = (131,147,131,175)[i//8 % 4]; put(at, stick.tone(b, b, 1.0, 3), .35)
    kinds = dict(thud=stick.thud(), whoosh=stick.whoosh(), pop=stick.tone(700,1400,.14,14), ding=stick.tone(1500,1900,.25,10),
                 spray=stick.noise(1.0,2500,9000)*np.exp(-2.5*stick.tt(1.0)))
    word = lambda w: next(q[0] for q in tm if ''.join(c for c in q[2].lower() if c.isalpha()) == w)
    for w, kind in E.SFX: put(word(w), kinds[kind], 1.3)
    n = int(stick.SR*.15); mix[-n:] *= np.linspace(1, 0, n)
    n = int(stick.SR*3); mix[:n] *= np.r_[np.zeros(n//3*2), np.linspace(0, 1, n-n//3*2)]   # quiet under the hook so its words stay clear
    for q in getattr(E, 'QUIET', []):
        at = [w for w in tm if w[3] == q]; mix[int((at[0][0]-.1)*stick.SR):int((at[-1][1]+.1)*stick.SR)] = 0
    sf.write(f'{ROOT}/{ep}_os_bed.wav', mix/np.abs(mix).max()*.035, stick.SR)
    out = f'{ROOT}/videos/{ep}_os.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-i',f'{ROOT}/{ep}_os_bed.wav','-filter_complex','[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]',
        '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart',out], check=True)
    bad = kit.said(out, tm, E.LINES, E.KEYS.split())
    subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-i',out,'-frames:v','1',f'{ROOT}/videos/{ep}_cover.jpg'], check=True)
    print('PROBLEMS', bad)
