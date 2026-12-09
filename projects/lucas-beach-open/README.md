# Lucas v. South Carolina Coastal Council (91-453), argued 2 Mar 1992, 1:00 to 4:50 (Oyez copy)


## Transcription

- Clip: 0:01:00.000 to 0:04:50.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 1.84 MB).
- Length: 0:03:50.060 (230.1 s).
- Words: 600. Lines: 29.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 1; words over 3 s re-timed from a window re-run: 0.
- Match rate: 97.33%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (597 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 97.33% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py lucas-beach-open "https://s3.amazonaws.com/oyez.case-media.mp3/case_data/1991/91-453/19920302a_91-453.delivery.mp3" --start 60.0 --end 290.0 --speakers "0.00=MR. LEWIS,39.56=CHIEF JUSTICE REHNQUIST,50.78=MR. LEWIS,52.03=JUSTICE BLACKMUN,55.18=MR. LEWIS,56.81=JUSTICE BLACKMUN,59.11=MR. LEWIS,68.56=JUSTICE SOUTER,91.43=MR. LEWIS,118.21=JUSTICE KENNEDY,135.46=MR. LEWIS,140.80=JUSTICE KENNEDY,149.42=MR. LEWIS,177.63=JUSTICE KENNEDY,185.16=MR. LEWIS,188.05=JUSTICE SCALIA,190.82=MR. LEWIS,203.10=JUSTICE SCALIA,204.13=MR. LEWIS,206.86=JUSTICE SCALIA,212.73=MR. LEWIS,213.66=JUSTICE SCALIA" --title "Lucas v. South Carolina Coastal Council (91-453), argued 2 Mar 1992, 1:00 to 4:50 (Oyez copy)"
```

_Generated 2026-12-09 by `recast.py`._
