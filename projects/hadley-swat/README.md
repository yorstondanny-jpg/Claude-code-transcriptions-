# Hadley v. City of South Bend (7th Cir. 24-2448), 26 Feb 2025

## Source and rights
The 7th Circuit's own recording of the public argument in Hadley v. City of South Bend, No. 24-2448, 26 Feb 2025 (CourtListener's copy: https://storage.courtlistener.com/mp3/2025/02/26/amy_hadley_v._city_of_south_bend_indiana_cl.mp3). A federal court's recording.

`source.mp3` is 2:20 to 20:40 of the recording: add 140 s to any time here for the full recording's clock. The tape is very quiet, so it was cleaned first: `highpass=f=80,volume=27dB,afftdn=nr=10:nf=-34:tn=1,alimiter=limit=0.89:level=0`.

Speakers were labelled by hand from the words, not by ear. Two judges speak and neither is named, so both are JUDGE. MS. MILLER is for Amy Hadley, MR. SMITH for the city.

## Transcription

- Clip: 0:02:20.000 to 0:20:40.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 8.80 MB).
- Length: 0:18:20.042 (1100.0 s).
- Words: 2952. Lines: 101.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 6; words over 3 s re-timed from a window re-run: 0.
- Match rate: 96.21%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (2888 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 96.21% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py hadley-swat "/home/user/pending-review-pipeline/work/tapes/hadley-clean.wav" --start 140.0 --end 1240.0 --speakers "0=MS. MILLER,2.59=JUDGE,12.0=MS. MILLER,12.6=JUDGE,22=MS. MILLER,58.5=JUDGE,67.5=MS. MILLER,87.4=JUDGE,112.1=MS. MILLER,119.3=JUDGE,128.5=MS. MILLER,133.1=JUDGE,135.9=MS. MILLER,163.6=JUDGE,171.8=MS. MILLER,184.8=JUDGE,216.1=MS. MILLER,226=JUDGE,235.6=MS. MILLER,238.7=JUDGE,253.8=MS. MILLER,258.51=JUDGE,261=MS. MILLER,272.6=JUDGE,278.8=MS. MILLER,282.4=JUDGE,311.8=MS. MILLER,414.03=JUDGE,430.8=MS. MILLER,447.7=JUDGE,459.9=MS. MILLER,470.63=JUDGE,485.9=MS. MILLER,516.41=JUDGE,544.5=MS. MILLER,562.89=JUDGE,570=MS. MILLER,580.1=JUDGE,586.9=MS. MILLER,613.2=JUDGE,617.3=MS. MILLER,645.13=JUDGE,672.7=MS. MILLER,684.55=JUDGE,694.6=MS. MILLER,711.4=JUDGE,721.9=MR. SMITH,770.7=JUDGE,780.9=MR. SMITH,782.99=JUDGE,822.3=MR. SMITH,842.47=JUDGE,848.2=MR. SMITH,875.6=JUDGE,888.7=MR. SMITH,918.1=JUDGE,947.9=MR. SMITH,989.8=JUDGE,995.8=MR. SMITH,1000=JUDGE,1017.6=MR. SMITH,1093.77=JUDGE" --title "Hadley v. City of South Bend (7th Cir. 24-2448), 26 Feb 2025"
```

_Generated 2026-12-22 by `recast.py`._
