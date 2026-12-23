---
name: fix-video
description: Change something in a finished or partly finished video, such as a scene, label, color, timing, sentence or sound. Use when the user gives a timestamp or says something looks wrong.
argument-hint: <video name> <what to change>
---
Request: $ARGUMENTS

1. Turn a time such as 2:45 into seconds and find the shot from `timing.json` and `shots.py`.
2. Choose the smallest route:
   - **Picture or label**: edit that shot, `check --shots N`, look, `render`, `finish`. Only changed shots are redrawn.
   - **Spoken words**: edit `scripts/<slug>.txt`, `voice --force`, `align`, update sentence numbers in `shots.py` if the count changed, `check`, `render`, `finish`. Tell the user first that this records the whole voice again.
   - **Sound level**: change `sfx_volume` in `config.json`, then `finish`.
3. Changing a fact needs a source in `research.md` first.
4. Say what changed and at what time to look.
