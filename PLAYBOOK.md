# Daily Shorts: how each episode is made (one a day, posted 12:00 PM Pacific, made days ahead)

Channel: AimedLiving. Illustrated animation, aim 20-40 seconds, longer only if the story needs it (owner, 2026-12-27; no one-minute minimum). Every video is narrated, for a general audience.

## THE SHOW (owner, 2026-12-30: this section wins over anything below it that disagrees)
1. Every new video is a **"What if" story starring Iffy**. No other formats (chefs, fruit, facts, quizzes) unless the owner asks. The drawing style may change if he asks; "What if" and Iffy stay.
2. **Iffy** ("What IF-fy") is the channel's mascot and must look identical every time: `import {iffy} from './iffy.js'` in the scene, never redraw or recolor him. Turquoise head, left eye bigger, orange hoodie, one red shoe and one yellow shoe, and a golden question mark over his head that turns into "!" in the shocked mood. Keep the mark in frame and uncovered by text; save "!" for the hook and the big turns. He is curious, lazy, overconfident and never learns. Props and hats are fine for a scene. Character sheet: `cd os; bash st.sh iffy 0 1 2 3 4 5`.
3. **Voice: the sped-up Town narrator** (`VOICE = 'town'`) at any length. 30-45 s, about 115-150 words.
4. **Topic**: a wish people really have (freeze time, clone yourself, read minds, a redo button, never sleep, be invisible, talk to animals). Why it works: "What if time stopped" got 889 TikTok views, 12% engagement and 16 shares; the other formats got 22-233 and none.
5. **Story shape** (model: `episodes/007_os.py`, `os/007.html`): the wish in the first second; "Meet Iffy" and one simple rule; the fun part; it backfires; a strange clue planted early that only the twist explains (007: his first clone is number EIGHT, because he is number seven, and "7" shows on his back in the bathroom queue); the twist lands with a short silence (`HOLDS`); a last line that runs into the first line. New wish, sets, props, gags and shots every time.
6. **Thumbnail = frame 1**: Iffy huge and shocked with "!", a picture that raises a question, 3-5 words that ask it (007: "WHICH ONE IS REAL?"), not the title repeated. His face stays above the caption (y=1430).
   Build new scenes on `os/stage.js` (sets, placing, puffs, tags, `play(shots, [hook line 1, hook line 2])`); copy the shape of `os/010.html`. Look at one still per shot before rendering. Run one job at a time: recording and rendering together ran out of memory.
   **YouTube**: Buffer's free plan refused automatic YouTube posts on 2026-12-31. Try to schedule; if refused, save the same post as a draft (`saveToDraft`) on its date, and tell the owner to upload it himself.
7. Narration traps: start sentences with "He", not "Iffy" ("Iffy wakes" is heard as "if he wakes"); "Meet Iffy. He..." runs together too; "This is Iffy, and he..." and "the real Iffy" are safe; everywhere else say "he". Keep "button", "real", "boring", "nobody", "perfect" and "twenty" out of KEYS: normal American speech fails the strict sound check on them.

## Voices (owner, 2026-12-27)
- **Max** (the default for every video): `default_male_voice.flac`, `kit.EMOTION` .45, 3% faster and higher (both built into `kit.py`; do not override `kit.VOICE`, `kit.PITCH` or `kit.EMOTION`).
- Use another saved voice only when the owner tells you to, for the videos he names. This replaces any older note about other narrators.

## How to build a video (owner, 2026-12-27: every video, every format, in Original Animation Style)

- ONE mouth at a time per character (owner, 2026-12-27). Round open mouth or lined mouth, never both. Check stills where someone talks or is happy.
- Voice: see THE SHOW. Set `VOICE = 'town'` in the episode file; os/make.py handles it.
`os/kit.js` is the style: posable people and animals (`figure()`), sets, camera shots, hook title, one-word captions. Per episode write `episodes/NNN_os.py` (LINES, KEYS, SFX) and `os/NNN.html` (copy 002.html for a story, 003.html for what-if, 004.html for animals), then:
`env/bin/python os/make.py NNN voice` (Max records and every word is checked), look at stills (`cd os; bash st.sh NNN 0 3 6 ...` then open sheet.jpg), `env/bin/python os/make.py NNN video` (renders, adds quiet music and effects, re-checks every word; must print `PROBLEMS []`). Output: videos/NNN_os.mp4 and videos/NNN_cover.jpg. Run one job at a time (2 CPU cores). Every format is narrated by Max; there are no stick figures and no silent videos any more. People replace stick figures; animals stay animals. three001/, three003/, three004/ and stick.py are older styles.

## Formats (variety, not a fixed cycle; read RESEARCH.md first)

Owner's order (2026-12-26): chefs on 2026-12-30, fruit story on 2026-12-31. After that, pick a format not used in the last 4 videos (see LOG.md) and vary the order. Check RESEARCH.md's quality checklist before rendering. If RESEARCH.md is over 14 days old, refresh it with web searches (only numbers you actually saw) and add any promising new format here.

- **Facts**: surprising animal and science facts (steps 3-4 below).
- **Chefs** ("Who cooks for you?"): original animal-people chefs. Open with "Who cooks for you?", then for each of 3-4 chefs show the character and their food, and say the name and the dish. Make every dish look delicious. End with "Comment who you pick!" Each episode brings back some regulars and adds at least one new chef.
- **Fruit story**: original fruit-people in a short story with a hook, a twist and a payoff (or a to-be-continued). Recurring cast plus new faces. Keep it clean: no cheating or sexual drama, gore or cruelty. (Owner, 2026-12-26: cheating plots only if they can't hurt monetization or the channel. They can: YouTube restricts adult themes in child-appealing cartoons. So leave them out.) Use other drama: a stolen recipe, a secret identity, a friend's betrayal, a rivalry, a mix-up.

- **Guess it**: silhouette or zoomed detail, 3 rounds, countdown, hardest last, "comment your score".
- **Picture riddle**: emoji-style clues for foods, places or idioms (draw them; no movies or brands).
- **Spot the fake / odd one out**: "One of these is lying", then reveal why.
- **Tiny crew**: little workers clean up or fix something (a fridge, a phone, a body). Facts must be sourced; no health advice.
- **Comedy stories** (was stick figures): a short slapstick gag with people, narrated by Max. New story, set and gags every time; never copy another creator's characters or stories.
- **What if story** (owner approved 2026-12-26): see its section below.
- **Mini story**: a character mid-trouble, one twist, 25-35s.
- **Visual gag**: setup, escalation, twist, few words.
- **Visual puzzle**: show it, pause, solve.
- **Would you rather / survival choice / size ranking**: less proven, use occasionally.

Match the format's style sheet in RESEARCH.md (framing, colors, caption style, banners, name cards) as closely as code drawing allows; pass your own `cap(x, t, words)` to `run` when the style calls for it. Draw with shading, highlights and soft light for the 3D-looking styles.
Do not use ElevenLabs or other AI images: the owner's plan is free, which bars commercial use. Revisit only if the owner says they upgraded and approves spending credits.

For countdowns, pass `holds={line_index: seconds}` to `run` to add silence after a line (0 = first line); draw the countdown during it. Facts in any format get checked (step 3).

Recurring characters live in CAST.md (name, species or fruit, look, personality) with their drawing code in cast.py, so they look the same every time. Create both with the first episode that needs them and add each new character. Use ordinary, easy-to-pronounce names and list them in `keys`.

## Never repeat

Every video is new: a new topic, story or set of dishes, and a new title. Check LOG.md and Buffer's list_posts first. Recurring characters are fine; a reused script, dish lineup, plot or rendered video is not.

1. `bash setup.sh`
2. Read LOG.md. Choose the format (see Formats) and pick something not covered there. For facts, don't repeat the last two subjects' type (animal, body, space, physics, plants...).
3. Facts only: check every fact against at least two reliable sources (journals, museums, universities, NASA/NOAA, encyclopedias). Drop any claim that isn't solid.
4. Write 5-8 short spoken lines: a surprising first line, one idea per line, a payoff at the end.
   Write it the way a funny, curious friend talks: contractions, reactions ("Oh, and its blood?"), varied sentence length, some "!" and "?". Spell out numbers. Each line is recorded separately with Chatterbox in the **Default Male Voice** (`default_male_voice.flac`; on 2026-12-27 the owner chose a quicker, plainer delivery: EMOTION .45 and 3% faster and higher in `kit.record`. Write and pace for about 230 words a minute). The owner approved it on 2026-12-26 for all future videos; never change it unless the owner asks.
   Every take is checked twice: a word recognizer (are the words right?) and a sound recognizer (are the key words pronounced right?). Rejected takes are normal. If a line never passes, reword it and run again.
   List the key words in `run(..., keys)`: the topic, every animal, name, number and science term.
   Never loosen or skip the check, and never publish a narrated video that didn't print "narration verified". Missing a day is better than posting a bad one.
5. Copy the shape of `episodes/001_octopus.py` into a new `episodes/NNN_name.py`: LINES, `draw(x, t, S, say)`, `run(name, LINES, draw, keys)`.
   Draw new artwork, setting, colors and motion for this episode (recurring characters keep their look). Never reskin an old episode: YouTube does not pay for templated videos.
   No known characters, logos, or copied artwork. Keep important art above y=1400; captions sit at y=1430.
6. Run it with `env/bin/python episodes/NNN_name.py stills`, look at the picture, fix problems, then run it without `stills`. Recording takes several minutes.
7. Add a line to LOG.md (date, number, format, topic or dishes or plot, title, source links for facts). Commit and push to the default branch.
8. Buffer: upload_asset with url `https://raw.githubusercontent.com/joeb43273-create/daily-shorts/<commit sha>/videos/NNN_name.mp4`, wait until ready.
9. The owner approved fully automatic posting on 2026-12-26: do not ask before scheduling a video that passed every check.
   First check list_posts: at most one post per account per date, at 12:00 PM America/Los_Angeles.
   create_post on the YouTube channel (Buffer shows it as "Terrell Childs"; it is @AimedLiving): schedulingType automatic, mode customScheduled at 12:00 PM America/Los_Angeles on the target date, type short, category 27 (Education), public, not made for kids.
   isAiGenerated: true, always: the narrator is a copy of a real person's voice, which YouTube requires creators to disclose.
   Keep the tone for all ages, not aimed mainly at children: no nursery style, no "hey kids".


Default Male Voice (`default_male_voice.flac`): "Greggy", Unmute Voice Donation Project, CC0, huggingface.co/kyutai/tts-voices.

Studying reference videos: only when the owner asks in a chat. What worked was the built-in browser in the owner's desktop app, signed out, stepping through the video frame by frame (the cloud browser showed "Video unavailable").

## Animation styles (owner, 2026-12-27; these names replace any earlier use of them)
- **Original Animation Style** (the default for every video): `three001/original_style.html`. Big round cream heads with dark oval eyes and heavy brows, thin black stick limbs, small coats, hats; detailed warm 3D sets with shadows, blurred behind the figures; one bold white word at a time as the caption. Eyes never change size. Animals and objects keep their own shapes in the same look.
- **Cartoon Animation Style** (only when the owner asks for it): the toon bean people in `three001/cast.js`, shown in `three001/style_test.html`.
The general style is used by many channels. The characters, sets and stories must still be our own, never a copy of one channel's.

## Story shorts (owner, 2026-12-27: from a tutorial video he shared)
Format "story": a surprising story told by original cartoon people across several places.
1. List 10 original ideas, pick the strongest (when the owner is in the chat, let him pick). True stories need two reliable sources.
2. 20-30 s: hook line, a turn every few seconds, payoff, loop.
3. Voice: Max (free). Never ElevenLabs or any paid tool.
4. Picture: figures in the default style (see Animation styles; copy `figure()` from `three001/original_style.html`), at least 3 sets, a new shot every 2-3 s (wide, close-up, reaction), the set blurred behind the people, word captions.  Every action the narrator names is shown.
5. Music and sound effects quiet, under the voice; re-check the words after mixing.
Never copy another creator's characters, sets or scripts, and don't buy or download their files.

## Retention rules (owner, 2026-12-27: apply to every new video)
These add to the quality gate below. Check each one before scheduling.
1. Hook: the first frame and first line open on action or trouble ("This octopus's main heart just stopped"), never on stock trivia ("X has three hearts"). 3-5 words of bold on-screen text, inside the safe zone, not covering the thing it names.
2. Order for suspense: hook, then the twist, then the biggest surprise last. No textbook wrap-up ending.
3. Script like an excited friend: urgent, conversational, no flat list of facts. Keep Max's settings.
4. No dead air: `holds={n: -.16 for n in range(len(LINES))}` and trim the silent head and tail.
5. A new camera shot or visual change every 2-3 seconds.
6. Loop: the last line runs grammatically into the first, and the last frame matches the first. Chefs keep their "Comment who you pick!" ending.
7. Outside advice (another AI, a video) can be wrong: check every fact in it (on 001 it said two hearts stop; only one does).

## Hook rules from the octopus data (owner approved 2026-12-28: apply to every new video)
YouTube Studio for 001 octopus after 48 h: 46% stayed, 54% swiped away at the start (strong Shorts keep 70-90%; under 60% rarely grows). The next big drop was at 6-9 s, the gills and third-heart explanation over one still shot. Check each rule before scheduling.
1. First words: the most surprising claim inside the first second. No warm-up like "So here's something weird".
2. First frame: the best motion in the video (on 001, the swim), never a character standing still.
3. Explaining: cut lines that only explain. Keep one short clause, and change the picture while it plays.
4. Hook text: on screen for the first 3 s, and it states the claim ("Its heart just STOPPED"), not the topic ("3 HEARTS?!").
5. Ending: end on the last word with no silence after it, and the last frame matches the first.

## Lessons from the owner's videos (owner, 2026-12-30: apply to every new video)
From a faceless YouTube course and a Roblox animation walkthrough he shared. They add to the rules above and never loosen a check.
1. Could anyone have made this? If yes, change it. Give it a point of view, a joke or a character choice only this channel would make.
2. Make a show, not loose videos. Each video belongs to a named series with the same title pattern, opening and cast, so a viewer knows what the next one is. Vary the story, set, gags and shots every time, because YouTube does not pay for templated videos.
3. Borrow ideas from outside the niche. Take a topic or structure that is working in a different niche and retell it with our own characters. Never make another version of a video our own niche is already copying.
4. Spend AI effort on quality, not on more videos. Skipping a day beats posting a weak one.
5. The problem is already in frame 1, visible to the viewer before the character notices it. It gets closer or worse at every beat, seems to end, then the twist lands.
6. Loop by sound too: the small sound that opens the video plays again just before the last beat.
7. Leave the strongest visual gag without any talking. Captions stay below faces.
8. Look at one sheet of stills covering every shot before the full render, and fix the weak shots then.
9. Finish each LOG.md line with a possible part 2. Make it only if the first one did well.
10. Must read well on a TV as well as a phone: clean edges, no tiny details that carry the story, clear sound.
11. Do not spend time on tags. Put it into the first second, the title and the story.
Only when the owner asks: a wide 16:9 episode of 8 minutes or more, which can carry mid-video ads. It needs a real story, not Shorts stuck together.

## Thumbnail (every video)
- Frame 1 is the thumbnail on all platforms: subject huge and in trouble, 3-5 bold words, readable at phone size, inside the middle 2:3 of the frame (grids crop top and bottom).
- Pick that frame with `assets[].video.metadata.thumbnailOffset` (milliseconds) in `create_post`; check the post with get_post. Buffer takes no separate thumbnail image.
- Also save it as `videos/NNN_cover.jpg` (1080x1920) so the owner can upload it in YouTube Studio if he wants.

## Quality gate (every video, every format, no exceptions)
Sources and confidence are in RESEARCH.md. Do not schedule a video until all of these pass.
1. Frame 1 is the cover: the subject mid-action or in trouble, huge, eyes open, no wasted space, no title card, logo or intro. Short on-screen text only if it adds to the picture.
2. Picture and title match: the subject and question are guessable from frame 1 alone, muted. Two-sided stories: the two subjects large, contrasting, split evenly.
3. First 2 seconds say what is happening and what will be settled. A bare fact is not enough.
4. One idea, no filler, something new every few seconds, a "but" or wrong guess, then the payoff and stop. Where it fits, the ending leads back into frame 1.
5. Topic first: drop a dull topic rather than dressing it up.
6. Visibly different from earlier episodes, with a real story or lesson (YouTube rejects templated, mass-produced content). Silent videos need a clear narrative.
7. Title under 100 characters, names the subject and the open question, not the answer. Few topical hashtags, one plain description line.
8. Look before scheduling: `ffmpeg -i videos/NNN.mp4 -vf "select='eq(n,0)',scale=360:-1" -frames:v 1 cover.png` and open it, then check stills through the video. If a check fails, fix and re-render; never lower the bar to fill a slot.
9. Never delete and repost a flop, never bait comments.

## Schedule (owner, 2026-12-26, updated 12-27)
The task runs daily at 12:30 PM Pacific and makes the video for 3 days later (12-27 makes 12-30), so there is always a lead. Dates in this file are posting dates.
One Short a day at 12:00 PM America/Los_Angeles (Buffer's free plan allows one per 24 hours). Never get around the limit with another tool.
Already scheduled: 001 on 12-27, 002 on 12-28, 003 on 12-29. Make nothing for those days.

## Format: "What if" story (owner approved 2026-12-26 for daily posts)
Copy the technique of `episodes/003_extra_minute.py` (now 20-40 s if the story allows; style sheet in RESEARCH.md) with a new story, sets and characters every time.
Voice and mascot: see THE SHOW. Checks run line by line on the finished file; keep music under -29 dB relative and mute it where a check fails.

## TikTok (owner asked 2026-12-26; active once a TikTok channel is connected in Buffer)
Same video, same day, 12:00 PM Pacific, on the TikTok channel: schedulingType automatic, metadata.tiktok.isAiGenerated true, caption = YouTube title and description, at most 5 hashtags. Buffer free: 10 queued posts per channel.
No TikTok-app sounds (they need manual posting); music is baked into the video, original only.

## Instagram (owner asked 2026-12-26; active once an Instagram channel is connected in Buffer)
Same video, same time, as a Reel: schedulingType automatic (needs a Creator or Business account), metadata.instagram type reel, shouldShareToFeed true, isAiGenerated true, at most 5 hashtags.
