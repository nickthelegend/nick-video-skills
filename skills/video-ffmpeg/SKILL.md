---
name: video-ffmpeg
description: "Translate edit notes into local trims, crops, subtitles, track selections, format changes and checked media exports."
---

# /video-ffmpeg · FFmpeg Skill

Follow the [shared workflow](../video-orchestrate/references/workflow.md). Run `studio.py check ffmpeg` through Python from the target project. Explain the requirements and **wait for an explicit yes** before setup or production. Reuse the approved plan when called by the orchestrator.

## After approval

1. Probe the inputs with `ffprobe -v error -show_streams -show_format -of json input.mp4`. Check rotation, display aspect, time base, variable frame rate, color, language and existing captions. Map each requested edit to source or output time.
2. Inspect the installed `ffmpeg-skill edit --help`. For example, `ffmpeg-skill edit input.mp4 --from 0:10 --to 0:40 --frame 9:16 --captions words.srt -o clip.mp4` creates a subtitled vertical excerpt. Match the caption clock to the actual input. Review dropped cues.
3. If direct FFmpeg was selected, map the intended streams explicitly. Use `-n` and fresh output names. Stream-copy only for compatible operations and acceptable keyframe boundaries. Decode and re-encode for precise cuts, scaling, burned captions and filters.
4. Check a short sample around the hardest boundary. Confirm subject framing through movement, even output dimensions where required, correct text shaping and preserved audio sync. Perform the final encode from the original sources.
5. Decode the result and compare duration, streams, first and last frames and subtitle boundaries with the edit notes. Deliver the command, output and external subtitle files when applicable.

Keep optional speech models separate. When word-level timing is required, use [WhisperX](../video-whisperx/SKILL.md) on the final timeline.

## Reference

[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill). Run `python3 "$STUDIO_ROOT/scripts/studio.py" sources ffmpeg` to locate `skills/ffmpeg-skill/SKILL.md` and its supporting files.
