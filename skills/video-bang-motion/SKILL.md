---
name: video-bang-motion
description: "Design kinetic type, a short promo, a title opener or a motion-led HTML sequence and export the approved format."
---

# /video-bang-motion · Bang Motion

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check bang-motion` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Choose a single visual idea from the supplied message. Mark the stressed words, shortest legible hold and last frame. Read the kit's references/architecture.md and the relevant technique or opener notes.
2. Design the final type lockup first. Animate entrances using shape, masks and hierarchy. Let the eye settle before changing the main message. Use actual glyph bounds to check accents, ascenders and wide lettering.
3. For the supplied exporter expose the paused timeline, readiness, dimensions, duration and a seek function on `window.OPENER`. Wait for every used font and clip. Compare the same frame after forward and backward seeks.
4. Review `scripts/export-frames.mjs` before adapting it to the approved local Puppeteer setup. Give it an isolated frame folder, local preview URL and explicit fps. Encode the resulting numbered PNGs at exactly that fps. Preserve alpha only in a compatible format.
5. Inspect edge crops, reading time, sharpness and ending. Deliver the HTML, export command and requested movie or transparent overlay.

## Reference

[bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources bang-motion` to locate `SKILL.md` and its supporting files.
