# booking-word: Supreme Court No. 19-46

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2019/19-46
- Audio: https://www.supremecourt.gov/media/audio/mp3files/19-46.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2019/19-46_bq7d.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 60 min on 4 CPU cores
- Audio length: 1:15:50.928 (4550.928 s)
- `audio/argument.mp3`: mono, 64 kbps, 36.4 MB
- Official words: 9829 (plus 1 `(Laughter.)` markers), in 140 speaker turns
- ASR words: 9628
- Official words matched to an ASR word: 9090 of 9829 (**92.48%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 92.48% (threshold 85%).

281 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 8 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 19 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 19-46 2019 booking-word --model medium.en --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-61.9 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 1:00:30.370 | 3630.370 | under speech | 0.00 | 0.00 | - | - | ever be dispositive? No. So let me be clear. A district court -- and it sounds like we would have lost had you been the trial court -- could rule against us -- |

## Petitioner's opening, first 3 minutes

Everything said from 0:00:11.840 to 0:03:11.840, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:11.840] MS. ROSS: Mr. Chief Justice, and may it please the Court: It is a fundamental principle of trademark law that no party can obtain a trademark for a generic term like "wine," "cotton," or "grain." As Judge Friendly explained and as the Lanham Act confirmed, a generic term is never entitled to trademark protection no matter how much money and effort the user has poured into promoting the sale of its merchandise and what success it has achieved in securing public identification. In other words, secondary meaning or acquired distinctiveness is simply irrelevant to generic terms. That principle controls here. It is undisputed that "booking" is generic for the hotel reservation services Respondent provides. Respondent thus could not federally register "Booking." Nor could Respondent register "Booking Company" or "Booking Inc." In Goodyear, this Court held that the mere addition of an entity designation like "Company" or "Inc." to an unprotectable term does not create a protectable mark. That is because those terms indicate only that parties have formed an association or partnership to deal in the relevant goods. By prohibiting a first adopter from obtaining a trademark in a phrase like "Booking Inc.," Goodyear ensured that no party can monopolize a generic term. The same result should apply to Booking.com. The addition of ".com" is the on-line equivalent of "Company" or "Inc." It conveys only that Respondent provides its services via a commercial website on the Internet. There is no sound reason for Respondent to be able to federally register "Booking.com" as a trademark when it couldn't register "Booking, Inc." Registration would effectively give Respondent a monopoly on the words "Booking.com" and would interfere with competitors' ability to use similar domain names. That's particularly problematic because it's how the Internet works. Only one entity can obtain the contractual rights to a domain name at a time. So Respondent already enjoys significant competitive advantages that brick-and-mortar equivalents like "Booking Inc." would lack. That same feature of the Internet also means that if Respondent's survey evidence is enough to obtain federal trademark registration, that nearly every generic.com business can do the same. Because domain names are one of a kind, a significant portion of the public will always understand a generic ".com" term to refer to a specific business, even if it is not familiar with the particular business at issue --

[0:02:31.900] CHIEF JUSTICE ROBERTS: Counsel --

[0:02:32.096] MS. ROSS: -- thus resulting in --

[0:02:32.684] CHIEF JUSTICE ROBERTS: -- counsel, you mentioned the Goodyear case, but you did not quote the language from the trademark statute that is at issue here. That language says that the primary significance of the mark to the public shall be the test for determining whether the mark has become generic. Now the Goodyear case had a different test, an absolute rule. And it seems to me that, in trying to decide what Congress had in mind, it makes more sense to follow the language that Congress chose in the statute rather

## Opinion announcement

No opinion announcement recording found on https://www.oyez.org/cases/2019/19-46. Nothing was transcribed.
