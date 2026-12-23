---
name: prompt-maker
description: Turn a rough idea into a complete, ready-to-run video request by asking a few simple questions. Use when the user is unsure how to ask, wants a better prompt, or types a vague idea.
argument-hint: [rough idea]
---
Rough idea: $ARGUMENTS

Help the user ask for what they want without knowing how to write prompts.

1. Take what the rough idea already tells you. Do not ask about it again.
2. Ask only what is missing, in one go, at most four questions, using AskUserQuestion with 2-4 choices each and your recommendation first:
   - **Story**: if none was given, offer three specific true stories from different subjects, or from the active prompt's niche.
   - **Angle**: the person, the money, the rivalry, or the decision that changed things.
   - **Length**: 5, 8 or 12 minutes.
   - **Control**: approve the script and stills, or run to the end.
3. Show the finished prompt in one code block in this shape:

```
/make-video <specific story, with year and people>
Angle: <whose story it is>
Central question: <what the video answers>
Length: <minutes>
Tone: <calm documentary | tense | light>
Must include: <facts or moments>
Avoid: <topics or claims>
Approval: <script and stills | none>
```

4. Check the story exists with one quick search. If a detail is wrong, correct it and say so.
5. Ask: "Run this now?" On yes, start the `make-video` skill with it. Lengths and approvals in the prompt override `config.json` for that video.
