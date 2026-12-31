---
name: video-explainer
description: "Create an explanation from a script or topic using a catalog of 133 visual styles, deterministic scenes, narration timing and layout checks."
---

# /video-explainer · Explainer Video

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check explainer` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Open `styles/INDEX.md`. Shortlist two styles by the visual problem, such as a timeline, system diagram or physical cutaway. Read the candidate `STYLE.md` files and inspect the demo HTML. Choose one visual language and use fresh content.
2. Write a factual outline. Give each claim a source from the brief and each scene one visible action. Mark what must remain readable after the reveal. For narration, time the cut from actual recorded speech or approved [local voiceover](../video-kokoro/SKILL.md).
3. Use an approved engine working copy with its dependencies, keeping the reference cache untouched. Inspect `node core/cli.mjs --help`. Build a deterministic HTML scene using the stage's text drawing helpers so the layout checker can measure labels.
4. Run `node core/render/readcheck.mjs film.html --aspect both` when both versions are requested. Inspect each target aspect and fix label collisions, crop errors or camera occlusions. Recompose narrow shots independently.
5. Use `node core/render/render-video.mjs film.html --aspect 16:9 --out renders/film.mp4` with the target settings. Add only approved audio and captions. Check timing, first and last frames, speech clarity and the exported file. Keep sources and render settings.

The cache includes the 133 style folders and engine references. Review runtime requirements separately. Keep optional hosted narration off unless selected.

## Reference

[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources explainer` to locate `skills/explainer-video/SKILL.md` and its supporting files.
