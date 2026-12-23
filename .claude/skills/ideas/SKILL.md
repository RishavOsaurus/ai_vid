---
name: ideas
description: Generate researched true-story video ideas on any subject with hooks, titles, thumbnails and source links. Use when the user wants ideas or does not know what to make next.
argument-hint: [subject or theme]
---
Theme: $ARGUMENTS (if empty, use the active prompt's niche; with `generic`, mix varied subjects)

Follow Task 1 in the active prompt (see "Prompts" in `CLAUDE.md`). Skip stories that already have a file in `scripts/`. Search the web for each idea and include only links you found. Give the number of ideas in `config.json`, then the three strongest with reasons. Save the list to `ideas.md` in the project root, adding to what is there.

End with: "Pick a number and I'll make it." When the user picks, continue with the `make-video` skill.
