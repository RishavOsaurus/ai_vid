# ai_vid

Open Claude Code in this folder and say what you want. Claude researches, writes the script, records the voice, draws the scenes and makes the video.

- "Make a video about the 1904 Olympic marathon"
- "Make a video from this script: ..."
- "Pick a good true story and make a video"
- "My channel is about basketball, tailor it to that"
- "In the last video, make the text at 2:45 bigger"
- "Use a different voice"

- "Use the nfl prompt and give me ideas"

## Folders
- `prompt/`: reusable prompts. `generic.md` is the default and `nfl.md` is for football.
- `scripts/`: every script.
- `videos/`: every finished video, with its thumbnail, captions, and title/description/tags. Nothing else.
- `work/`: the working files. You never need to open it, but keep it so videos can be changed later.

They all share a name: `scripts/titanic.txt`, `videos/titanic/` and `work/titanic/`.

Listen to each video once before you upload it.

## Settings
`config.json` holds the channel name, default prompt, video length and voice. To check Claude's work along the way, set `"approve": ["script", "stills"]`.

## New computer
Install Python 3.9 or newer, ffmpeg and Claude Code, then ask Claude to run the setup.

## Licenses
`kit/engine.py` is MIT (see `kit/LICENSE_engine.txt`). The Poppins font is under the SIL Open Font License (see `kit/fonts/OFL.txt`).
