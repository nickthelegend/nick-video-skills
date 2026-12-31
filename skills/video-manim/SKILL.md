---
name: video-manim
description: "Teach a mathematical idea through a precise animation using Manim Community Edition, Python scenes, equations and geometry."
---

# /video-manim · Manim Community

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check manim` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Confirm `manim --version` identifies the Community edition and that the environment supports the necessary fonts, Cairo or OpenGL renderer and optional TeX toolchain. This route imports from `manim`. Keep ManimGL projects on their existing engine.
2. Check the argument by hand. Define the invariant and two or more numerical checkpoints. Decide which objects move together and which stay fixed. Avoid approximations that would visually imply a false identity.
3. Implement a named `Scene` in `lesson.py`. Use one tracker for related values and labels. Reuse the same geometry during transformations. Remove temporary updaters and hold the key before and after states.
4. Run `manim -ql lesson.py Lesson` for a draft with a matching class name. Inspect labels near extrema, equation changes and numerical checkpoints. Resolve font or TeX errors before final rendering.
5. Use the approved quality, fps and resolution flags for the final pass. Inspect the actual output path reported by Manim. Return the scene, any data files and the verified movie.

## Reference

[ManimCommunity/manim](https://github.com/ManimCommunity/manim). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources manim` to locate `docs/source/tutorials/quickstart.rst` and its supporting files.
