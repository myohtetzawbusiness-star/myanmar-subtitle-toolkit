from __future__ import annotations
import argparse, sys
from pathlib import Path
from .core import parse_srt, shift_cues, to_srt, to_ass, clean_burmese

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="myanmar-subs", description="Clean, retime and convert Burmese SRT subtitles for TikTok 9:16.")
    p.add_argument("input", help="Input .srt file")
    p.add_argument("-o", "--output", help="Output file (default: stdout)")
    p.add_argument("--format", choices=["srt", "ass"], default="srt")
    p.add_argument("--shift", type=float, default=0.0, help="Shift timing in seconds, e.g. 0.5 or -1.2")
    p.add_argument("--max-chars", type=int, default=22, help="Max characters per line (default 22)")
    args = p.parse_args(argv)
    cues = parse_srt(Path(args.input).read_text(encoding="utf-8-sig"))
    cues = shift_cues(cues, args.shift)
    for c in cues:
        c.text = clean_burmese(c.text.replace("\n", " "))
    out = to_ass(cues, args.max_chars) if args.format == "ass" else to_srt(cues, args.max_chars)
    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
