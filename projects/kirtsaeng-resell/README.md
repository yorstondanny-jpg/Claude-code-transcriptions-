# kirtsaeng-resell: Supreme Court No. 11-697

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2012/11-697
- Audio: https://www.supremecourt.gov/media/audio/mp3files/11-697.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2012/11-697.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 32 min on 4 CPU cores
- Audio length: 1:00:42.776 (3642.776 s)
- `audio/argument.mp3`: mono, 64 kbps, 29.1 MB
- Official words: 8933 (plus 0 `(Laughter.)` markers), in 188 speaker turns
- ASR words: 8867
- Official words matched to an ASR word: 8486 of 8933 (**95.00%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 95.00% (threshold 85%).

240 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 7 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 22 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 11-697 2012 kirtsaeng-resell --model medium.en --opinion

## Petitioner's opening, first 3 minutes

Everything said from 0:00:11.640 to 0:03:11.640, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:11.640] MR. ROSENKRANZ: Thank you, Mr. Chief Justice, and may it please the Court: This case presents a stark choice between two plausible definitions of the phrase, "lawfully made under this title." Our definition is the more consistent with the English language, and is the only definition that does not do mischief with the same use of that phrase each time it's repeated. Ours is the only one consistent with a 400-year common law history, and 65-year-old right that was in the statute through 1976, and consistent with the principle that Congress doesn't abolish those things without being clear. Ours gives the copyright owners much of what they asked for when they were seeking an importation provision, just not everything; whereas, Wiley's grants them rights far beyond anything that anyone could have imagined asking for back then. Ours --

[0:01:10.840] JUSTICE GINSBURG: But your reading -- your reading is essentially, once a copy is sold anywhere, the copyright owner loses control of distribution everywhere. That is essentially your argument.

[0:01:28.520] MR. ROSENKRANZ: That is correct, Your Honor. And to put a finer point on it, ours is that "lawfully made under this title" means made wherever, in a way that satisfies U.S. copyright standards, made in accordance with --

[0:01:43.060] JUSTICE GINSBURG: So -- but -- so this notion of sold anywhere, end of distribution rights everywhere, that has been called, I think, the universal exhaustion principle.

[0:02:02.680] MR. ROSENKRANZ: International exhaustion. Yes, Your Honor.

[0:02:04.180] JUSTICE GINSBURG: And we are told that no country has adopted that international exhaustion regime, that most countries adhere to the national exhaustion regime, which nobody is contesting here. That is, if it's manufactured in the United States and sold in the United States, that copy belongs to the person who purchased it, end of case. But if the exhaustion doctrine applies only nationally, then your argument is asking for something that runs against the regime that is accepted in most places.

[0:02:49.320] MR. ROSENKRANZ: Your Honor, I have a few answers to that. The first is it is not true that no country adopts national exhaustion. Congress adopted national exhaustion in sections 905 and 906 6 years after the statute was passed, as to microchips. But second, Wiley is making the point that there is now a norm. They say most States --

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - March 19, 2013.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2012/11-697
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2012/11-697/20130319o_11-697.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 2.0 MB)
- Length: 0:08:04.154 (484.154 s)
- Words: 1119, transcribed by faster-whisper `medium.en` with the same settings as the
  argument. **There is no official transcript, so the wording is Whisper's.** The only check
  is against Oyez's unofficial transcript (below). Expect the odd misheard word, especially
  names and citations.
- Speakers: from the turn boundaries in Oyez's own transcript (2 turns), each
  boundary moved to the longest pause within 1.5 s of it that follows the end of a sentence
  (or the longest pause, if none does). Oyez's wording is not
  used, except where noted below.
- Word times: Whisper's, with the same stretched-word trimming as the argument (0
  trimmed, 0 re-transcribed).
- Skipped speech: none (no gap of 5 s or more with speech in it).
- Checks: 0 words out of time order; words longer than 3 s: none.
- Cross-check: Oyez's unofficial transcript agrees with 1058 of Whisper's 1119 words (94.5%; Oyez has 1116).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| CHIEF JUSTICE ROBERTS | 0:00:00.000 | 0:00:03.500 | 13 |
| JUSTICE BREYER | 0:00:04.600 | 0:08:01.820 | 1100 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] CHIEF JUSTICE ROBERTS: Justice Breyer has the opinion of the Court in two cases this morning.

[0:00:04.600] JUSTICE BREYER: Breyer. The first case is Kirtsaeng v. John Wiley, and the Respondent is John Wiley and Sons as a publisher of textbooks. It holds a copyright on certain textbooks that it publishes in the United States, but it's granted an Asian subsidiary the right to publish the same textbooks abroad. The Petitioner, Soupap Kirtsaeng, is a Thai national who was studying on a scholarship in the United States. He discovered that the Asian edition of his textbooks that Wiley had licensed was cheaper, and he had his friends in relations buy copies of that edition in Thailand, send them to him in the United States, and he resold them at a profit. Because of a copyright law provision called the first sale doctrine, if Kirtsaeng or anyone else had bought copies made in the United States, after he bought them, he would be free to resell them. The first sale doctrine provides that if you buy a first sale once the book is sold, that exhausts the copyright and the buyer is pretty much free, you or anybody else, to do what he wants with a copy that he's bought. But does that doctrine, which is in section 109 of the Copyright Act, does that doctrine apply when the copy was made not in the United States, but it was made abroad? That legal question is difficult. We held in a case called Quality King that the first sale doctrine is a defense in a copyright infringement suit that involved the importation of a book from abroad. And we further said it wasn't relevant whether the first sale took place domestically or abroad, but Quality King was a case where the copyrighted items were made in the United States, and they were sent abroad and somebody was trying to bring them back. But here the copies were made abroad. And that fact is important because section 109 of the copyright doctrine says that the first sale doctrine applies to copies, quote, lawfully made under this title, end quote. So what do those five words, lawfully made under this title, what do those five words mean? Should we interpret them geographically, holding that they apply, and thus the first sale doctrine applies, only to copies that have been made in the United States? That is what Wiley and the Solicitor General roughly argue. Or should we interpret the words nongeographically as applying to copies, whether made here or abroad, that have been made in accordance with the

### Words Whisper invented

None found.

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:04.600 | Breyer. | (nothing) |
| 0:00:26.800 | Soupap | Supap |
| 0:00:29.520 | was | is |
| 0:01:08.520 | sale | -- the first -- if you a first-sale, |
| 0:01:19.200 | a | the |
| 0:01:25.840 | the | a |
| 0:02:16.180 | (nothing) | first law -- says that |
| 0:02:24.860 | end quote. | (nothing) |
| 0:02:29.440 | (nothing) | in |
| 0:02:38.520 | thus | does |
| 0:02:57.580 | that | but |
| 0:03:03.060 | Kurtzang | Kirtsaeng |
| 0:03:07.220 | Kurtzang's | Kirtsaeng's |
| 0:03:23.900 | Kurtzang's | Kirtsaeng's |
| 0:03:34.020 | distinguish | distinguished, |
| 0:04:59.660 | Cook | Coke |
| 0:05:00.960 | Lyttelton | Littleton |
| 0:05:22.140 | moveable | movable |
| 0:05:26.720 | in Bobbs | involves |
| 0:05:38.760 | Fourth, | Forth, |
| 0:05:42.340 | threatens | threatened |
| 0:06:08.960 | a | the |
| 0:06:18.960 | designs | design |
| 0:06:23.500 | face | faced |
| 0:06:36.060 | artists | artist |
| 0:06:46.760 | copyrighted | copyright and |
| 0:06:56.860 | there does | they're just |
| 0:07:27.440 | others | other |
| 0:07:31.080 | Kertzang | Kirtsaeng |
| 0:07:39.320 | a | the |
| 0:07:45.420 | have | (nothing) |
| 0:07:51.480 | a | the |
