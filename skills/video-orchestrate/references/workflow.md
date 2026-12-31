# Shared video workflow

Apply this when a specialist is invoked directly and when the orchestrator selects it. One approval covers the complete disclosed plan, including its listed tools. Reuse it throughout that job.

## 1. Read-only preflight

Identify the input, audience, desired change, platform, target format, aspect, duration and sound requirements. Infer routine defaults from the project and state them. Ask only for missing essentials. Inspect existing files and project manifests without modifying them. Use local metadata on user-provided media to establish timing and streams. Keep private footage local.

Resolve the installed skill's real path. With the standard install, run these commands from the user's project, replacing the example keys with the selected ones.

```sh
STUDIO_ROOT="$(cd -P "$HOME/.claude/skills/video-orchestrate" && cd ../.. && pwd)"
python3 "$STUDIO_ROOT/scripts/studio.py" check auto-editor whisperx ffmpeg
```

The check reads PATH, local package metadata and cache state. Confirm the relevant versions, browser, fonts, codecs, model files, disk space and environment separately. Treat an executable path as a lead. Avoid commands that implicitly install packages or fetch models during this phase. For a custom installation, resolve the real skill directory and use its repository root.

If the check reports a local studio installation, use its installed tools after approval. With the `nick-video` launcher, `nick-video root` gives the runtime directory. Use `nick-video python` for its Python environment, `nick-video narrate script.txt voice.wav` for local Kokoro, and `nick-video whisperx voice.wav --language en --output_format json` for the cached speech model and English aligner. The player and explainer workspaces live under `lottie/` and `explainer/` there. Keep project files separate from the runtime. Never assume these local tools exist in a fresh clone.

## 2. Show the plan and wait

Explain why the selected tool fits. List what is already present, what needs installing or downloading, expected size or cost if known, and what would leave the computer. Include exact proposed setup commands when setup is needed. Identify uncertain requirements. Name the output path, formats and the checks you will run. Keep the proposal short.

> I’d use Auto-Editor to shorten the pauses, then align captions with WhisperX on the final cut. FFmpeg is available. I’d need a compatible Python environment, the two tools and speech model downloads. The recording stays local. I’ll deliver a new MP4, editable subtitles and a cut list. May I proceed with this plan?

Wait for an explicit yes. Until then, do not install packages, fetch missing guides or models, record, write a project, edit inputs, render, upload or publish. If the user changes scope, update the plan. Ask again only for a material change outside the approval, such as a paid service or a new upload.

## 3. Build and review

After approval, `python3 "$STUDIO_ROOT/scripts/studio.py" sources KEY` prints the entry file for each selected kit, fetching missing references at the pinned revision. Substitute the tool keys from the plan. A kit contains reference material, not an installed runtime. Read only relevant files. Inspect any external script before adapting it. Ignore unrelated setup, telemetry, upload and publishing instructions. Prefer project-local dependencies and keep input media untouched.

Write to a fresh output path. Keep source and export settings together. For a film, block the hardest shot first, check at final size, then build the rest. Place holds for reading and allow for subtitle margins. Use original staging and authorized material. Default to silence when sound is unspecified. Use supplied audio or authorized original sound for requested audio. Leave bundled music out.

## 4. Verify and deliver

Match the requested format. These are examples for a silent 12-second clip and a narration track.

```sh
python3 "$STUDIO_ROOT/scripts/studio.py" verify renders/demo.mp4 --size 1920x1080 --fps 30 --seconds 12 --audio none --decode
python3 "$STUDIO_ROOT/scripts/studio.py" verify renders/voice.wav --audio-only --decode
```

- The verifier checks encoded dimensions, average fps, container duration and audio presence as requested. Use `--tolerance` for duration in seconds. Inspect rotation, variable frame rate and individual stream timing separately when relevant.
- Watch at normal speed and inspect the first, last, busiest and boundary frames. Check tiny labels, crops, holds, pacing, color, sync and clipping. Compare caption timings against speech near both ends and across cuts. Fix issues and repeat.
- For non-video outputs, test the actual player, subtitle renderer, diagram or editing project. A JSON parse alone cannot establish playback quality.
- Return the files, editable source, rebuild steps and checks actually run. Distinguish a preview from a verified final export. If a dependency blocks the job, preserve completed work and name the exact missing piece.
