---
name: publish-pack
description: Write the YouTube upload pack for a video - title, description with chapters, and tags. Use when a video is ready to upload or the user asks for SEO, titles or a description.
argument-hint: <video name>
---
Video: $ARGUMENTS

Read `scripts/<slug>.txt`, and `research.md`, `timing.json` and `shots.py` in `work/<slug>/`. Write `videos/<slug>/<slug>_youtube.txt`, under the headings `===== TITLE =====`, `===== DESCRIPTION =====` and `===== TAGS =====`. It holds the title, description and tags, and nothing else.

- **Title**: one, 60 characters or fewer if possible, 100 at most. Make it clickable, with words people search. It must be true.
- **Description**: story and main keywords in the first two lines, then chapters, sources, fact notes and three hashtags. Under 5,000 characters, no angle brackets.
- **Shout-out**: after the story lines, one line that repeats the comment question from the end of the script and invites people to subscribe.
- **Chapters**: start at 0:00, at least three, each 10 seconds or longer, taken from `timing.json`.
- **Tags**: under 500 characters in total, comma separated.

Count the characters with a command. Say that keywords are judgment, not search-volume data. In the description, include the line "Scenes are illustrated reconstructions." and remind the user to check YouTube's current AI disclosure rule.
