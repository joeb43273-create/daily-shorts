"""Shared parts of every Short: narration, captions, encoding. Each episode supplies LINES and draw()."""
import json, math, os, subprocess, sys
import cairocffi as c, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, VOICE = 1080, 1920, 30, 'am_michael'

def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def on(t, start, d=.5): return ease((t-start)/d)
def mix(a, b, k): return tuple(p+(q-p)*k for p, q in zip(a, b))

def narrate(lines, wav):
    """Speak each line; return [(start, end, line)] and total seconds."""
    from kokoro_onnx import Kokoro
    npz = f'{ROOT}/voices.npz'
    np.savez(npz, **{VOICE: np.fromfile(f'{ROOT}/node_modules/kokoro-js/voices/{VOICE}.bin', np.float32).reshape(-1, 1, 256)})
    k, sr, t, tm = Kokoro(f'{ROOT}/k.onnx', npz), 24000, .3, []
    out = [np.zeros(int(.3*sr), np.float32)]
    for l in lines:
        a, sr = k.create(l, voice=VOICE, speed=1.0, lang='en-us'); a = a.squeeze()
        tm.append((t, t+len(a)/sr, l)); out += [a, np.zeros(int(.28*sr), np.float32)]; t += len(a)/sr+.28
    out.append(np.zeros(int(.8*sr), np.float32)); a = np.concatenate(out); sf.write(wav, a, sr)
    return tm, len(a)/sr

def captions(x, t, tm, y=1500):
    for a, b, l in tm:
        if not a-.05 <= t < b+.2: continue
        w = l.split(); tot = sum(len(q)+2 for q in w); u = a
        for gr in np.array_split(w, max(1, round(len(w)/3.5))):
            dur = (b-a)*sum(len(q)+2 for q in gr)/tot
            if t < u+dur: break
            u += dur
        else: u -= dur
        x.select_font_face('Inter Display', c.FONT_SLANT_NORMAL, c.FONT_WEIGHT_BOLD); x.set_font_size(92)
        wd = x.text_extents(' '.join(gr))[4]
        if wd > 930: x.set_font_size(92*930/wd); wd = 930
        px = W/2-wd/2; x.set_line_join(c.LINE_JOIN_ROUND)
        for q in gr:
            d = (b-a)*(len(q)+2)/tot; x.move_to(px, y); x.text_path(q)
            x.set_source_rgb(.02, .07, .14); x.set_line_width(18); x.stroke_preserve()
            x.set_source_rgb(*((1, .82, .30) if u <= t < u+d else (1, 1, 1))); x.fill()
            px += x.text_extents(q+' ')[4]; u += d
        return

def run(name, lines, draw):
    """draw(ctx, t, S): paint the whole frame; S = start time of each line.
    python3 episodes/X.py         -> videos/NAME.mp4
    python3 episodes/X.py stills  -> NAME-stills.png, one still per line, to look at before rendering"""
    wav, cache = f'{ROOT}/{name}.wav', f'{ROOT}/{name}.wav.json'
    if os.path.exists(cache) and json.load(open(cache))[0] == lines: _, tm, D = json.load(open(cache))
    else:
        tm, D = narrate(lines, wav); json.dump([lines, tm, D], open(cache, 'w'))
    S = [q[0] for q in tm]
    def frame(t):
        s = c.ImageSurface(c.FORMAT_RGB24, W, H); x = c.Context(s)
        x.save(); draw(x, t, S); x.restore(); captions(x, t, tm); return s
    if 'stills' in sys.argv:
        sheet = c.ImageSurface(c.FORMAT_RGB24, 360*len(tm), 640); x = c.Context(sheet); x.scale(1/3, 1/3)
        for i, (a, b, _) in enumerate(tm): x.set_source_surface(frame(a+(b-a)*.75), i*W, 0); x.paint()
        return sheet.write_to_png(f'{ROOT}/{name}-stills.png')
    out = f'{ROOT}/videos/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
        '-af', 'loudnorm=I=-15:TP=-1.5', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '160k',
        '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    for i in range(int(D*FPS)): p.stdin.write(bytes(frame(i/FPS).get_data()))
    p.stdin.close(); assert p.wait() == 0
    got = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]))
    assert abs(got-D) < .3 and got < 60, got
    print(out, round(got, 1), 's')
