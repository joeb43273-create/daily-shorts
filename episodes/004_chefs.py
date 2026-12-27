"""Who cooks for you? Records and checks the voice; three004/scene.html draws the picture over it."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit
LINES = [
    "Who cooks for you? You only get one chef!",
    "Chef Bruno flips a big stack of pancakes.",
    "Chef Rosie bakes a warm apple pie.",
    "Chef Max stretches noodles for a hot bowl of soup.",
    "But wait! There's a new chef. It's Chef Olive, with a chocolate cake!",
    "So who cooks for you? Comment who you pick!",
]
KEYS = 'cooks bruno pancakes rosie apple pie max noodles soup olive chocolate cake pick'
def plain(x, t, S, say): x.set_source_rgb(.2, .1, .05); x.paint()
kit.run('004_voice', LINES, plain, KEYS, cap=lambda *a: None)
_, tm, D = json.load(open(f'{kit.ROOT}/004_voice.wav.json'))
open(f'{kit.ROOT}/three004/timing.js', 'w').write(f'window.TM={json.dumps(tm)};window.D={D};')
