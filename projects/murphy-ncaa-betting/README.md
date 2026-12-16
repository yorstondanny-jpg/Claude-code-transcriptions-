# murphy-ncaa-betting: Supreme Court No. 16-476

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2017/16-476
- Audio: https://www.supremecourt.gov/media/audio/mp3files/16-476.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2017/16-476_6h78.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 17 min on 4 CPU cores
- Audio length: 1:03:38.016 (3818.016 s)
- `audio/argument.mp3`: mono, 64 kbps, 30.5 MB
- Official words: 4656 (plus 2 `(Laughter.)` markers), in 95 speaker turns
- ASR words: 4572
- Official words matched to an ASR word: 4422 of 4656 (**94.97%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.97% (threshold 85%).

104 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 3 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 4 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 16-476 2017 murphy-ncaa-betting --model medium.en --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-48.4 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:41:45.932 | 2505.932 | small | 0.46 | 0.00 | 5.5 | 9.5 | "state-sponsored" there. "State-sponsored" means legislation, and therefore, there is no interstate policy other than the interstate policy of telling the states what to do. Can I amend my answer? Yes. |
| 2 | 0:57:31.112 | 3451.112 | small | 0.52 | 0.20 | 24.6 | 32.7 | Mr. Olson. Thank you, Your Honor. May it please the Court: If I've got your argument right just now, just say yes. Otherwise forget it. You had it right before. |

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - May 14, 2018.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2017/16-476
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2017/16-476/16-476_20180514-opinion.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 0.9 MB)
- Length: 0:03:32.036 (212.036 s)
- Words: 448, transcribed by faster-whisper `medium.en` with the same settings as the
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
- Cross-check: Oyez's unofficial transcript agrees with 436 of Whisper's 448 words (97.3%; Oyez has 445).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| CHIEF JUSTICE ROBERTS | 0:00:00.000 | 0:00:09.000 | 19 |
| JUSTICE ALITO | 0:00:09.980 | 0:03:30.660 | 426 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] CHIEF JUSTICE ROBERTS: In Case number 16476, Murphy v. NCAA, and the consolidated case, Justice Alito has the opinion of the Court.

[0:00:09.980] JUSTICE ALITO: Alito, these cases concern the constitutionality of provisions of the Federal law called the Professional and Amateur Sports Protection Act, or PASPA. Among other things, PASPA makes it unlawful for a State to authorize sports gambling schemes. In 2014, the New Jersey legislature enacted a law that had the effect of authorizing sports gambling at casinos in Atlantic City and at horse racing tracks. The major professional sports leagues and the NCAA filed suit to enjoin the implementation of this law, arguing that it violates PASPA. Defending the law, New Jersey argued that the PASPA provision prohibiting State authorization of sports gambling is unconstitutional under this Court's anti-commandeering doctrine. The United States Court of Appeals for the Third Circuit rejected New Jersey's argument, and we now reverse. Although the term anti-commandeering sounds arcane, the anti-commandeering doctrine actually simply recognizes a fundamental feature of our Constitution's design. Under the Constitution, Congress has granted certain enumerated powers. They are considerable, but they are not unlimited. And conspicuously, absent from the list of powers granted to Congress is the authority to compel State legislature either to enact or to refrain from enacting legislation. In exercising the powers given to it by the Constitution, Congress may directly regulate the activities of private parties, and when the Federal regulation of private conduct conflicts with State law, Federal law preempts State law under the Supremacy Clause. But Congress lacks the authority to issue orders directly to a State legislature, and that is precisely what PASPA does in prohibiting a State from authorizing sports gambling. This provision does not regulate private conduct, but instead purports to regulate State legislatures. The Constitution does not give the Federal government that power. We therefore hold that the PASPA provision outlawing State authorization of sports gambling is unconstitutional. We reach a similar conclusion with respect to a provision prohibiting State licensing of sports gambling schemes. In light of our conclusion that these provisions exceed Congress's authority, we have considered whether the remaining provisions of PASPA can be severed or whether they, too, must fall. PASPA sets out an integrated scheme with the prohibition of State authorization

### Words Whisper invented

None found.

Where Whisper's words differed from Oyez's and the re-run agreed with Oyez, the re-run's words and times replace the first pass:

- 0:00:00.640: "No. 16 -476," became "number 16476,"

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:09.980 | Alito, | (nothing) |
| 0:01:20.140 | a | the |
| 0:01:25.440 | has | is |
| 0:01:38.620 | (nothing) | a |
| 0:01:58.220 | preempts | preempt |
| 0:02:46.640 | Congress's | Congress' |
| 0:03:25.280 | Breyer | Breye |
