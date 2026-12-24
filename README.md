# ai_vid

Turn a true story into a narrated 2D animated YouTube video by chatting with [Claude Code](https://claude.com/claude-code). You name a topic or paste a script. Claude does the research, script, voice, animation, captions, thumbnail and upload text.

You don't need to write any code.

## What you get

```
videos/titanic/
  titanic.mp4              the video, 1920x1080
  titanic_thumbnail.jpg    the thumbnail
  titanic.srt              the captions
  titanic_youtube.txt      title, description and tags
```

## Install

**1. Get these two first**

- [Claude Code](https://claude.com/claude-code), with an account that can use it
- [Python 3.9 or newer](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH** in the installer.

**2. Download the project.** Choose **Code > Download ZIP** on GitHub and unzip it, or use git:

```
git clone https://github.com/RishavOsaurus/ai_vid.git
```

**3. Open a terminal in the `ai_vid` folder and run one command**

```
python setup.py
```

On Mac or Linux, use `python3` if `python` is not found. This installs everything else:

| What | Used for |
|---|---|
| edge-tts | The narrator's voice (text to speech). Free, with no account or key. |
| pycairo, numpy, pillow | Drawing the animation and pictures |
| Poppins font | On-screen text |
| ffmpeg | Building the video. Uses winget on Windows, Homebrew on Mac, or apt on Ubuntu/Debian. |

The Python packages stay inside the project folder. The font and ffmpeg are installed on your computer. If ffmpeg can't be installed automatically, setup tells you how to get it.

When you see **READY**, you're done. It is safe to run the command again.

You need internet for setup, research and the voice.

## Make a video

Open Claude Code in the `ai_vid` folder and type what you want:

| You have | Type |
|---|---|
| A topic | "Make a video about the Titanic" |
| Your own script | "Make a video from this script:" and paste it |
| Nothing yet | "Give me ideas", then pick a number |

Claude works through every step by itself. To check things along the way, add "show me the script first".

Afterwards you can say:

- "At 2:45, make the text bigger"
- "Use a different voice"
- "Continue" (picks up an unfinished video)

**Before you upload:** watch the whole video with sound, because Claude can't hear it. Check the facts and sources yourself, and check YouTube's current rules on disclosing AI content.

## Prompts

The files in `prompt/` hold the rules for research and writing.

- `generic.md` works for any subject and is the default.
- `nfl.md` is made for American football.

Say "use the nfl prompt" to use one for the current session, "always use nfl" to make it the default, or "tailor it to basketball" to create a new one.

## Settings

You can ask Claude to change these, or edit `config.json`:

| Setting | What it does |
|---|---|
| `channel_name` | Your channel's name |
| `prompt` | The default prompt, without `.md` |
| `video_minutes` | Target length |
| `number_of_ideas` | How many ideas to suggest |
| `approve` | Where to stop for your OK: `"idea"`, `"script"`, `"stills"` |
| `tts` | The voice, its speed and the program that makes it |
| `sfx_volume` | Loudness of the sound effects |

## Folders

| Folder | What it holds |
|---|---|
| `prompt/` | Reusable prompts |
| `scripts/` | Your scripts |
| `videos/` | Your finished videos |
| `work/` | Voice, timing and animation files. Keep it if you want to change a video later. |
| `kit/` | The drawing and video tools |

A video uses one name everywhere: `scripts/titanic.txt`, `work/titanic/`, `videos/titanic/`.

Your scripts, videos, working files and `ideas.md` are ignored by git, so they are not uploaded if you push your copy. New prompts and changes to `config.json` are not ignored.

## Good to know

- The voice comes from [edge-tts](https://github.com/rany2/edge-tts), which sends your script text to Microsoft's online speech service. Check its terms before commercial use, or set another program in `tts`. You can also use your own recording.
- Videos are widescreen only. Vertical Shorts are not supported yet.
- The ready-made scenes lean toward football and everyday rooms. Claude draws new ones for other subjects.

## If something goes wrong

| Problem | Try |
|---|---|
| ffmpeg is missing | Run `python setup.py` again, then open a new terminal |
| The voice fails with a 403 error | Ask Claude to update edge-tts |
| Package install fails and mentions cairo | Setup prints the command for your system. Run it, then run setup again. |
| Anything else | Paste the error into Claude Code |

## Licenses

`kit/engine.py` is MIT ([license](kit/LICENSE_engine.txt)). The Poppins font uses the SIL Open Font License ([license](kit/fonts/OFL.txt)). So does the Anton font used on thumbnails ([license](kit/fonts/Anton-OFL.txt)). No license has been chosen for the rest of the project yet.
