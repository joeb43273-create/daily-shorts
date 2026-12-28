"""Octopus remake: urgent hook, faster cuts, loop. Records and checks the voice; three001/scene2.html draws the picture."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kit
LINES = [
    "This octopus's main heart just stopped, and it's completely fine.",
    "It has three. Two small ones push blood through the gills.",
    "The big one feeds the rest of its body, and it stops every time it swims!",
    "That wears it out fast, so it would rather crawl.",
    "Even wilder? The blood those hearts pump is blue!",
    "It uses copper, not iron, which helps in cold water with very little oxygen.",
    "So don't panic when someone tells you,",
]
KEYS = 'heart stopped gills stops swims crawl blue copper oxygen panic'
def plain(x, t, S, say): x.set_source_rgb(0, 0, 0); x.paint()
kit.run('001_v2_voice', LINES, plain, KEYS, holds={n: -.16 for n in range(len(LINES))}, cap=lambda *a: None)
