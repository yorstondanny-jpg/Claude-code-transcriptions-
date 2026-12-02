# Ebner v. Fresh, Inc., 9th Cir. No. 13-56644, argued 11 Jan 2016


## Transcription

- Clip: whole file, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 19.13 MB).
- Length: 0:39:51.536 (2391.5 s).
- Words: 6412. Lines: 131.
- Model: faster-whisper `small.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 28; words over 3 s re-timed from a window re-run: 1.
- Match rate: 97.24%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (6498 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 97.24% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py ebner-lipbalm "/home/user/pending-review-pipeline/work/lipbalm-tube/src/ebner.mp3" --title "Ebner v. Fresh, Inc., 9th Cir. No. 13-56644, argued 11 Jan 2016"
```

_Generated 2026-12-02 by `recast.py`._
