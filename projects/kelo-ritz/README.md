# kelo-ritz: Supreme Court No. 04-108

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: none on supremecourt.gov for this term
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2004/04-108/20050222a_04-108.delivery.mp3
  **Not from supremecourt.gov:** the Court's own site has no audio for this argument (its audio pages start with the October 2010 term), so this is Oyez's copy of the Court's recording. The transcript is the Court's own.
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2004/04-108.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 14 min on 4 CPU cores
- Audio length: 0:59:40.369 (3580.369 s)
- `audio/argument.mp3`: mono, 64 kbps, 28.7 MB
- Official words: 2623 (plus 0 `(Laughter.)` markers), in 74 speaker turns
- ASR words: 2618
- Official words matched to an ASR word: 2453 of 2623 (**93.52%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 93.52% (threshold 85%).

69 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 0 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 5 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 04-108 2004 kelo-ritz --model medium.en --pdf-url https://www.supremecourt.gov/oral_arguments/argument_transcripts/2004/04-108.pdf --mp3-url https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2004/04-108/20050222a_04-108.delivery.mp3

## Petitioner's opening, first 3 minutes

Everything said from 0:25:30.949 to 0:28:30.949, official wording, with each turn's start time. Interruptions from the bench are included.

[0:25:30.949] JUSTICE SOUTER: make this a quick question. Why do you think it is necessary, given your position, why do you think it's necessary to adopt the test you've just articulated as distinct simply from a good faith requirement. So that if somebody objected and offered to prove bad faith, that would be in effect a defense for the taking?

[0:25:53.969] MR. BULLOCK: Your Honor, because that does not really provide any protection to property owners. The intent to benefit a private party, and the intent to benefit the public are really one and the same in these types of condemnations. And we believe it is imperative at a minimum because the condemnations are dependent upon private parties even being successful that there has to be reasonable foreseeable uses. And also, if this Court so chooses, minimum standards in place to ensure that those benefits actually go to the public. I would like to reserve the remainder of my time.

[0:26:26.249] JUSTICE O'CONNOR: Very well. Mr. Horton.

[0:26:39.649] MR. HORTON: Justice O'Connor, and may it please the Court: The principal purpose of the takings clause is to provide for just compensation. Now, I want to very briefly state two reasons why you do not want to make a -

[0:26:53.049] JUSTICE O'CONNOR: Well, but it has to be for a valid public use.

[0:26:55.809] MR. HORTON: Yes, it does, Your Honor.

[0:26:56.629] JUSTICE O'CONNOR: Okay.

[0:26:57.329] MR. HORTON: I completely agree with that, but if the primary purpose of the takings clause is not to regulate legislative determinations of that, but it seems to me that what the opposition is asking for is two tests. One for Berman and Midkiff and National Railroad, and another test for Kelo. There is no principle basis for a court to make what is really a value judgment about whether a long-term plan to revive an economically depressed city is a public use of a higher or lower rank constitutionally -

[0:27:34.489] JUSTICE BREYER: But he doesn't -- he doesn't, his second test does not adopt that. The second test which he was arguing at the end is just that there has to be a reasonable assurance that the public use, and it could include all those things, will in fact take place.

[0:27:47.789] MR. HORTON: Yes, Justice Breyer. And I noted his remark because that's actually in concession because that's the test the Connecticut Supreme Court imposed. And they have -

[0:27:55.989] JUSTICE BREYER: That may be, but what do you think of that test?

[0:27:57.869] MR. HORTON: I don't, I don't agree. I don't think it's necessary to do that, because if you have that test, you have to say, well, what do I do about, about other areas than this. Berman is an excellent example of that, because as Justice Ginsburg said, Mr. Berman's property was not blighted. You needed to take Mr. Berman's property in order for the economic development that was going to occur later on. And the question is, was it reasonably assured that the economic development -- in fact, some of the other side's amicus briefs say that that worked out terribly down
