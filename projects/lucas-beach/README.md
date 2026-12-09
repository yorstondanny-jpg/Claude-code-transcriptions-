# Lucas v. South Carolina Coastal Council (91-453), argued 2 Mar 1992, 33:30 to 40:40 (Oyez copy of the Court's recording)


## Transcription

- Clip: 0:33:30.000 to 0:40:40.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 3.44 MB).
- Length: 0:07:10.054 (430.1 s).
- Words: 1023. Lines: 46.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 6; words over 3 s re-timed from a window re-run: 0.
- Match rate: 92.18%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (969 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 92.18% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py lucas-beach "https://s3.amazonaws.com/oyez.case-media.mp3/case_data/1991/91-453/19920302a_91-453.delivery.mp3" --start 2010.0 --end 2440.0 --speakers "0.00=JUSTICE SCALIA,2.13=MR. HARNESS,44.76=JUSTICE SCALIA,52.70=MR. HARNESS,64.64=JUSTICE SCALIA,69.97=MR. HARNESS,95.84=JUSTICE SCALIA,101.35=MR. HARNESS,125.72=JUSTICE SCALIA,134.51=MR. HARNESS,159.79=JUSTICE O'CONNOR,188.65=MR. HARNESS,203.90=JUSTICE O'CONNOR,220.17=MR. HARNESS,221.57=JUSTICE O'CONNOR,224.64=MR. HARNESS,228.19=JUSTICE O'CONNOR,229.68=MR. HARNESS,243.04=JUSTICE SCALIA,253.75=MR. HARNESS,256.94=JUSTICE SCALIA,260.61=MR. HARNESS,262.94=JUSTICE SCALIA,266.91=MR. HARNESS,274.40=JUSTICE WHITE,277.10=MR. HARNESS,280.98=JUSTICE SCALIA,290.03=MR. HARNESS,300.55=JUSTICE SCALIA,313.29=MR. HARNESS,360.37=JUSTICE O'CONNOR,381.26=MR. HARNESS,400.32=JUSTICE O'CONNOR,428.42=MR. HARNESS" --title "Lucas v. South Carolina Coastal Council (91-453), argued 2 Mar 1992, 33:30 to 40:40 (Oyez copy of the Court's recording)"
```

_Generated 2026-12-09 by `recast.py`._
