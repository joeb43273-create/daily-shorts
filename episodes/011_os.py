LINES = [
    'What if your bed got twice as tall every time you hit snooze?',
    'This is Iffy, and he just wants five more minutes.',
    'One press, and his two-foot bed is four feet tall.',
    'Press. Eight feet! Then, a pillow falls on his head.',
    'But he already has his pillow. Weird. Whatever!',
    'Press. Sixteen feet! Goodbye, roof.',
    'Press, press, press. He waves at a neighbor. Then a pigeon. Then a pilot.',
    "Ten presses. Two thousand feet! And now he's late for work.",
    'So he looks down. Uh oh.',
    "Okay, I'm up! he yells. I'm up! But then, he hears snoring.",
    "And it isn't him.",
    "Way above him, there's another bed. A much, much taller bed.",
    "And who's in it? His boss! And she's missing a pillow.",
    'She yawns, hits the snooze, and asks him,',   # runs into line 0 when the video loops
]
KEYS = 'bed snooze iffy minutes press feet pillow roof neighbor pigeon pilot late work snoring taller boss yawns'
HOLDS = {8: 0, 9: 0, 10: .7}   # the snore lands in silence; 8 and 9 keep a full gap so the next line doesn't run into them
VOICE = 'town'
SFX = [("minutes","ding"),("four","whoosh"),("eight","whoosh"),("falls","pop"),("weird","ding"),("sixteen","whoosh"),("roof","thud"),("neighbor","pop"),("pigeon","pop"),("pilot","pop"),("thousand","whoosh"),("down","whoosh"),("uh","thud"),("snoring","ding"),("above","whoosh"),("boss","thud"),("missing","pop"),("yawns","ding")]
