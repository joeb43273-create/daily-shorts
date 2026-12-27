"""3D version of 003. This records and checks the voice; three003/scene.html draws the picture over it."""
import ast, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit
src = open(f'{kit.ROOT}/episodes/003_extra_minute_v2.py').read()
LINES = ast.literal_eval(re.search(r'LINES=(\[.*?\n\])', src, re.S)[1])
KEYS = re.search(r"keys='([^']+)'", src)[1]
kit.VOICE, kit.PITCH, kit.EMOTION = 'narrator_deep.flac', (75, 185), .55  # calmer delivery drifts less

def plain(x, t, S, say): x.set_source_rgb(.05, .04, .12); x.paint()
kit.run('003_voice3d', LINES, plain, KEYS, cap=lambda *a: None)
_, tm, D = json.load(open(f'{kit.ROOT}/003_voice3d.wav.json'))
os.makedirs(f'{kit.ROOT}/three003', exist_ok=True)
open(f'{kit.ROOT}/three003/timing.js', 'w').write(f'window.TM={json.dumps(tm)};window.D={D};')
