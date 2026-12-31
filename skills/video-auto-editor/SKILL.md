---
name: video-auto-editor
description: "Shorten silent pauses, tune speech cuts and export a new recording or an editable timeline using Auto-Editor."
---

# /video-auto-editor · Auto-Editor

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check auto-editor` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Inspect the source using `auto-editor info input.mp4`. Identify the dialogue stream and any other speakers, ambient noise, room tone or intentional pauses. Check the installed version's threshold units and export options.
2. Start with `auto-editor input.mp4 --margin 0.2sec --preview`. Compare removed time with the brief. Tune detection and pre/post margins with a difficult section containing quiet speech, breaths and short pauses.
3. Review the suggested cuts. Preserve deliberate beats, on-screen explanations and meaningful silent action. For multiple microphones, evaluate all relevant speech streams. Avoid trimming solely from a background track.
4. Use the approved settings without `--preview` and give `-o` a fresh filename. Export an edit list or editor project when requested. Preserve the media paths it depends on and check it reopens.
5. Listen through the shortest joins for clipped consonants, repeated audio and rushed pacing. Verify picture sync and duration savings. Generate [word captions](../video-whisperx/SKILL.md) only on the final edit or retime supplied captions through the same cut list.

## Reference

[WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources auto-editor` to locate `skills/auto-editor/SKILL.md` and its supporting files.
