"""Shared parts of every Short: narration, captions, encoding. Each episode supplies LINES and draw()."""
import hashlib, json, os, re, subprocess, sys
import cairocffi as c, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, EMOTION = 1080, 1920, 30, .45  # EMOTION: .5 is neutral, above .8 it starts slurring words

def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def on(t, start, d=.5): return ease((t-start)/d)
def mix(a, b, k): return tuple(p+(q-p)*k for p, q in zip(a, b))

def align(wav, words):
    """Start and end second of every spoken word."""
    from pocketsphinx import Decoder
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 's16le', '-']) + bytes(16000)  # half a second of silence, or a soft last word can be dropped
    d, keys = Decoder(lm=None, beam=1e-100, pbeam=1e-100, wbeam=1e-80), [re.sub(r"[^a-z']", '', w.lower()) for w in words]
    assert all(keys), 'spell numbers and symbols out as words'
    # Rough letter-by-letter sounds are enough to time words the dictionary lacks.
    rough = dict(zip("abcdefghijklmnopqrstuvwxyz", "AE B K D EH F G HH IH JH K L M N AA P K R S T AH V W K IY Z".split()))
    for k in set(keys):
        if d.lookup_word(k) is None: d.add_word(k, ' '.join(rough[q] for q in k if q in rough), True)
    d.set_align_text(' '.join(keys)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    seg = [(q.start_frame/100, (q.end_frame+1)/100) for q in d.seg() if q.word[0] not in '<[(+']
    assert len(seg) == len(words), (len(seg), len(words))
    return seg

def letters(text):
    """Text as bare letters, so spelling of numbers, spacing and apostrophes don't count as mistakes."""
    from num2words import num2words
    text = re.sub(r'\$(\d+)', r' \1 dollars', text)
    text = re.sub(r'\bdoughnut', 'donut', re.sub(r'\bify\b', 'iffy', text, flags=re.I), flags=re.I)   # the recognizer's spelling of our mascot; his sound is checked by keys
    return re.sub('[^a-z]', '', re.sub(r'\d[\d,]*', lambda m: num2words(int(m[0].replace(',', ''))), text.lower()))

def hear(wav, _ears=[]):
    """What a separate speech recognizer hears, and its least certain word."""
    import sherpa_onnx as so
    if not _ears:
        e = f'{ROOT}/ears/'
        _ears.append(so.OfflineRecognizer.from_transducer(encoder=e+'encoder.int8.onnx', decoder=e+'decoder.int8.onnx', joiner=e+'joiner.int8.onnx',
            tokens=e+'tokens.txt', num_threads=2, model_type='nemo_transducer'))
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'])
    st = _ears[0].create_stream(); st.accept_waveform(16000, np.frombuffer(pcm, np.float32)); _ears[0].decode_stream(st); r = st.result
    return r.text, min((float(np.exp(p)) for t, p in zip(r.tokens, r.ys_log_probs) if re.search('[a-z]', t.lower())), default=0)

VOICE, PITCH = 'default_male_voice.flac', (80, 170)  # "Max", the owner's default for every video

def record(text, tts=[]):
    """One Chatterbox take in the Default Male Voice (default_male_voice.flac, a donated CC0 recording)."""
    import librosa, torch
    if not tts:
        from chatterbox.tts import ChatterboxTTS
        from huggingface_hub import snapshot_download
        tts.append(ChatterboxTTS.from_local(snapshot_download('ResembleAI/chatterbox', revision='5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18',
            allow_patterns=['ve.safetensors', 't3_cfg.safetensors', 's3gen.safetensors', 'tokenizer.json', 'conds.pt']), 'cpu'))
        tts[0].prepare_conditionals(f'{ROOT}/{VOICE}', exaggeration=EMOTION)
    a, sr = tts[0].generate(text, exaggeration=EMOTION, cfg_weight=.4)[0].numpy(), tts[0].sr
    loud = np.flatnonzero(np.abs(a) > .01); cuts = np.flatnonzero(np.diff(loud) > .45*sr)
    for i in cuts[::-1]: a = np.delete(a, slice(loud[i]+int(.2*sr), loud[i+1]-int(.2*sr)))  # shorten long silences so it keeps moving
    loud = np.flatnonzero(np.abs(a) > .01); a = a[max(0, loud[0]-int(.03*sr)):loud[-1]+int(.08*sr)]
    a = librosa.resample(a, orig_sr=round(sr*1.03), target_sr=sr)  # owner: quicker talking, a touch higher
    f0, voiced, _ = librosa.pyin(a, fmin=60, fmax=350, sr=sr)
    return a, sr, float(np.median(f0[voiced]))

def mispronounced(wav, words, keys):
    """Key words with a wrong sound: (word, sound expected, sound heard, how sure). Also returns the weakest score."""
    from speech import sounds
    r = [(w, p, h, round(q, 2)) for w, (q, p, h) in zip(words, sounds(wav, words)) if re.sub(r"[^a-z']", '', w.lower()) in keys]
    return [q for q in r if q[3] < .3], min((q[3] for q in r), default=1)

def said(video, tm, lines, keys=()):
    """The finished audio, heard one line at a time (the recognizer slips on minute-long clips). Returns what is wrong, by words or by sound."""
    bad = []
    for n, line in enumerate(lines):
        w = [q for q in tm if q[3] == n]
        def cut(lead): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(max(0, w[0][0]-.15)), '-t', str(w[-1][1]-w[0][0]+.35), '-i', video, '-af', f'adelay={lead}:all=1', f'{video}.line.wav'], check=True)
        cut(0); heard, _ = hear(f'{video}.line.wav')
        if letters(heard) != letters(line): bad.append(heard)
        wrong = mispronounced(f'{video}.line.wav', line.split(), keys)[0]
        if wrong:   # the sound score jumps with the exact cut (one good word: .13 to .90), so a word is wrong only if it fails again with a little silence in front
            cut(110); again = {q[0] for q in mispronounced(f'{video}.line.wav', line.split(), keys)[0]}; bad += [q for q in wrong if q[0] in again]
    os.remove(f'{video}.line.wav')
    return bad

def narrate(lines, wav, keys, holds={}):
    """Record each line until a take passes every check.
    Returns [(start, end, word, line number)] and total seconds. Refuses to continue if a line never passes."""
    import torch
    tm, parts, at = [], [], .25
    for n, line in enumerate(lines):
        words, good = line.split(), None
        mine = [k for k in keys if k in {re.sub(r"[^a-z']", '', w.lower()) for w in words}]   # a line that passed is kept, so rewording one line doesn't re-record the rest
        kept = f"{ROOT}/takes/{hashlib.md5(repr((n, line, mine, VOICE, EMOTION, PITCH)).encode()).hexdigest()}.npz"
        if os.path.exists(kept): k = np.load(kept); sr = int(k['sr']); good = k['a'], [tuple(q) for q in k['seg'].tolist()]
        for take in range(0 if good else 20):
            torch.manual_seed(100*n+take); from speech import foreign; a, sr, pitch = record(line); sf.write(wav, a, sr)
            heard, sure = hear(wav); wrong, weakest = mispronounced(wav, words, keys)
            why = (f'heard: {heard}' if letters(heard) != letters(line) else f'a word is unclear ({sure:.2f})' if sure < .5 else
                   f'mispronounced {wrong}' if wrong else f'voice drifted to {pitch:.0f} Hz' if not PITCH[0] < pitch < PITCH[1] else
                   f'accent slipped ({slip:.2f})' if (slip := foreign(a, sr)) > .2 else '')
            if not why:
                try: seg = align(wav, words)
                except AssertionError: seg, why = [], 'could not time the words'
                gap = [p for p, u, v in zip(words, seg, seg[1:]) if p[-1].isalpha() and
                       np.convolve(np.abs(a[int(u[0]*sr):int(sum(v)/2*sr)]) < .01, np.ones(int(.25*sr)), 'valid').max(initial=0) >= int(.25*sr)]
                if gap and not why: why = f'pause inside a sentence after {gap}'
            print(f'line {n+1} take {take+1}', 'rejected, '+why if why else f'good, weakest key sound {weakest:.2f}', flush=True)
            if not why: good = a, seg; os.makedirs(f'{ROOT}/takes', exist_ok=True); np.savez(kept, a=a, sr=sr, seg=seg); break
        assert good, f'Line {n+1} never passed. Reword it; do not publish this one.'
        a, seg = good
        a = a*(.08/np.sqrt(np.mean(a[np.abs(a) > .01]**2)))  # same loudness for every line
        tm += [(s+at, e+at, w, n) for (s, e), w in zip(seg, words)]; parts += [a, np.zeros(int((.28+holds.get(n, 0))*sr), np.float32)]; at += len(a)/sr+int((.28+holds.get(n, 0))*sr)/sr
    a = np.concatenate([np.zeros(int(.25*sr), np.float32), *parts, np.zeros(int(.6*sr), np.float32)]).astype(np.float32); sf.write(wav, a, sr)
    return tm, len(a)/sr

def captions(x, t, tm, y=1500):
    groups = [[]]
    for w in tm:
        g = groups[-1]
        if g and (g[-1][2][-1] in '.!?,' or len(g) == 4 or sum(len(q[2]) for q in g)+len(w[2]) > 17): groups.append([])
        groups[-1].append(w)
    for g, nxt in zip(groups, groups[1:]+[None]):
        if not g[0][0]-.05 <= t < (nxt[0][0]-.05 if nxt else g[-1][1]+.4): continue
        x.select_font_face('Inter Display', c.FONT_SLANT_NORMAL, c.FONT_WEIGHT_BOLD); x.set_font_size(96)
        wd = x.text_extents(' '.join(q[2] for q in g))[4]
        if wd > 930: x.set_font_size(96*930/wd); wd = 930
        px = W/2-wd/2; x.set_line_join(c.LINE_JOIN_ROUND)
        for j, (a, b, w, _) in enumerate(g):
            until = g[j+1][0] if j+1 < len(g) else 1e9
            x.move_to(px, y); x.text_path(w); x.set_source_rgb(.02, .07, .14); x.set_line_width(18); x.stroke_preserve()
            x.set_source_rgb(*((1, .82, .30) if a <= t < until else (1, 1, 1))); x.fill(); px += x.text_extents(w+' ')[4]
        return

def run(name, lines, draw, keys, holds={}, cap=captions):
    """draw(ctx, t, S, say): paint the whole frame; S = start time of each line, say("word") = when that word is spoken.
    keys = the words that must be pronounced exactly right, space-separated, lower case.
    env/bin/python episodes/X.py         -> videos/NAME.mp4
    env/bin/python episodes/X.py stills  -> NAME-stills.png, one still per line, to look at before rendering"""
    wav, cache = f'{ROOT}/{name}.wav', f'{ROOT}/{name}.wav.json'; keys = keys.split()
    missing = set(keys)-{re.sub(r"[^a-z']", '', w.lower()) for l in lines for w in l.split()}
    assert keys and not missing, f'keys must be words from the script: {missing}'
    if os.path.exists(cache) and json.load(open(cache))[0] == [lines, keys, [[n, s] for n, s in holds.items()]]: _, tm, D = json.load(open(cache))
    else:
        tm, D = narrate(lines, wav, keys, holds); json.dump([[lines, keys, list(holds.items())], tm, D], open(cache, 'w'))
    S = [next(q[0] for q in tm if q[3] == i) for i in range(len(lines))]
    say = lambda word, n=1: [q[0] for q in tm if re.sub(r'\W', '', q[2].lower()) == word][n-1]  # when a word is spoken
    def frame(t):
        s = c.ImageSurface(c.FORMAT_RGB24, W, H); x = c.Context(s)
        x.save(); draw(x, t, S, say); x.restore(); cap(x, t, tm); return s
    if 'stills' in sys.argv:
        sheet = c.ImageSurface(c.FORMAT_RGB24, 360*len(lines), 640); x = c.Context(sheet); x.scale(1/3, 1/3)
        for i, a in enumerate(S): x.set_source_surface(frame(a+((S+[D])[i+1]-a)*.75), i*W, 0); x.paint()
        return sheet.write_to_png(f'{ROOT}/{name}-stills.png')
    out = f'{ROOT}/videos/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
        '-af', 'loudnorm=I=-15:TP=-1.5', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '160k',
        '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    for i in range(int(D*FPS)): p.stdin.write(bytes(frame(i/FPS).get_data()))
    p.stdin.close(); assert p.wait() == 0
    got = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]))
    assert abs(got-D) < .3 and got <= 180, got  # Shorts can run three minutes
    bad = said(out, tm, lines, keys)
    assert not bad, f'Finished video has wrong or mispronounced words, do not publish: {bad}'
    print(out, round(got, 1), 's, narration verified')
