LINES = [
    'What if you could clone yourself, and never do chores again?',
    'Meet Iffy. He wakes up next to a button. He presses it, and pop! A clone!',
    'But this clone has a number eight on his back. Weird. Whatever!',
    'Eight goes to work. Nine washes the dishes. Ten goes to the gym.',
    'And him? He takes a nap. Best day of his life!',
    'But clones hate chores too. So they press the button.',
    'Now there are fifty clones, and only one bathroom.',
    'So they take a vote. Only the real Iffy can stay.',
    "Easy! That's me, he says. But why is everyone staring at his back?",
    'A clone takes a photo. Number seven!',
    "So where is the real Iffy? He's on a beach, asking a crab,",   # runs into line 0 when the video loops
]
KEYS = 'clone iffy number eight dishes gym nap chores fifty bathroom vote staring photo seven beach crab'
HOLDS = {9: .4}   # let the number land in silence
QUIET = [5]   # with music, 'clones' is heard as 'clowns'
VOICE = 'town'
SFX = [("pop","pop"),("weird","ding"),("work","whoosh"),("nine","whoosh"),("ten","whoosh"),("nap","ding"),("press","pop"),("fifty","thud"),("vote","thud"),("why","whoosh"),("photo","ding"),("seven","thud"),("beach","whoosh"),("crab","pop")]
