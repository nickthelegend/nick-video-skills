---
name: video-vhs
description: "Write and render a reproducible terminal demo from a text script using a Charmbracelet VHS tape and safe local fixtures."
---

# /video-vhs · VHS

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check vhs` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Use a disposable working folder and harmless deterministic demo data. Confirm the shell, binaries, fonts, environment and terminal size. Inspect every command, sourced file and hidden step. A VHS tape executes its contents.
2. Write a `.tape` with explicit output, width, height, font size and a legible theme. Start with a clean prompt. Show one task, the command that causes it and the useful output. Avoid live accounts, shell history or credentials.
3. Use `Type` and `Enter` for deliberate input. Wait for visible results before the next interaction. Adjust typing speed and final hold for the intended platform. Keep long lines within the terminal.
4. Run `vhs demo.tape` in the approved fixture directory, inspect the movie and repeat with clean state. Look for private paths, wrapping, missing glyphs, incomplete output and a readable final frame. Deliver the tape, fixture setup and export. Leave publishing off.

A minimal local smoke test for a fresh folder uses the following tape.

```text
Output demo.mp4
Set Width 1280
Set Height 720
Set FontSize 32
Type "echo Ready"
Enter
Sleep 2s
```

## Reference

[charmbracelet/vhs](https://github.com/charmbracelet/vhs). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources vhs` to locate `examples/demo.tape` and its supporting files.
