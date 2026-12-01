# Senate Banking Committee, Equifax breach hearing, 4 Oct 2017 (Sen. Kennedy)


## Transcription

- Clip: whole file, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 5.28 MB).
- Length: 0:10:59.931 (659.9 s).
- Words: 1696. Lines: 47.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 8; words over 3 s re-timed from a window re-run: 0.
- Match rate: 95.87%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (1671 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 95.87% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py equifax-senate "/home/user/pending-review-pipeline/work/equifax-data/audio/clip.wav" --title "Senate Banking Committee, Equifax breach hearing, 4 Oct 2017 (Sen. Kennedy)"
```

_Generated 2026-12-01 by `recast.py`._
