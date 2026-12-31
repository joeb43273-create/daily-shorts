# Recurring cast (drawing code in cast.py; approved by the owner "for now" on 2026-12-26)

Characters only. Dishes, plots and scripts from the unposted previews must not be treated as a pattern to repeat.

**Iffy is the channel's mascot and stars in every video (owner, 2026-12-30).** Draw with `iffy()` in `os/iffy.js`; rules in PLAYBOOK.md, THE SHOW.

| Name | Draw with | Look and personality |
|---|---|---|
| Chef Bruno | `bear(x,t,mouth)` | Brown bear, white coat. Warm and hearty. |
| Chef Rosie | `fox(x,t,mouth)` | Orange fox, teal coat. Sweet and quick. |
| Chef Max | `panda(x,t,mouth)` | Panda, yellow coat. Calm. |
| Chef Olive | 3D: `three004/scene.html` | Brown owl, pink coat, big amber eyes. Bakes. Added in 004, where the 3D versions of all chefs are. |
| Penny | `person(x,(.93,.14,.22),(.45,.35,.75),t,'berry',mood,mouth,look,tear)` | Strawberry, purple top. Hard-working baker. |
| Lily | `person(x,(1,.82,.12),(.15,.55,.6),t,'lemon',mood,mouth,look)` | Lemon, teal top. Penny's friend and rival. |

Original Animation Style versions of Penny and Lily (fruit heads on `figure()`): `os/005.html`.

Chefs are centred on x=540 with the head near y=710. `person` is drawn with the head at the origin. mood: happy, sad, proud.

## Stick figures (drawn by `figure` in stick.py)

| Name | Look |
|---|---|
| Teal | Teal, round head, one antenna. `who="teal"` |
| Pink | Pink, round head, ponytail. `who="pink"` |
