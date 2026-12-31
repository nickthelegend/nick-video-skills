#!/usr/bin/env python3
"""Inspect video tool requirements, prepare pinned guides, or check a rendered file."""

import argparse
from fractions import Fraction
from importlib import metadata
import json
import math
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
TOOLS = json.loads((ROOT / "scripts/tools.json").read_text())
CACHE = ROOT / ".video-sources"
RUNTIME = ROOT / ".video-runtime"


def studio_python():
    """Inspect the optional local venv without executing code from the checkout."""
    venv = RUNTIME / "py"
    sites = list((venv / "lib").glob("python3.*/site-packages"))
    if len(sites) != 1 or not (venv / "bin/python").is_file():
        return None
    version = sites[0].parent.name.removeprefix("python")
    if not version.startswith("3.") or not version[2:].isdigit():
        return None
    packages = {dist.name.lower().replace("_", "-"): dist.version
                for dist in metadata.distributions(path=[str(sites[0])]) if dist.name}
    return venv / "bin/python", int(version.split(".")[1]), packages


def check(key, tool):
    print(f"\n{key} — {tool['use']} ({tool['repo']})")
    for program in tool["check"]:
        local = Path.cwd() / "node_modules/.bin" / program
        binary = local if local.is_file() else shutil.which(program)
        print(f"  {program}: {binary or 'not found on PATH'}")
    if "python" in tool:
        low, high = tool["python"]
        local_python = studio_python()
        interpreter, minor, installed_here = local_python or (sys.executable, sys.version_info.minor, {})
        usable = minor >= low and (high is None or minor < high)
        status = "in range" if usable else "outside pinned range"
        label = "Studio interpreter" if local_python else "Running interpreter"
        print(f"  {label}: {interpreter} ({status})")
        candidates = [shutil.which(f"python3.{minor}") for minor in range(low, high or 15)]
        print("  Other candidates on PATH:", ", ".join(p for p in candidates if p) or "none")
        for package in tool["packages"]:
            if local_python:
                print(f"  {package}: {installed_here.get(package, 'not found in studio environment')}")
                continue
            try:
                installed = metadata.version(package)
            except metadata.PackageNotFoundError:
                installed = "not found in running interpreter"
            print(f"  {package}: {installed}")
    for package in tool.get("modules", []):
        manifest = Path.cwd() / "node_modules" / package / "package.json"
        if not manifest.is_file():
            folder = "explainer" if key == "explainer" else "studio"
            manifest = RUNTIME / folder / "node_modules" / package / "package.json"
        print(f"  {package} package:", manifest if manifest.is_file() else "not found in project or studio")
    if (RUNTIME / "bin/nick-video").is_file():
        print("  Local launcher:", RUNTIME / "bin/nick-video")
        files = {
            "kokoro": ["models/kokoro-v1.0.onnx", "models/voices-v1.0.bin"],
            "whisperx": ["models/faster-whisper-small/model.bin",
                         "cache/torch/hub/checkpoints/wav2vec2_fairseq_base_ls960_asr_ls960.pth"],
            "lottie": ["lottie/public/canvaskit.wasm"],
            "explainer": ["explainer/core/cli.mjs"],
        }
        for name in files.get(key, []):
            path = RUNTIME / name
            state = "present" if path.is_file() and path.stat().st_size else "missing"
            print(f"  {state}: {path}")
    if key in ("hyperframes", "brag", "bang-motion", "explainer", "lottie", "motion-graphics"):
        browsers = [Path("/Applications/Google Chrome.app"), Path.home() / "Applications/Google Chrome.app"]
        browser = next((p for p in browsers if p.exists()), None)
        print("  Browser:", browser or shutil.which("chromium") or shutil.which("google-chrome")
              or "check the browser installation or renderer cache")
    print("  " + tool["requirements"])
    print("  Guides:", "cached" if complete(CACHE / key, tool) else "not cached")


def complete(directory, tool):
    marker = directory / ".revision"
    if not marker.is_file() or marker.read_text().strip() != tool["revision"]:
        return False
    expected = ["LICENSE", "README.md", tool["entry"], *tool["include"]]
    if not all((directory / filename).exists() for filename in expected):
        return False
    if tool["repo"] == "charlie947/motion-graphics-skills":
        return len(list(directory.glob("skills/*/SKILL.md"))) == 15
    if tool["repo"] == "doorlessai/explainer-video":
        return len(list(directory.glob("styles/*/STYLE.md"))) == 133
    return True


def fetch(key, tool):
    dest = CACHE / key
    entry = dest / tool["entry"]
    if dest.exists():
        if not complete(dest, tool):
            raise ValueError(f"Unexpected or incomplete cache at {dest}. Move it aside before retrying.")
        return entry
    CACHE.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
        stage = Path(tmp) / "kit"
        stage.mkdir()

        def git(*args):
            subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=stage, check=True)

        git("init", "-q")
        git("remote", "add", "origin", f"https://github.com/{tool['repo']}.git")
        files = ["LICENSE", "README.md", *tool["include"]]
        git("sparse-checkout", "set", "--no-cone", *("/" + f for f in files))
        git("fetch", "-q", "--depth=1", "--filter=blob:none", "--no-tags", "origin", tool["revision"])
        git("checkout", "-q", "--detach", tool["revision"])
        shutil.rmtree(stage / ".git")
        (stage / ".revision").write_text(tool["revision"] + "\n")
        if not complete(stage, tool):
            raise ValueError(f"Incomplete checkout of {tool['repo']}")
        stage.rename(dest)
    return entry


def verify(args):
    path = args.file.resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected a local media file")
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)
    ])
    info = json.loads(raw)
    streams = info["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = [s for s in streams if s["codec_type"] == "audio"]
    duration = float(info["format"].get("duration", 0))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("No positive container duration")
    if args.audio_only:
        if video or not audio:
            raise ValueError("Expected audio only")
    elif not video:
        raise ValueError("No video stream")
    summary = {"seconds": duration, "audio": [s["codec_name"] for s in audio]}
    if video:
        size = f"{video['width']}x{video['height']}"
        rate = video.get("avg_frame_rate", "0/0")
        fps = float(Fraction(rate)) if rate != "0/0" else 0
        summary.update(codec=video["codec_name"], size=size, average_fps=fps)
        if args.size and size != args.size:
            raise ValueError(f"Expected {args.size}, found {size}")
        if args.fps and abs(fps - float(Fraction(args.fps))) > 0.001:
            raise ValueError(f"Unexpected average frame rate {rate}")
    if (args.audio == "required" and not audio) or (args.audio == "none" and audio):
        raise ValueError(f"Unexpected audio stream count {len(audio)}")
    if args.seconds is not None and abs(args.seconds - duration) > args.tolerance:
        raise ValueError(f"Unexpected duration {duration}s")
    if args.decode:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(path),
                        "-map", "0:v?", "-map", "0:a?", "-f", "null", "-"], check=True)
        summary["decoded"] = True
    print(json.dumps(summary))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list", help="Print source links and revisions")
    for name, help_text in (("check", "Read-only local inventory, no installs or network"),
                            ("sources", "Fetch selected upstream guides and examples")):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("tools", nargs="+", choices=[*TOOLS, "all"])
    p = sub.add_parser("verify", help="Check a local media file using ffprobe")
    p.add_argument("file", type=Path)
    p.add_argument("--size", help="Encoded dimensions, for example 1920x1080")
    p.add_argument("--fps", help="Average frame rate, e.g. 30 or 30000/1001")
    p.add_argument("--seconds", type=float)
    p.add_argument("--tolerance", type=float, default=0.1, help="Duration tolerance in seconds")
    p.add_argument("--audio", choices=["required", "none"])
    p.add_argument("--audio-only", action="store_true")
    p.add_argument("--decode", action="store_true", help="Also decode all video and audio with FFmpeg")
    args = parser.parse_args()
    if args.action == "verify":
        if args.audio_only and (args.size or args.fps or args.audio == "none"):
            parser.error("Incompatible options for audio-only verification")
        verify(args)
    elif args.action == "list":
        for key, tool in TOOLS.items():
            print(f"{key:16} https://github.com/{tool['repo']}/tree/{tool['revision']}")
    else:
        if args.action == "check":
            print(platform.system(), platform.machine(), "Python", platform.python_version())
            print("Paths are hints. Check actual versions, packages and models separately.")
        for key in (TOOLS if "all" in args.tools else dict.fromkeys(args.tools)):
            if args.action == "check":
                check(key, TOOLS[key])
            else:
                print(fetch(key, TOOLS[key]), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ZeroDivisionError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
