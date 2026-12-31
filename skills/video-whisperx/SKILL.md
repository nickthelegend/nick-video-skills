---
name: video-whisperx
description: "Transcribe speech and align individual words to produce timed JSON, readable subtitles and word-level WebVTT cues."
---

# /video-whisperx · WhisperX

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check whisperx` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Select the final cut and the correct language and audio stream. Measure any leading offset. Use a compatible isolated Python environment and check available alignment models for the language. Separate diarization permission and credentials from basic transcription.
2. For a CPU pass, use the approved model and `whisperx final.wav --device cpu --compute_type int8 --output_dir aligned --output_format json` if these flags match the installed CLI. For the Python API, transcribe, then load the language-specific alignment model and align the segments.
3. Review names, technical terms, numbers and code-switches against the audio. Inspect missed or unaligned tokens. Resolve them by correcting text and realigning or by measuring the audio. Retain the raw result. Mark uncertain timing explicitly.
4. Use the helper below to group aligned words into short cues. WebVTT preserves inline word starts for a compatible player. SRT carries phrase times. Adapt segmentation for the language, speakers, reading speed and target size.
5. Check cues near the first and final words, pauses, edits and speaker changes against actual playback. Keep JSON, editable captions and any requested captioned render. Use a new alignment if the edit changes.

Run from the project after checking the input filename. The helper rejects missing or overlapping timestamps and existing output files.

```sh
python3 "$STUDIO_ROOT/scripts/word_captions.py" aligned/final.json captions.vtt
python3 "$STUDIO_ROOT/scripts/word_captions.py" aligned/final.json captions.srt
```

## Reference

[m-bain/whisperX](https://github.com/m-bain/whisperX). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources whisperx` to locate `whisperx/transcribe.py` and its supporting files.
