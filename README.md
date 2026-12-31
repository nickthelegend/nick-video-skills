# nick-video-skills

Give Claude Code a video idea. [`/video-orchestrate`](skills/video-orchestrate/SKILL.md) chooses the tools, checks your machine and explains the plan. **It waits for your yes before installing anything or building the video.** Then it works through the edit, verifies the output and gives you the editable source.

> /video-orchestrate Turn this app into a 20-second launch film. Show someone importing a CSV and resolving one duplicate. Use the demo account. Give me a 1080p MP4 and the editable HTML.

> /video-orchestrate Trim long silences from interview.mov without cutting quiet words. Add word-timed captions. Keep processing local and give me a vertical clip and editable subtitles.

## Install

Use Python 3.10+ and Git on a machine that supports symbolic links. Clone somewhere permanent. The installer links all thirteen commands and leaves existing skills intact. It stops on a naming conflict.

```sh
git clone https://github.com/nickthelegend/nick-video-skills.git
cd nick-video-skills
python3 scripts/install.py
```

Start a new Claude Code session in your project and use `/video-orchestrate` or any specialist. To remove only links owned by this checkout, run `python3 scripts/install.py --uninstall` before moving or deleting the folder.

## Choose a tool directly

Each command uses the same [preflight, approval and delivery workflow](skills/video-orchestrate/references/workflow.md). An approved multi-tool plan needs one yes. The specialist guides are original instructions. The source links point to the upstream projects they use.

| Command | Best for | Source |
|---|---|---|
| [`/video-hyperframes`](skills/video-hyperframes/SKILL.md) | HTML timelines to MP4 | [HyperFrames](https://github.com/heygen-com/hyperframes) |
| [`/video-motion-graphics`](skills/video-motion-graphics/SKILL.md) | Launch, chart, loop, reel and title guides | [Motion Graphics](https://github.com/charlie947/motion-graphics-skills) |
| [`/video-bang-motion`](skills/video-bang-motion/SKILL.md) | Kinetic type, promo and intro | [Bang Motion](https://github.com/bangtutorial/bang-motion) |
| [`/video-brag`](skills/video-brag/SKILL.md) | App launch film from a working product | [Brag](https://github.com/latent-spaces/brag) |
| [`/video-manim`](skills/video-manim/SKILL.md) | Mathematical animation with Manim Community | [Manim Community](https://github.com/ManimCommunity/manim) |
| [`/video-explainer`](skills/video-explainer/SKILL.md) | Scripted explainer with a style library | [Explainer Video](https://github.com/doorlessai/explainer-video) |
| [`/video-lottie`](skills/video-lottie/SKILL.md) | Vector animation for a website or app | [Text to Lottie](https://github.com/diffusionstudio/lottie) |
| [`/video-whisperx`](skills/video-whisperx/SKILL.md) | Transcription and word alignment | [WhisperX](https://github.com/m-bain/whisperX) |
| [`/video-kokoro`](skills/video-kokoro/SKILL.md) | Local text to speech | [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx) |
| [`/video-ffmpeg`](skills/video-ffmpeg/SKILL.md) | Precise cuts, crops, captions and transcodes | [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill) |
| [`/video-auto-editor`](skills/video-auto-editor/SKILL.md) | Silence removal and editable cut lists | [Auto-Editor](https://github.com/WyattBlue/auto-editor) |
| [`/video-vhs`](skills/video-vhs/SKILL.md) | Scripted terminal demo | [VHS](https://github.com/charmbracelet/vhs) |

The motion graphics command routes to [15 guides](skills/video-motion-graphics/SKILL.md). The explainer command uses a catalog of 133 styles. The Manim command targets the Community edition.

## Check your machine

Run these from the checkout or call the script by absolute path from your target project to include its local packages. The check is read-only and works offline. Missing paths are clues to investigate, since the project may use its own environment.

```sh
python3 scripts/studio.py list
python3 scripts/studio.py check brag hyperframes
python3 scripts/studio.py check all
```

## Prepare reference files

The [catalog](scripts/tools.json) pins a Git revision per tool. The following optional commands fetch selected guides, examples and notices into the ignored `.video-sources/` directory. They run no upstream code or installers. The normal workflow retrieves missing kits after approval. Runtimes, models and hosted services are separate. Each project retains its own terms.

```sh
python3 scripts/studio.py sources motion-graphics explainer
python3 scripts/studio.py sources all
```

## Check a finished export

```sh
python3 scripts/studio.py verify film.mp4 --size 1920x1080 --fps 30 --seconds 20 --audio required --decode
python3 scripts/studio.py verify narration.wav --audio-only --decode
```

These examples use ffprobe to inspect streams and FFmpeg to decode the file. The checks cover the specified dimensions, average frame rate, container duration and audio presence. Watch the export to check legibility, pacing and synchronization.

## Build captions from local alignment

```sh
python3 scripts/word_captions.py aligned.json captions.vtt
python3 scripts/word_captions.py aligned.json captions.srt --max-chars 32 --gap 0.45
```

Supply WhisperX word alignment JSON. WebVTT keeps inline word start times for players that support them. SRT uses phrase timing. The helper flags missing or overlapping timestamps and refuses to overwrite files. Keep the source JSON for exact word end times. Use `--no-spaces` for languages that join tokens without spaces.

## Test

```sh
python3 -m unittest discover -s tests -v
```

The suite runs offline in temporary folders. Media tests use FFmpeg and ffprobe when available.
