# Bell v. Albertson Companies, 7th Cir. No. 19-2581, argued 17 Sep 2020


## Transcription

- Clip: 0:00:00.000 to 0:36:40.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 17.60 MB).
- Length: 0:36:40.059 (2200.1 s).
- Words: 5401. Lines: 151.
- Model: faster-whisper `small.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 13; words over 3 s re-timed from a window re-run: 1.
- Match rate: 96.46%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (5442 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | FAIL | 3 words longer than 3 s; "fee." 0:00:52.500 to 0:00:57.150; "consumers" 0:03:33.740 to 0:03:37.140; "a" 0:09:50.700 to 0:09:54.000 |
| match rate | PASS | 96.46% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py bell-parmesan "/tmp/claude-0/-home-user/ad548ad1-7d84-532b-9f80-75ada93e9d6a/scratchpad/parm/parm.mp3" --start 0.0 --end 2200.0 --title "Bell v. Albertson Companies, 7th Cir. No. 19-2581, argued 17 Sep 2020"
```

_Generated 2026-12-04 by `recast.py`._
