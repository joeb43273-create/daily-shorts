# Daily Short: how each episode is made

Channel: AimedLiving. Surprising animal and science facts, for a general audience. Illustrated animation, male narrator, 20-45 seconds.

1. `bash setup.sh`
2. Read LOG.md. Pick a topic not covered there; don't repeat the last two subjects' type (animal, body, space, physics, plants...).
3. Check every fact against at least two reliable sources (journals, museums, universities, NASA/NOAA, encyclopedias). Drop any claim that isn't solid.
4. Write 5-8 short spoken lines: a surprising first line, one idea per line, a payoff at the end.
   Write it the way a funny, curious friend talks: contractions, reactions ("Oh, and its blood?"), varied sentence length, some "!" and "?". Spell out numbers. Each line is recorded separately with Chatterbox in the **Default Male Voice** (`default_male_voice.flac`, EMOTION .7 in kit.py). The owner approved it on 2026-12-26 for all future videos; never change it unless the owner asks.
   Every take is checked twice: a word recognizer (are the words right?) and a sound recognizer (are the key words pronounced right?). Rejected takes are normal. If a line never passes, reword it and run again.
   List the key words in `run(..., keys)`: the topic, every animal, name, number and science term.
   Never loosen or skip the check, and never publish a video that didn't print "narration verified". Missing a day is better than posting a bad one.
5. Copy the shape of `episodes/001_octopus.py` into a new `episodes/NNN_name.py`: LINES, `draw(x, t, S, say)`, `run(name, LINES, draw, keys)`.
   Draw new artwork, setting, colors and motion for this topic. Never reskin an old episode: YouTube does not pay for templated videos.
   No known characters, logos, or copied artwork. Keep important art above y=1400; captions sit at y=1500.
6. Run it with `env/bin/python episodes/NNN_name.py stills`, look at the picture, fix problems, then run it without `stills`. Recording takes several minutes.
7. Add a line to LOG.md (date, number, topic, title, source links). Commit and push to the default branch.
8. Buffer: upload_asset with url `https://raw.githubusercontent.com/joeb43273-create/daily-shorts/<commit sha>/videos/NNN_name.mp4`, wait until ready.
9. The owner approved fully automatic posting on 2026-12-26: do not ask before scheduling a video that passed every check.
   First check list_posts: only one post per day. If today already has one (any status), stop without making a video.
   create_post on the YouTube channel (Buffer shows it as "Terrell Childs"; it is @AimedLiving): schedulingType automatic, mode customScheduled at 12:00 PM America/Los_Angeles today, type short, category 27 (Education), public, not made for kids.
   isAiGenerated: true, always: the narrator is a copy of a real person's voice, which YouTube requires creators to disclose.
   Keep the tone for all ages, not aimed mainly at children: no nursery style, no "hey kids".


Default Male Voice (`default_male_voice.flac`): "Greggy", Unmute Voice Donation Project, CC0, huggingface.co/kyutai/tts-voices.
