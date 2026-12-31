LINES = [
    'What if everything you said came true?',
    'This is Iffy, and he is so hungry, he could eat a horse. Boom! A horse.',
    'Weird. Anyway, outside, it was raining cats and dogs.',
    'His neighbor Bob was a total chicken. Poof! Bob is a chicken.',
    'Then time started to fly. And his head was in the clouds.',
    'But hold on. He never said any of that.',
    'He never said one single word. I did!',
    "Uh oh. He's looking right at me.",
    'Okay, nobody panic. At least there is no giant duck.',
    'I really need to stop asking,',   # runs into line 0 when the video loops
]
KEYS = 'everything iffy hungry horse raining cats dogs neighbor chicken time fly clouds never word looking panic giant duck asking'
HOLDS = {8: .7}   # the duck arrives in silence
VOICE = 'town'
SFX = [("boom","thud"),("outside","whoosh"),("poof","pop"),("fly","whoosh"),("clouds","ding"),("hold","ding"),("did","thud"),("right","thud"),("okay","whoosh"),("asking","thud")]
