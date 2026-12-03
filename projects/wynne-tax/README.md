# wynne-tax: Supreme Court No. 13-485

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2014/13-485
- Audio: https://www.supremecourt.gov/media/audio/mp3files/13-485.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2014/13-485_o758.pdf

## Numbers

- ASR model: faster-whisper `small.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 15 min on 4 CPU cores
- Audio length: 0:55:22.906 (3322.906 s)
- `audio/argument.mp3`: mono, 64 kbps, 26.6 MB
- Official words: 9726 (plus 5 `(Laughter.)` markers), in 179 speaker turns
- ASR words: 9654
- Official words matched to an ASR word: 9216 of 9726 (**94.76%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.76% (threshold 85%).

169 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 4 times. ASR words with no official counterpart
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
fit between the untouched neighbours and bring the word under 3 s. This fixed 3
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 13-485 2014 wynne-tax --model small.en --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-40.7 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:01:11.260 | 71.260 | under speech | 0.00 | 0.00 | - | - | that income merely because it was earned within that State's borders. Right, you're relying on the principle that life is not fair, right? Life is not fair. Maryland taxes are. |
| 2 | 0:04:32.200 | 272.200 | medium | 1.04 | 0.90 | 22.7 | 28.7 | be approximately 900. Okay? Now, is that constitutional or not? It is, Your Honor. Okay. That's what I thought. Then your answer -- Move -- move to Hawaii is what you're saying. |
| 3 | 0:23:22.300 | 1402.300 | small | 0.50 | 0.15 | 15.7 | 20.8 | I don't know who's at fault. Switzerland has a tax on milk from cows that are pastured at less than 5,000 feet. It's Belgium's fault. They don't have any mountains. |
| 4 | 0:28:07.200 | 1687.200 | big | 1.42 | 1.25 | 25.8 | 31.0 | some treaties about this, I believe, but I don't think there's any overarching principle of international law -- In and of itself, it wouldn't violate the negative foreign commerce clause, right? |
| 5 | 0:44:55.320 | 2695.320 | big | 2.62 | 2.05 | 25.7 | 30.6 | gap. That would impose the difference only on, you know, higher income citizens and it would not double tax anyone. The thing that Maryland -- Why should that give me comfort? |

## Petitioner's opening, first 3 minutes

Everything said from 0:00:12.340 to 0:03:12.340, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:12.340] MR. BROCKMAN: Mr. Chief Justice, and may it please the Court: A State's broad power to impose a personal net income tax on its own residents is grounded in the special benefits that a State affords to its own residents particularly because they are residents. That is, things like public schools, social services programs, medical assistance services, and of course the right to vote in the process that determines both the level of those benefits and the level of taxes that are paid in return for them. There is no reason that a State should have to subordinate this power, this taxing power, just because another State, exercising an equally legitimate taxing power, but on a very distinct ground, is taxing a portion of that income merely because it was earned within that State's borders.

[0:01:01.440] JUSTICE SCALIA: Right, you're relying on the principle that life is not fair, right?

[0:01:07.060] MR. BROCKMAN: Life is not fair. Maryland taxes are. (Laughter.)

[0:01:11.260] MR. BROCKMAN: Because all residents are treated the same. They are taxed on their entire income regardless of where it is earned.

[0:01:23.400] CHIEF JUSTICE ROBERTS: Well, but as -- as your friends on the other side point out in their example at pages 22 to 23 of their brief, if you do the internal consistency test, it ends up not being equal. What it ends up is imposing a special tax -- they even call it special, right, the special nonresident's tax -- on those who live in one State and work in the other, that people who live in the State and work in the State do not have to pay. That doesn't sound -- that sounds unequal, whether fair or not.

[0:01:52.920] MR. BROCKMAN: Your Honor, let me try and explain why I -- why I disagree that it's unfair. The special nonresident tax and the county tax both apply, one to residents, one to nonresidents. One has been upheld, the special nonresident tax, as a complimentary tax to the other. But we can abstract from all of that because our position as a constitutional matter is that Maryland is not required to provide a credit at all. So, it would be just as accurate to do the math this way. The special nonresident tax accounts for 6/10ths of 1 percent of total personal income tax collections, both resident and nonresident, combined State and local. If we've said instead there's only one tax, it's a State income tax, and you may take a credit up to the lesser of what you paid the other State or 99.4 percent of what you would have paid to Maryland, whichever is lesser, we would have the same result.

[0:02:51.460] CHIEF JUSTICE ROBERTS: But that's the case now. If we uphold the situation where you charge a special nonresident tax in a way that is a special tax on people who live in one State and work in the other, then you're free to raise that to whatever amount you want. The fact that it's a smaller amount now doesn't -- if we say it's okay, then you're free to raise it.

[0:03:10.180] MR. BROCKMAN: Well, I don't think we are, Your Honor. It's been upheld

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - May 18, 2015.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2014/13-485
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2014/13-485/13-485_20150518-opinion.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 0.9 MB)
- Length: 0:03:45.489 (225.489 s)
- Words: 567, transcribed by faster-whisper `small.en` with the same settings as the
  argument. **There is no official transcript, so the wording is Whisper's.** The only check
  is against Oyez's unofficial transcript (below). Expect the odd misheard word, especially
  names and citations.
- Speakers: from the turn boundaries in Oyez's own transcript (2 turns), each
  boundary moved to the longest pause within 1.5 s of it that follows the end of a sentence
  (or the longest pause, if none does). Oyez's wording is not
  used, except where noted below.
- Word times: Whisper's, with the same stretched-word trimming as the argument (1
  trimmed, 0 re-transcribed).
- Skipped speech: none (no gap of 5 s or more with speech in it).
- Checks: 0 words out of time order; words longer than 3 s: none.
- Cross-check: Oyez's unofficial transcript agrees with 548 of Whisper's 567 words (96.6%; Oyez has 563).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| CHIEF JUSTICE ROBERTS | 0:00:00.000 | 0:00:03.380 | 13 |
| JUSTICE ALITO | 0:00:05.260 | 0:03:44.600 | 553 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] CHIEF JUSTICE ROBERTS: Justice Alito has the opinion of the Court this morning in two cases.

[0:00:05.260] JUSTICE ALITO: Alito, the first is a controller of the Treasury of Maryland v. Wynn. Like most states, Maryland taxes the income that its residents earn both within the State and outside the State, as well as income that non-residents earn from sources within Maryland. But unlike most other states, Maryland does not offer its residents a full credit against the income taxes that they pay to other States. Respondents Brian and Karen Wynn challenged this unusual feature of Maryland's personal income tax scheme on the ground that it violates the dormant commerce clause. The Wynn's earned income in several States other than Maryland, and they paid tax on that income to the States in which it was earned. Maryland declined to give the Wynn's a full credit for the taxes that they paid to these other States. As a result, a portion of their income was taxed twice. The Wynn's challenged this feature of Maryland law in the Maryland courts, and the Court of Appeals of Maryland, the State's highest court, agreed with them that Maryland's income tax scheme violates the commerce clause because it taxes interstate commerce at a higher rate than interstate commerce. We agree with the Court of Appeals of Maryland, and we therefore affirm its judgment. The decision in this case is dictated in large part by three earlier decisions in which we invalidate it State tax schemes very similar to Maryland's scheme in this case. Those three decisions govern even though they involved a tax on gross receipts rather than net income. Our previous decisions have already rejected the formal distinction between these two types of taxes. And these three decisions govern even though they involve the tax on corporations rather than individuals. There's no reason why the commerce clause should treat individuals less favorably than corporations, nor does the right of individuals to vote in political elections justify disparate treatment of corporate and personal income. Maryland argues that its tax scheme is constitutional because the State has the jurisdictional power to impose the tax. We do not dispute that Maryland has the power under the Due Process Clause to impose the tax, but the fact that a tax survives scrutiny under the Due Process Clause says nothing about whether it violates the commerce clause. Maryland's tax scheme fails the internal consistency test, which is a central part of our dormant commerce clause jurisprudence about State taxes. This tax looks to the structure of a tax and asks whether its identical application by every State would place interstate commerce at a disadvantage as compared with intrastate commerce. Maryland's tax scheme has that effect. If every

### Words Whisper invented

None found.

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:05.260 | Alito, | (nothing) |
| 0:00:05.900 | a controller | Comptroller |
| 0:00:09.580 | Wynn. | Wynne. |
| 0:00:16.620 | (nothing) | of |
| 0:00:33.680 | Wynn | Wynne |
| 0:00:43.120 | Wynn's | Wynnes |
| 0:00:47.000 | paid | pay |
| 0:00:52.500 | Wynn's | Wynnes |
| 0:00:54.740 | paid | pay |
| 0:01:01.200 | Wynn's | Wynnes |
| 0:01:03.820 | the | (nothing) |
| 0:01:16.720 | interstate | intrastate |
| 0:01:28.840 | invalidate it | invalidated |
| 0:01:37.100 | govern | governed |
| 0:01:52.900 | involve | involved |
| 0:02:45.940 | a | the |
