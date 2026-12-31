---
name: video-motion-graphics
description: "Choose among fifteen motion graphics skills for charts, launch videos, title sequences, comparisons, animated covers, loops and reels."
---

# /video-motion-graphics · Motion Graphics

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check motion-graphics` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Read existing brand and motion constraints. Choose the closest guide below. The kit's `skills/<guide>/SKILL.md` files are references. Keep brand files project-local and leave agent settings unchanged.
2. Write a short timeline with one visual change per beat. Confirm real inputs for headlines, product states and numbers. Animate the same data used to draw the final state. Keep scales, units, ordering and signs truthful.
3. Build a representative beat at delivery size. For HTML use a deterministic `window.seek(seconds)` and verify non-sequential seeks. Choose [HyperFrames](../video-hyperframes/SKILL.md) for a compatible MP4 project or use the approved capture path.
4. Check the final output at phone size. Compare all chart values against the supplied data. For loops, compare frames just before and after wrap. For vertical versions, recompose text and labels within safe margins. Deliver editable source and requested export.

| Goal | Read one of these guides |
|---|---|
| Prepare the direction | `brand-intake`, `motion-brief-writer`, `reference-to-motion`, `motion-prompt-writer` |
| Product or offer launch | `launch-video`, `apple-launch-film` |
| Explanation or numerical reveal | `vox-explainer`, `animated-chart`, `milestone-reveal` |
| Effects, opener or comparison | `motion-effects`, `title-sequence-3d`, `model-showdown` |
| Distribution | `newsletter-promo`, `loop-cover`, `reel-export` |

## Reference

[charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources motion-graphics` to locate `skills/animated-chart/SKILL.md` and its supporting files.
