# Becerra v. Dr Pepper/Seven Up, 9th Circuit, No. 18-16721, argued 4 Dec 2019


## Transcription

- Clip: 0:00:00.000 to 0:10:00.000 of the source, re-encoded to mono 64 kbps MP3 (`audio/source.mp3`, 4.80 MB).
- Length: 0:10:00.033 (600.0 s).
- Words: 1799. Lines: 21.
- Model: faster-whisper `medium.en` (CPU, int8, beam 5, word timestamps, no VAD filter). There is no official transcript: the wording is Whisper's, unedited.
- Music and sound cues Whisper writes as words (bracketed text, a lone "Music") are dropped: 0 tokens here.
- Words over 1.5 s trimmed to the voiced audio: 1; words over 3 s re-timed from a window re-run: 1.
- Match rate: 98.33%. With no official wording, this is Whisper against itself: a second, independent pass over 30 s windows (1831 words) agrees with this share of the first pass's words.

## Sanity checks

| check | result | detail |
|---|---|---|
| time order | PASS | 0 words start before the previous word; 0 end before they start |
| max duration | PASS | 0 words longer than 3 s |
| match rate | PASS | 98.33% (threshold 85%) |

## Files

- `audio/source.mp3`: the clip.
- `audio/words.json`: one entry per word, `{"w", "s", "e", "speaker"}` (seconds into source.mp3).
- `lines.json`: one entry per line, `{"speaker", "s", "e", "text"}`; a new line starts on a speaker change or after a sentence end followed by 0.7 s of silence.
- `laughs.md`: every pause of 0.4 s or more, ranked by loudness, and the loudest short bursts.

Regenerate with:

```
python3 recast.py diet-soda-becerra "/home/user/pending-review-pipeline/work/diet-soda/src/arg.mp3" --start 0.0 --end 600.0 --title "Becerra v. Dr Pepper/Seven Up, 9th Circuit, No. 18-16721, argued 4 Dec 2019"
```

_Generated 2026-12-13 by `recast.py`._

## Notes (PR pick, 13 Dec 2026)
- Window 0 to 600 s of the Court's own recording (https://cdn.ca9.uscourts.gov/datastore/media/2019/12/04/18-16721.mp3), published by the 9th Circuit. Clock is the full recording's.
- Speakers labelled by hand from the turn changes (the panel was Judges Siler, Bybee and Nelson; the voices are not told apart here, so each is "JUDGE"). MR. FITZGERALD argues for the customer. "Dr. Pepper Tan" corrected to "Ten" (the product).
- Ruling: Becerra v. Dr Pepper/Seven Up, Inc., 945 F.3d 1225 (9th Cir. 30 Dec 2019), Judge Bybee for the panel: no reasonable consumer reads "diet" as a promise of weight loss; dismissal affirmed.
