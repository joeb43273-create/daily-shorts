LINES = [
    'What if your wallet never ran out of money?',
    "This is Iffy, and he finds an old wallet. He takes out twenty dollars, and there's twenty more. And twenty more!",
    'So he buys a boat. Then a bigger boat. Then a tiny boat, for his boat.',
    'But everywhere he goes, an old man is watching him. And crying.',
    "What's wrong? he asks. The old man opens his wallet. It's empty.",
    'Then he takes off his hat.',
    "I'm you, he says, in fifty years. And that's my money!",
    'So he puts it all back. Every last dollar. Phew!',
    'But the next morning, his own wallet is empty.',
    'And across the street, a little kid is smiling, thinking,',   # runs into line 0 when the video loops
]
KEYS = 'wallet money iffy twenty dollars boat bigger tiny watching crying empty hat fifty years dollar morning street kid smiling thinking'
HOLDS = {5: .7}   # the question mark under the hat lands in silence
VOICE = 'town'
SFX = [("wallet","pop"),("boat","ding"),("bigger","thud"),("tiny","pop"),("everywhere","whoosh"),("opens","whoosh"),("off","pop"),("fifty","thud"),("back","whoosh"),("phew","ding"),("next","whoosh"),("street","whoosh"),("kid","ding")]
