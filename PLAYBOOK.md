# Daily Short: how each episode is made

Channel: AimedLiving. Surprising animal and science facts, for a general audience. Illustrated animation, male narrator, 20-45 seconds.

1. `bash setup.sh`
2. Read LOG.md. Pick a topic not covered there; don't repeat the last two subjects' type (animal, body, space, physics, plants...).
3. Check every fact against at least two reliable sources (journals, museums, universities, NASA/NOAA, encyclopedias). Drop any claim that isn't solid.
4. Write 5-8 short spoken lines: a surprising first line, one idea per line, a payoff at the end.
   Write it the way a funny, curious friend talks: contractions, reactions ("Oh, and its blood?"), varied sentence length, some "!" and "?". Spell out numbers. The whole script is spoken in one take.
   Every take is checked by a separate speech recognizer. Rejected takes are normal. If all ten fail, reword the lines it names and run again.
   Never loosen or skip the check, and never publish a video that didn't print "narration verified". Missing a day is better than posting a bad one.
5. Copy the shape of `episodes/001_octopus.py` into a new `episodes/NNN_name.py`: LINES, `draw(x, t, S, say)`, `run(...)`.
   Draw new artwork, setting, colors and motion for this topic. Never reskin an old episode: YouTube does not pay for templated videos.
   No known characters, logos, or copied artwork. Keep important art above y=1400; captions sit at y=1500.
6. Run it with `stills`, look at the picture, fix problems, then run it without `stills`.
7. Add a line to LOG.md (date, number, topic, title, source links). Commit and push to the default branch.
8. Buffer: upload_asset with url `https://raw.githubusercontent.com/joeb43273-create/daily-shorts/<commit sha>/videos/NNN_name.mp4`, wait until ready.
9. create_post on the YouTube channel: automatic, customScheduled at 12:00 PM America/Los_Angeles, type short, category 27 (Education), public, not made for kids, AI-generated flag off while the art is clearly a cartoon (YouTube requires the flag for realistic AI content: turn it on for anything that could pass as real footage or a real person).
   Keep the tone for all ages, not aimed mainly at children: no nursery style, no "hey kids".
   First check list_posts: only one post per day. If today's exists, stop.
