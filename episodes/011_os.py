LINES = [
    'What if you could read every mind?',
    'This is Iffy, and he finds a funny helmet. Suddenly, he hears what everyone is thinking.',
    'A man with a big box wants a nap. His dog wants a bone. He loves it!',
    "Then he hears his friends thinking, don't tell him. Tonight, we get him.",
    'Get him? He runs home, locks the door, and hides under the bed.',
    'At midnight, the door slowly opens. The steps get closer, and closer.',
    "Surprise! It's a party. A party for him!",
    'Then he hears them thinking, I hope he likes the drum. And the bike. And the puppy.',
    'Now he knows every present. So think twice before you ask,',   # runs into line 0 when the video loops
]
KEYS = 'mind iffy helmet thinking box nap dog bone friends tonight home door bed midnight closer surprise party drum bike puppy present knows ask'
HOLDS = {5: .6}   # silence before the surprise
VOICE = 'town'
SFX = [("read","pop"),("helmet","ding"),("box","pop"),("dog","pop"),("friends","whoosh"),("runs","whoosh"),("hides","thud"),("midnight","whoosh"),("surprise","ding"),("drum","thud"),("bike","pop"),("puppy","pop"),("knows","pop")]
QUIET = [3]
