# Senate Judiciary, That's the Ticket, 24 Jan 2023 (stretch A)


## Transcription

- Clip: 1:10:30.000 to 1:15:10.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 2.24 MB).
- Length: 0:04:40.080 (280.1 s).
- Words: 814. Lines: 24.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 0; words over 3 s re-timed from a window re-run: 0.
- Match rate: 97.54%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (820 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 97.54% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py ticketmaster-senate-a "/home/user/pending-review-pipeline/work/ticketmaster-fees/src/full.wav" --start 4230.0 --end 4510.0 --title "Senate Judiciary, That's the Ticket, 24 Jan 2023 (stretch A)"
```

_Generated 2026-11-29 by `recast.py`._
