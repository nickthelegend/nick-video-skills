"""Offline smoke and regression tests. No project media, models or external services."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import studio, word_captions


ROOT = Path(__file__).resolve().parent.parent


def run(name, *args, ok=True):
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / name), *args],
                            capture_output=True, text=True)
    if ok != (result.returncode == 0):
        raise AssertionError(result.stderr or result.stdout)
    return result


class ToolTests(unittest.TestCase):
    def test_all_routes_and_links(self):
        self.assertEqual(len(studio.TOOLS), 12)
        skills = sorted((ROOT / "skills").glob("video-*/SKILL.md"))
        self.assertEqual(len(skills), 13)
        main = (ROOT / "skills/video-orchestrate/SKILL.md").read_text()
        for key, tool in studio.TOOLS.items():
            self.assertRegex(tool["revision"], r"^[a-f0-9]{40}$")
            route = f"video-{key}/SKILL.md"
            self.assertIn(route, main)
            skill = (ROOT / "skills" / route).read_text()
            self.assertIn(f"name: video-{key}\n", skill)
            self.assertIn("wait for an explicit yes", skill)
            self.assertIn(f"studio.py check {key}", skill)
            self.assertIn(f"sources {key}", skill)
            self.assertIn(tool["repo"], skill)
        for page in [ROOT / "README.md", *skills]:
            for link in re.findall(r"\]\(([^) ]+)\)", page.read_text()):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((page.parent / link).is_file(), link)

    def test_inventory_and_bad_key(self):
        result = run("studio.py", "check", "all")
        for key in studio.TOOLS:
            self.assertIn(f"{key} — ", result.stdout)
        self.assertEqual(len(run("studio.py", "list").stdout.splitlines()), 12)
        run("studio.py", "sources", "typo", ok=False)

    def test_local_runtime_is_inspected_without_running_it(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(studio, "RUNTIME", Path(tmp)):
            self.assertIsNone(studio.studio_python())
            venv = Path(tmp) / "py"
            exe = venv / "bin/python"
            exe.parent.mkdir(parents=True)
            exe.touch()
            dist = venv / "lib/python3.12/site-packages/kokoro_onnx-0.4.7.dist-info"
            dist.mkdir(parents=True)
            (dist / "METADATA").write_text("Name: kokoro-onnx\nVersion: 0.4.7\n")
            self.assertEqual(studio.studio_python(), (exe, 12, {"kokoro-onnx": "0.4.7"}))

    def test_cache_reuse_and_tamper_guard(self):
        tool = studio.TOOLS["vhs"]
        with tempfile.TemporaryDirectory() as tmp, patch.object(studio, "CACHE", Path(tmp)), \
                patch.object(studio.subprocess, "run") as child:
            dest = Path(tmp) / "vhs"
            for name in ["README.md", "LICENSE", *tool["include"]]:
                f = dest / name
                f.parent.mkdir(parents=True, exist_ok=True)
                f.touch()
            with self.assertRaises(ValueError):
                studio.fetch("vhs", tool)
            (dest / ".revision").write_text(tool["revision"])
            self.assertEqual(studio.fetch("vhs", tool), dest / tool["entry"])
            (dest / tool["entry"]).unlink()
            with self.assertRaises(ValueError):
                studio.fetch("vhs", tool)
            child.assert_not_called()

    def test_install_conflict_and_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "custom skills"
            target.mkdir()
            conflict = target / "video-vhs"
            conflict.write_text("preserve")
            run("install.py", "--dest", target, ok=False)
            self.assertEqual(list(target.iterdir()), [conflict])
            self.assertEqual(conflict.read_text(), "preserve")
            conflict.unlink()
            for _ in range(2):
                run("install.py", "--dest", target)
            self.assertEqual(len(list(target.iterdir())), 13)
            self.assertTrue((target / "video-orchestrate/SKILL.md").is_file())
            conflict.unlink()
            conflict.symlink_to(Path(tmp) / "another copy")
            run("install.py", "--dest", target, "--uninstall")
            self.assertEqual(list(target.iterdir()), [conflict])


class CaptionTests(unittest.TestCase):
    words = [{"start": 0, "end": 0.32, "word": "One"},
             {"start": 0.4, "end": 0.65, "word": "&"},
             {"start": 0.71, "end": 0.95, "word": "two"},
             {"start": 1.8, "end": 2.4, "word": "Three!"}]

    def test_inline_starts_and_pause(self):
        text = word_captions.render({"word_segments": self.words}, True)
        self.assertTrue(text.startswith("WEBVTT\n\n"))
        self.assertIn("One <00:00:00.400>&amp; <00:00:00.710>two", text)
        self.assertIn("00:00:01.800 --> 00:00:02.400", text)

    def test_segment_input_speaker_change_and_no_overwrite(self):
        words = [dict(w) for w in self.words]
        words[2]["speaker"] = "guest"
        with tempfile.TemporaryDirectory() as tmp:
            inp, out = Path(tmp) / "words.json", Path(tmp) / "track.srt"
            inp.write_text(json.dumps({"segments": [{"words": words}]}))
            run("word_captions.py", inp, out)
            text = out.read_text()
            self.assertIn("00:00:00,710 --> 00:00:00,950", text)
            run("word_captions.py", inp, out, ok=False)
            self.assertEqual(text, out.read_text())

    def test_reject_bad_timing(self):
        for item in [{"word": "test"}, {"start": 0.1, "end": 0.5, "word": "overlap"},
                     {"start": 0.5, "end": 0.5, "word": "zero"}]:
            with self.assertRaises(ValueError):
                word_captions.render({"word_segments": [self.words[0], item]}, True)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg tools unavailable")
class MediaTests(unittest.TestCase):
    def test_probe_decode_and_failures(self):
        with tempfile.TemporaryDirectory() as tmp:
            movie = Path(tmp) / "short clip.mp4"
            audio = Path(tmp) / "silent.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "color=s=160x90:r=12:d=1", "-c:v", "mpeg4", movie], check=True)
            verified = run("studio.py", "verify", movie, "--decode", "--size", "160x90",
                           "--fps", "12", "--seconds", "1", "--audio", "none")
            self.assertTrue(json.loads(verified.stdout)["decoded"])
            for flag, expected in [("--audio", "required"), ("--size", "90x160"),
                                   ("--fps", "24"), ("--seconds", "2")]:
                run("studio.py", "verify", movie, flag, expected, ok=False)
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "anullsrc=r=16000:cl=mono", "-t", "1", audio], check=True)
            run("studio.py", "verify", audio, "--audio-only", "--seconds", "1", "--decode")
            run("studio.py", "verify", audio, ok=False)
            invalid = Path(tmp) / "invalid.mp4"
            invalid.write_text("not a movie")
            run("studio.py", "verify", invalid, ok=False)


if __name__ == "__main__":
    unittest.main()
