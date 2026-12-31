---
name: video-hyperframes
description: "Render a seekable HTML composition to a local MP4 with HyperFrames. Use for an HTML film, animated webpage export or timeline repair."
---

# /video-hyperframes · HyperFrames

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check hyperframes` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Confirm Node and the installed CLI, browser and FFmpeg. Run `hyperframes doctor` if supported. Open the existing project or scaffold a new folder using the approved CLI. Agree on canvas, frame rate, root duration and a unique composition ID.
2. Use local assets with stable dimensions and wait for fonts. Set `data-start` and `data-duration` in seconds on each timed `.clip`. End each pose before the clip expires. Separate track placement from CSS stacking.
3. Register a paused timeline on `window.__timelines[id]` for the matching root. Drive all visible changes from timeline time. Seed randomness and avoid live requests or timers. Let the renderer seek video.
4. Run `hyperframes lint` and `hyperframes check --json` when available. Check that layout and contrast actually sampled frames. Preview forward and seek backward through the busiest transition. Fix clipped objects and late media.
5. Use `hyperframes render --quality delivery -o renders/film.mp4` when supported by this version. Verify encoded dimensions, playback, cue timings and final hold. Deliver composition source, local media and MP4.

The sibling hyperframes-cli guide documents flags. Keep renders local. Use the existing package manager and lockfile.

## Reference

[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources hyperframes` to locate `skills/hyperframes/SKILL.md` and its supporting files.
