---
name: make-video
description: Make a complete narrated 2D video on any subject from a topic, idea or existing video folder. Covers research, script, voice, animation, captions, thumbnail and upload pack. Use when the user asks to make, create or continue a video.
argument-hint: <topic, or video name to continue>
---
Make this video: $ARGUMENTS

Read `CLAUDE.md`, `config.json` and the active prompt in `prompt/` first (see "Prompts" in `CLAUDE.md`). If the folder already exists, look at which files are there and continue from the first missing step. If no topic was given, research a few ideas and pick the strongest yourself.

Keep a visible task list with these steps.

1. **Idea.** State the angle, the central question and why a casual viewer would care, in five lines or fewer. Stop if `idea` is in `approve` and the user gave only a broad topic. A specific story counts as approved.
2. **Research.** Create `work/<slug>/`. Search, open the pages, and write `research.md` there: timeline, people, numbers, quotes with speakers, disputes, links. Confirm surprising claims in two independent sources.
3. **Script.** Write `scripts/<slug>.txt`, with the same slug as the video folder, spoken words only, at about 145 words per minute (the measured pace of the Roger voice) for the length in `config.json`. Short sentences. Open on the strongest true moment and answer the central question at the end. Add the two like, subscribe and comment lines described under "Channel shout-outs" in the active prompt. Then check each factual sentence against `research.md` and fix what is unsupported. Show the script, word count, estimated length and any disputed facts. Stop if `script` is in `approve`.
4. **Voice.** Run `python pipeline.py <slug> --until timing`. It records the voice and does step 5's `align`. If the TTS command fails, show the error in plain words and offer two routes: fix the command in `config.json`, or let the user save their own audio as `work/<slug>/voice.mp3`.
5. **Timing.** Run `list`. If the score is above 1.5 or sentences are flagged, compare the script with what was spoken.
6. **Animate.** Read `kit/SHOT_GUIDE.md` and skim `kit/example_shots.py`. In `work/<slug>/`, write `shots.md` (shot, sentences, picture, labels), then `shots.py` with a `thumbnail(c)`. Use sets and clothes that fit the subject and period. Add new sets or people inside this video's `shots.py`.
   For the thumbnail, always follow "Thumbnails that get clicks" in the guide, whatever the subject or prompt: copy `kit/example_thumb.py` to `work/<slug>/thumb_art.py` and redraw it for this story. Draw it, look at it full size and at 320 pixels wide, and fix it before finishing.
7. **Check.** Run `check` and open every sheet. Fix and run it again with `--shots`. Send the user the sheets. Stop if `stills` is in `approve`.
8. **Render.** Run `python pipeline.py <slug> --yes` in the background, since a 10-minute video can take 10 minutes or more. It also joins, mixes and captions the video.
9. **Title, description and tags.** Follow the `publish-pack` skill.
10. **Hand over.** Check that `videos/<slug>/` holds exactly four files: video, thumbnail, captions, and title/description/tags. List them, the disputed facts, and ask the user to listen once before uploading.
