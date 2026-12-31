---
name: video-kokoro
description: "Synthesize local voiceover with Kokoro ONNX, tune pronunciation and pauses, and deliver WAV audio with measured timings."
---

# /video-kokoro · Kokoro ONNX

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check kokoro` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Check `kokoro-onnx`, `soundfile`, the chosen language and matching model and voice files. Confirm the approved model source and terms. Choose an available stock voice. Use a local file path for each model.
2. Prepare a spoken copy of the script. Expand acronyms, units and numbers only when the meaning is clear. Keep original display text separate. Split at natural clause boundaries and mark where the listener needs a pause.
3. Adapt `examples/save.py`. Initialize `Kokoro(model_path, voices_path)` once. Use `samples, rate = kokoro.create(line, voice=voice_id, speed=1.0, lang=language)` and write WAV at the returned sample rate. Try the hardest sentence first.
4. Review pronunciation, pace, sibilance and clipping. Fix individual lines and join consistent sample rates with measured pauses. Record start times and durations from sample counts. Check the final file with `studio.py verify voice.wav --audio-only --decode`.
5. Return the WAV, script, voice ID, speed and cue sheet. If word sync is required, align the actual assembled narration with [WhisperX](../video-whisperx/SKILL.md).

## Reference

[thewh1teagle/kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources kokoro` to locate `examples/save.py` and its supporting files.
