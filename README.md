# Myanmar Subtitle Toolkit

A free, open-source toolkit for Burmese (Myanmar) subtitles in vertical video:
clean Burmese text, fix SRT timing, split lines for TikTok 9:16, and export
styled ASS subtitles (large yellow text, raised above the TikTok UI).

မြန်မာစာတန်းထိုးများအတွက် အခမဲ့ open-source tool ဖြစ်ပါတယ်။
SRT အချိန်ပြင်ခြင်း၊ မြန်မာစာ သန့်ရှင်းခြင်း၊ TikTok 9:16 အတွက်
စာကြောင်းခွဲခြင်းနှင့် အဝါရောင် ASS စာတန်းထိုး ထုတ်ခြင်းတို့ လုပ်နိုင်ပါတယ်။

## Features

- Parse and write SRT files
- Shift all cue timing by any offset (`--shift 0.5` / `--shift -1.2`)
- Burmese text cleanup: zero-width characters, double spaces, punctuation spacing (၊ ။)
- Line splitting tuned for vertical 9:16 video (default 22 chars/line, max 2 lines)
- ASS export: 1080×1920, Noto Sans Myanmar, bold yellow (#FFD400) with black outline,
  raised margin so captions stay clear of TikTok buttons and description

## Install

```bash
pip install .
```

## Usage

```bash
# Clean + re-split an SRT
myanmar-subs input.srt -o output.srt

# Shift timing half a second later
myanmar-subs input.srt --shift 0.5 -o output.srt

# Export styled ASS for TikTok / CapCut / ffmpeg
myanmar-subs input.srt --format ass -o output.ass
```

Burn ASS into video with ffmpeg:

```bash
ffmpeg -i video.mp4 -vf "ass=output.ass" -c:a copy output.mp4
```

## Example

See `examples/example.srt`.

## Tests

```bash
python -m pytest
```

## License

MIT — see `LICENSE`. Made in Myanmar, for Myanmar creators. 🇲🇲
