import sys
sys.path.insert(0, "src")
from myanmar_subtitle_toolkit.core import *
from myanmar_subtitle_toolkit.cli import main

SRT = """1
00:00:01,000 --> 00:00:03,500
သူမ  မေ့သွားတယ် ။ သူကတော့ မမေ့ဘူး

2
00:00:04,000 --> 00:00:06,000
မေသူ ကိုယ်လေ
"""

def test_parse():
    cues = parse_srt(SRT)
    assert len(cues) == 2 and cues[0].start == 1.0 and cues[0].end == 3.5

def test_clean():
    assert clean_burmese("ဟုတ်တယ် ။နော်") == "ဟုတ်တယ်။ နော်"

def test_split():
    out = split_lines("သူမ မေ့သွားတယ် သူကတော့ မမေ့ဘူး အရမ်းချစ်တယ်", max_chars=12)
    assert out.count("\n") == 1

def test_shift_and_srt():
    out = to_srt(shift_cues(parse_srt(SRT), 0.5))
    assert "00:00:01,500 --> 00:00:04,000" in out

def test_ass_yellow_tiktok():
    out = to_ass(parse_srt(SRT))
    assert "PlayResX: 1080" in out and "PlayResY: 1920" in out
    assert "&H0000D4FF" in out  # yellow
    assert "Noto Sans Myanmar" in out and "Dialogue: 0,0:00:01.00" in out

def test_cli(tmp_path):
    src = tmp_path / "in.srt"; src.write_text(SRT, encoding="utf-8")
    dst = tmp_path / "out.ass"
    assert main([str(src), "-o", str(dst), "--format", "ass", "--shift", "1"]) == 0
    assert "0:00:02.00" in dst.read_text(encoding="utf-8")
