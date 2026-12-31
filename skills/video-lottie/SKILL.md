---
name: video-lottie
description: "Create editable Lottie JSON from an animation brief or supplied SVG and test it in the target site or app."
---

# /video-lottie · Text to Lottie

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check lottie` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Read `references/player-contract.md` from the text-to-lottie kit. Identify canvas dimensions, fps, duration in frames, loop behavior, background, target player and the state the motion communicates.
2. Use the approved player workspace. Place `lottie.json` in `public/projects/<project>/scene-1/` for a new scene. Preserve any supplied path geometry, simplify groups and keep transforms relative to deliberate anchors. Include only needed fonts and images.
3. Create poses at meaningful frame numbers. Set composition and layer in and out points consistently. For a loop, match the pose and velocity across the wrap without duplicating the end frame. Prefer supported shape operations over heavy raster sequences.
4. Open the actual player URL reported by its development server. Seek to the start, extremes, final visible frame and loop seam. Verify native text, assets, transparent edges and size in the target renderer too. Provide a static reduced-motion state.
5. Deliver JSON, accompanying assets, the preview and embed instructions. Produce a video export only if part of the approved brief.

## Reference

[diffusionstudio/lottie](https://github.com/diffusionstudio/lottie). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources lottie` to locate `skills/text-to-lottie/SKILL.md` and its supporting files.
