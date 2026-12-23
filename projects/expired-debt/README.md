> Windows only: 170 to 300 s, 925 to 1090 s, 1290 to 1420 s and 2370 to 2830 s of the hearing are transcribed, merged into one words.json. The rest of the tape is not. At 1359.2 s Justice Sotomayor says "So all of those situations"; the official transcript leaves out "all of".

# expired-debt: Supreme Court No. 16-348

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2016/16-348
- Audio: https://www.supremecourt.gov/media/audio/mp3files/16-348.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2016/16-348_2cp3.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 5 min on 4 CPU cores
- Audio length: 1:01:02.112 (3662.112 s)
- `audio/argument.mp3`: mono, 64 kbps, 29.3 MB
- Official words: 1424 (plus 0 `(Laughter.)` markers), in 45 speaker turns
- ASR words: 1426
- Official words matched to an ASR word: 1351 of 1424 (**94.87%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.87% (threshold 85%).

45 words are shorter than 20 ms. These are official words the ASR didn't produce,
mostly repeats, false starts and cross-talk ("the -- the --", "I -- I think"), squeezed into the
small gap between the ASR words either side. Their order is right; their exact times are not.

## Files

- `audio/argument.mp3`: the argument audio (and `audio/quotes/`, 10-second clips, when quotes are asked for).
- `audio/words.json`: every official word in order, `{"w", "s", "e", "speaker"}`, times in seconds.
  `(Laughter.)` markers are included as entries of their own, running from the end of the word
  before to the start of the word after.
- `lines.json`: one entry per speaker turn, `{"speaker", "s", "e", "text"}`.
- `laughs.md`: each `(Laughter.)` with its time and the 25 words before it, the 10 loudest
  sub-2-second bursts outside speech, and every pause of 0.4 s or more ranked by how loud the
  room is, with the 20 words before it.
- `work/`: the raw ASR output (`asr_*.json`), the transcript PDF and run stats, kept so the
  alignment can be re-run without re-transcribing.

## How times are assigned

Official and ASR words are lowercased, stripped of punctuation and aligned with
`difflib.SequenceMatcher` (autojunk off). Matched words keep their ASR start and end.
Where the official transcript has different words from the ASR, the official words are spread
evenly across the time of the ASR words they replace; official words the ASR missed entirely are
spread across the gap between the neighbouring ASR words. If that gap is too small (under 60 ms
a word) and the neighbouring ASR word is stretched past 1.5 s, the ASR has dropped speech and
spread the neighbour over it, so the missed words share that neighbour's span instead. This
happened 1 times. ASR words with no official counterpart
are dropped. Punctuation-only tokens such as `--` are attached to the neighbouring word.

Whisper also stretches single words over the pause after or before them. Any word still longer
than 1.5 s is checked against the audio: voiced stretches (12 dB over the silence level, the
quietest 5% of the recording) inside
its span are found, blips within 0.3 s of either end are treated as bleed from the neighbouring
words, and the word is trimmed to what remains. If nothing remains it is left alone, as are
citations such as `989.166(c)`. When the voiced audio falls in clusters split by a second or
more of silence, the word keeps the first cluster if it starts within 0.3 s of the word's start
(Whisper's starts are reliable; it stretches words into the pause after them), else the last
cluster if it ends at the word's end, and is left alone otherwise. When the only sound in the span
is right at its start (or there's none), followed by a second or more of silence, the word is cut
to that sound, at least 0.2 s from its start. This trimmed 0 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 16-348 2016 expired-debt --model medium.en --opinion

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - May 15, 2017.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2016/16-348
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2016/16-348/16-348_20170515-opinion.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 1.3 MB)
- Length: 0:05:16.421 (316.421 s)
- Words: 717, transcribed by faster-whisper `medium.en` with the same settings as the
  argument. **There is no official transcript, so the wording is Whisper's.** The only check
  is against Oyez's unofficial transcript (below). Expect the odd misheard word, especially
  names and citations.
- Speakers: from the turn boundaries in Oyez's own transcript (1 turn), each
  boundary moved to the longest pause within 1.5 s of it that follows the end of a sentence
  (or the longest pause, if none does). Oyez's wording is not
  used, except where noted below.
- Word times: Whisper's, with the same stretched-word trimming as the argument (0
  trimmed, 0 re-transcribed).
- Skipped speech: none (no gap of 5 s or more with speech in it).
- Checks: 0 words out of time order; words longer than 3 s: none.
- Cross-check: Oyez's unofficial transcript agrees with 684 of Whisper's 717 words (95.4%; Oyez has 725).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| JUSTICE BREYER | 0:00:00.000 | 0:05:15.660 | 714 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] JUSTICE BREYER: Now, the second case is called Midland Funding v. Johnson. Midland Funding filed a claim as a creditor in a bankruptcy, a personal bankruptcy of Aliada Johnson. The proof of claim that it filed said that Johnson owed Midland Funding a credit card debt of about $1,900. It was a problem for Midland. That collection effort it was making was on a credit card where the last charge had been made 10 years earlier, and the statute of limitations is just six years. Johnson's lawyer objected. He said Midland couldn't get that money. And the bankruptcy court said, you're absolutely right, it's out of date. They disallowed it. Then later, John brought a lawsuit against Midland seeking damages, special damages, under the Fair Debt Collection Practices Act. Now, that act, as far as it's relevant here, says a debt collector, and we count Midland as a debt collector, cannot make a, quote, false, deceptive, or misleading representation or engage in any unfair or unconscionable means to collect a debt. Do any of those terms apply to what Midland did? The district court thought none of them applied. All it did was assert an untimely claim that might not be such a great thing, but it doesn't fall within those terms. The Eleventh Circuit, however, reversed. On the contrary, we are asked to decide who is right, and we end up agreeing with the district court. We think that the act, the Fair Debt Collection Act, does not apply those five terms. We think it's fairly clear that Midland's proof of claim, though it was filed after the statute of limitations period had run, was not false, deceptive, or misleading. Ordinarily in the law, untimeliness is an affirmative defense to be raised by the plaintiff, by the defendant, rather. The plaintiff, which is in effect what Midland wanted, doesn't have to assert it. He can assert the claim, and then the defendant has to raise it, and so he didn't do anything misleading or deceptive. We show all that by going through the Bankruptcy Code, the words there, fairly technical. Now, whether, whether filing an untimely claim is unfair or unconscionable is a much closer question, but ultimately we conclude it was not. Johnson points out that several lower courts have indicated in the context of an ordinary civil action to collect a debt, that a debt collector's assertion of a time, of a claim known to be time-barred is unfair.

### Words Whisper invented

None found.

Where Whisper's words differed from Oyez's and the re-run agreed with Oyez, the re-run's words and times replace the first pass:

- 0:02:45.540: "John Thoreau's claim was that the defendant had to raise it, and that Davidson" became "Johnson"
- 0:05:02.460: "oath of the court in the 11th" became "Eleventh"

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:12.600 | Aliada | Aleida |
| 0:00:31.900 | been | (nothing) |
| 0:00:32.320 | 10 | ten |
| 0:00:42.240 | He said | that |
| 0:00:42.920 | couldn't | could not |
| 0:00:46.060 | you're | “You are |
| 0:00:46.820 | it's | It is |
| 0:00:51.220 | John | Johnson |
| 0:01:04.120 | (nothing) | at least |
| 0:01:04.760 | it's | it is |
| 0:01:32.520 | doesn't | does not |
| 0:01:51.700 | it's | it is |
| 0:01:56.280 | statute | stature |
| 0:02:12.980 | what | (nothing) |
| 0:02:13.580 | wanted, doesn't | does not |
| 0:02:18.440 | didn't | did not |
| 0:02:32.780 | whether, | (nothing) |
| 0:02:55.740 | a | the |
| 0:02:56.400 | a | the |
| 0:03:28.980 | they're | they are |
| 0:03:32.200 | That's | That is |
| 0:03:39.540 | (nothing) | more -- |
| 0:03:52.760 | it's | it is |
| 0:04:23.560 | don't | “Do not |
| 0:05:08.200 | Ginsburg | Ginsberg |
