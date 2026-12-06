# Williams v. Gerber Products Co., 9th Cir. No. 06-55921, argued 7 Feb 2008


## Transcription

- Clip: whole file, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 9.14 MB).
- Length: 0:19:02.622 (1142.6 s).
- Words: 2534. Lines: 91.
- Model: faster-whisper `small.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 35; words over 3 s re-timed from a window re-run: 0.
- Match rate: 93.96%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (2559 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 93.96% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py gerber-fruit-snacks "/tmp/claude-0/-home-user/f9cfd353-8d8f-5dfb-b9fa-da1107258432/scratchpad/dl/williams_v._gerber_products_co_cl.mp3" --speakers "0=THE SHOPPERS' LAWYER,188=GERBER'S LAWYER,800=THE SHOPPERS' LAWYER" --title "Williams v. Gerber Products Co., 9th Cir. No. 06-55921, argued 7 Feb 2008"
```

_Generated 2026-12-06 by `recast.py`._
