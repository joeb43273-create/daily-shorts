"""Shared parts of every Short: narration, captions, encoding. Each episode supplies LINES and draw()."""
import json, os, re, subprocess, sys
import cairocffi as c, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, VOICE = 1080, 1920, 30, int(os.environ.get('VOICE', 7))  # voice 5-9 are male

def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def on(t, start, d=.5): return ease((t-start)/d)
def mix(a, b, k): return tuple(p+(q-p)*k for p, q in zip(a, b))

def align(wav, words):
    """Start and end second of every spoken word."""
    from pocketsphinx import Decoder
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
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

def narrate(lines, wav):
    """Record takes of the whole script until three are word-perfect, keep the clearest.
    Returns [(start, end, word, line number)] and total seconds. Refuses to continue if no take is good."""
    import sherpa_onnx as so
    v, script = f'{ROOT}/voice3/', ' '.join(lines)
    tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=2, supertonic=so.OfflineTtsSupertonicModelConfig(
        *[v+f for f in ('duration_predictor.int8.onnx', 'text_encoder.int8.onnx', 'vector_estimator.int8.onnx', 'vocoder.int8.onnx', 'tts.json', 'unicode_indexer.bin', 'voice.bin')]))))
    words, good = [(w, i) for i, l in enumerate(lines) for w in l.split()], []
    for take in range(10):
        g = so.GenerationConfig(); g.sid, g.speed, g.num_steps, g.extra = VOICE, 1.05-.01*(take % 4), 32, {'lang': 'en'}
        r = tts.generate(script, g); sr = r.sample_rate; a = np.array(r.samples, np.float32)
        loud = np.flatnonzero(np.abs(a) > .01); a = a[loud[0]:loud[-1]]
        cuts = np.flatnonzero(np.diff(loud) > .45*sr)  # shorten long silences so it keeps moving
        for i in cuts[::-1]: p, q = loud[i]-loud[0], loud[i+1]-loud[0]; a = np.delete(a, slice(p+int(.2*sr), q-int(.2*sr)))
        a = np.concatenate([np.zeros(int(.25*sr), np.float32), a, np.zeros(int(.9*sr), np.float32)]); sf.write(wav, a, sr)
        heard, sure = hear(wav)
        if letters(heard) != letters(script): print(f'take {take+1} rejected, heard: {heard}'); continue
        if sure < .6: print(f'take {take+1} rejected, a word is unclear ({sure:.2f})'); continue
        tm = [(s, e, w, i) for (s, e), (w, i) in zip(align(wav, [w for w, _ in words]), words)]
        gap = [(p[2], q[2]) for p, q in zip(tm, tm[1:]) if p[2][-1].isalpha() and
               np.convolve(np.abs(a[int(p[0]*sr):int((q[0]+q[1])/2*sr)]) < .01, np.ones(int(.17*sr)), 'valid').max(initial=0) >= int(.17*sr)]
        if gap: print(f'take {take+1} rejected, pause inside a sentence near {gap}'); continue
        print(f'take {take+1} good, clearest-word floor {sure:.2f}'); good.append((sure, a, tm))
        if len(good) == 3: break
    assert good, 'No take was good enough. Reword the lines named above; do not publish this one.'
    _, a, tm = max(good, key=lambda q: q[0]); sf.write(wav, a, sr)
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

def run(name, lines, draw):
    """draw(ctx, t, S, say): paint the whole frame; S = start time of each line, say("word") = when that word is spoken.
    python3 episodes/X.py         -> videos/NAME.mp4
    python3 episodes/X.py stills  -> NAME-stills.png, one still per line, to look at before rendering"""
    wav, cache = f'{ROOT}/{name}.wav', f'{ROOT}/{name}.wav.json'
    if os.path.exists(cache) and json.load(open(cache))[0] == lines: _, tm, D = json.load(open(cache))
    else:
        tm, D = narrate(lines, wav); json.dump([lines, tm, D], open(cache, 'w'))
    S = [next(q[0] for q in tm if q[3] == i) for i in range(len(lines))]
    say = lambda word, n=1: [q[0] for q in tm if re.sub(r'\W', '', q[2].lower()) == word][n-1]  # when a word is spoken
    def frame(t):
        s = c.ImageSurface(c.FORMAT_RGB24, W, H); x = c.Context(s)
        x.save(); draw(x, t, S, say); x.restore(); captions(x, t, tm); return s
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
    assert abs(got-D) < .3 and got < 60, got
    heard, _ = hear(out)
    assert letters(heard) == letters(' '.join(lines)), f'Finished video does not match the script, do not publish: {heard}'
    print(out, round(got, 1), 's, narration verified')
