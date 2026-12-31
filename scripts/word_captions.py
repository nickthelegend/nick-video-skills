#!/usr/bin/env python3
"""Write WebVTT word marks or phrase SRT from aligned WhisperX JSON."""

import argparse
from html import escape
import json
import math
from pathlib import Path
import sys


def milliseconds(seconds):
    if (isinstance(seconds, bool) or not isinstance(seconds, (int, float))
            or not math.isfinite(seconds) or seconds < 0):
        raise ValueError("expected a finite nonnegative timestamp")
    return round(seconds * 1000)


def aligned_words(data):
    if not isinstance(data, dict):
        raise ValueError("expected an alignment object")
    words = data.get("word_segments")
    if not words:
        words = []
        for segment in data.get("segments", []):
            if not isinstance(segment, dict) or not segment.get("words"):
                raise ValueError("segment is missing word alignment")
            words.extend(segment["words"])
    if not words or not isinstance(words, list):
        raise ValueError("no aligned words")
    previous_end = 0
    for i, item in enumerate(words, 1):
        if not isinstance(item, dict) or not isinstance(item.get("word"), str):
            raise ValueError(f"word {i} has no text")
        word = " ".join(item["word"].split())
        try:
            start, end = (milliseconds(item.get(k)) for k in ("start", "end"))
        except ValueError as error:
            raise ValueError(f"word {i}: {error}") from error
        if not word or start < previous_end or end <= start:
            raise ValueError(f"word {i} is empty or has overlapping or invalid timing")
        previous_end = end
        yield start, end, word, item.get("speaker")


def cues(words, max_chars, max_seconds, gap):
    cue = []
    length = 0
    for item in words:
        start, end, word, speaker = item
        if cue and (start - cue[-1][1] >= 1000 * gap
                    or end - cue[0][0] > 1000 * max_seconds
                    or length + 1 + len(word) > max_chars
                    or speaker != cue[-1][3]
                    or cue[-1][2].endswith((".", "?", "!", "。", "！", "？"))):
            yield cue
            cue, length = [], 0
        length += len(word) + int(bool(cue))
        cue.append(item)
    if cue:
        yield cue


def timestamp(ms, vtt):
    seconds, rest = divmod(ms, 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    sep = "." if vtt else ","
    return f"{hours:02}:{minutes:02}:{seconds:02}{sep}{rest:03}"


def render(data, vtt, max_chars=38, max_seconds=3.5, gap=0.55, spaces=True):
    if not all(math.isfinite(n) and n > 0 for n in (max_chars, max_seconds, gap)):
        raise ValueError("cue limits must be positive and finite")
    lines = ["WEBVTT", ""] if vtt else []
    for i, cue in enumerate(cues(aligned_words(data), max_chars, max_seconds, gap), 1):
        if not vtt:
            lines.append(str(i))
        lines.append(f"{timestamp(cue[0][0], vtt)} --> {timestamp(cue[-1][1], vtt)}")
        pieces = []
        for j, (start, _, word, _) in enumerate(cue):
            mark = f"<{timestamp(start, True)}>" if j and vtt else ""
            pieces.append(mark + escape(word, quote=False))
        lines.extend([(" " if spaces else "").join(pieces), ""])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alignment", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--max-chars", type=int, default=38)
    parser.add_argument("--max-seconds", type=float, default=3.5)
    parser.add_argument("--gap", type=float, default=0.55, help="Split at pauses of this length in seconds")
    parser.add_argument("--no-spaces", action="store_true", help="Join words without inserting spaces")
    args = parser.parse_args()
    suffix = args.output.suffix.lower()
    if suffix not in {".srt", ".vtt"}:
        parser.error("output must end in .srt or .vtt")
    data = json.loads(args.alignment.read_text(encoding="utf-8"))
    content = render(data, suffix == ".vtt", args.max_chars, args.max_seconds, args.gap, not args.no_spaces)
    with args.output.open("x", encoding="utf-8") as output:
        output.write(content)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, OverflowError, TypeError) as error:
        sys.exit(str(error))
