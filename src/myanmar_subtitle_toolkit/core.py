from __future__ import annotations
import re
from dataclasses import dataclass

@dataclass
class Cue:
    start: float
    end: float
    text: str

def parse_timestamp(s: str) -> float:
    s = s.strip().replace(",", ".")
    h, m, sec = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)

def format_srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def format_ass_time(t: float) -> str:
    cs = int(round(t * 100))
    h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); sec, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{sec:02d}.{cs:02d}"

def clean_burmese(text: str) -> str:
    text = text.replace("\u200b", "").replace("\ufeff", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" +([၊။!?])", r"\1", text)
    text = re.sub(r"([၊။])([^\s])", r"\1 \2", text)
    return text.strip()

def split_lines(text: str, max_chars: int = 22, max_lines: int = 2) -> str:
    words = clean_burmese(text).split()
    if not words:
        return ""
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_chars or not cur:
            cur = cand
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    # Merge overflow into last line rather than dropping words.
    if len(lines) > max_lines:
        lines = lines[:max_lines-1] + [" ".join(lines[max_lines-1:])]
    return "\n".join(lines)

def parse_srt(content: str) -> list[Cue]:
    cues = []
    blocks = re.split(r"\n\s*\n", content.strip())
    for block in blocks:
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines: continue
        if "-->" not in lines[0]:
            lines = lines[1:]
        if not lines or "-->" not in lines[0]: continue
        a, b = lines[0].split("-->")
        cues.append(Cue(parse_timestamp(a), parse_timestamp(b), "\n".join(lines[1:])))
    return cues

def shift_cues(cues: list[Cue], offset: float) -> list[Cue]:
    return [Cue(max(0.0, c.start+offset), max(0.0, c.end+offset), c.text) for c in cues]

def to_srt(cues: list[Cue], max_chars: int = 22) -> str:
    out = []
    for i, c in enumerate(cues, 1):
        out.append(f"{i}\n{format_srt_time(c.start)} --> {format_srt_time(c.end)}\n{split_lines(c.text, max_chars)}\n")
    return "\n".join(out)

ASS_HEADER = """[Script Info]
Title: Myanmar Subtitles
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans Myanmar,64,&H0000D4FF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def to_ass(cues: list[Cue], max_chars: int = 22) -> str:
    rows = []
    for c in cues:
        text = split_lines(c.text, max_chars).replace("\n", r"\N")
        rows.append(f"Dialogue: 0,{format_ass_time(c.start)},{format_ass_time(c.end)},Default,,0,0,0,,{text}")
    return ASS_HEADER + "\n".join(rows) + "\n"
