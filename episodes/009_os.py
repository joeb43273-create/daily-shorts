LINES = [
    'What if you could turn invisible, and nobody could ever see you?',
    "This is Iffy, and he finds some strange candy. One bite, and poof! He's gone.",
    'He walks right up to his boss, and takes her donut. She blames Kevin.',
    'Then he sneaks into the movies. The sign says, sold out.',
    'But inside, every seat is empty. Perfect!',
    'So he sits down. And the seat says, ouch!',
    "He tries another one. Hey! Somebody's sitting here!",
    'Every seat is taken. They all ate the candy too.',
    'So he asks, how do we turn it off? And the whole room goes silent.',
    "Then the lights go down, and the movie starts. It's called,",   # runs into line 0 when the video loops
]
KEYS = 'invisible iffy candy gone boss donut movies sign sold seat empty ouch sitting taken silent lights movie called'
HOLDS = {8: .5}
QUIET = [6]
VOICE = 'town'
SFX = [("poof","pop"),("donut","pop"),("kevin","ding"),("movies","whoosh"),("empty","whoosh"),("ouch","thud"),("hey","thud"),("taken","pop"),("silent","ding"),("lights","whoosh"),("called","ding")]
