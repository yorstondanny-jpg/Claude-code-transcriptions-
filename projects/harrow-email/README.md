# harrow-email: Supreme Court No. 23-21

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2023/23-21
- Audio: https://www.supremecourt.gov/media/audio/mp3files/23-21.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2023/23-21_7m4e.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 14 min on 4 CPU cores
- Audio length: 0:50:39.672 (3039.672 s)
- `audio/argument.mp3`: mono, 64 kbps, 24.3 MB
- Official words: 3185 (plus 3 `(Laughter.)` markers), in 79 speaker turns
- ASR words: 3195
- Official words matched to an ASR word: 3042 of 3185 (**95.51%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 95.51% (threshold 85%).

95 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
to that sound, at least 0.2 s from its start. This trimmed 2 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 23-21 2023 harrow-email --model medium.en --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-43.3 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:15:22.280 | 922.280 | under speech | 0.10 | 0.00 | - | - | for him. Oh, I don't fault -- I don't fault your client. No, no. Yes. I'm -- I'm -- I -- I'm just wondering why the government's making us do this. I don't know. |
| 2 | 0:15:31.380 | 931.380 | medium | 1.02 | 0.90 | 29.9 | 36.2 | to be here today is an honor for me and an honor for him, and so -- but -- but having said -- having said that -- It's an honor for all of us. |
| 3 | 0:25:02.940 | 1502.940 | under speech | 0.28 | 0.15 | 21.6 | 24.5 | after that, and there was an obligation -- -- it wasn't Mr. Harrow's fault by any stretch. He did have an obligation to keep his email address updated, but, certainly, the delay -- |

## Petitioner's opening, first 3 minutes

Everything said from 0:11:30.560 to 0:14:30.560, official wording, with each turn's start time. Interruptions from the bench are included.

[0:11:30.560] JUSTICE JACKSON: if we said you're right, it's not jurisdictional and sent it back, would the Federal Circuit be bound to say: Well, it's mandatory anyway, and your client doesn't get any relief?

[0:11:40.720] MR. DAVIS: Oh, thank you, Your Honor. So two -- two -- two -- so three -- three pieces, I would say. One, I -- I believe it is -- those two are bound up. I don't think the Federal Circuit had occasion to decide what would happen with equitable tolling if the -- if the filing deadline were non-jurisdictional because the --

[0:11:56.460] JUSTICE JACKSON: I see.

[0:11:56.460] MR. DAVIS: -- equitable tolling issue is subsumed within the determination that the filing deadline is jurisdictional.

[0:12:01.400] JUSTICE JACKSON: I see.

[0:12:02.580] MR. DAVIS: Having said that, there is the issue of forfeiture, so our client still might get relief. And then there's also the issue of whether the government on remand might or might not choose to pursue this issue and might allow Mr. Harrow, who has proceeded for 11 years seeking $3,000 of compensation and interest, to just get his day in court in the Federal Circuit on the merits.

[0:12:27.320] JUSTICE GORSUCH: It -- it is extraordinary, the lengths to which this case has gone, seven years waiting and then the email and all that, but I -- I just have a question on background. Both sides agree that we have a clear statement rule with respect to whether a statute's jurisdictional or a mandatory claims processing rule. I'm just curious what -- what you think the justification for that clear statement rule is, what you're understanding of its background?

[0:12:51.980] MR. DAVIS: Sure. I think there's a -- a couple of justifications as I understand it. One is that in the first instance, courts have at times used the word "jurisdiction" loosely when -- with implications that Congress probably never intended, and so it's a -- it's a rule of fidelity to congressional intent in that sense. I think there is a second justification that has now arisen which explains in part why lower court decisions are not enough, which is having this Court at least since 2006 having articulated the clear statement rule, Congress should be presumed to -- to legislate with that background in mind. And so it's sort of double fidelity to congressional intent.

[0:13:33.580] JUSTICE GORSUCH: Yeah, it's a little awkward, though, isn't it, because, I mean, you could say: Well, they -- there have been a lot of drive-by jurisdictional rulings, don't -- don't do that anymore, stop and -- and just faithfully interpret statutes. But this Court's gone further and -- and said clear statement rule.

[0:13:50.820] MR. DAVIS: Yes, Your Honor. I -- I actually -- I think either suffices in this instance because I do think the "pursuant to" language isn't strong enough, the explicit language of 7703(b)(1)(A) isn't -- isn't strong enough to infer congressional intent and the like. And -- and -- and so -- and Lindahl really is -- was a drive-by jurisdictional statement. I do agree that the articulation has been stronger than that or the rule has been stronger than that. And I think I would hope that that makes this a relatively easy case, but -- so there is a fork in the road, but I would say either path leads --

[0:14:26.620] JUSTICE GORSUCH: Well, what is your understanding as to why the government has resisted your client's case so --

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - May 16, 2024.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2023/23-21
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2023/23-21/23-21_20240516-opinion.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 4.8 MB)
- Length: 0:03:59.640 (239.640 s)
- Words: 607, transcribed by faster-whisper `medium.en` with the same settings as the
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
- Cross-check: Oyez's unofficial transcript agrees with 590 of Whisper's 607 words (97.2%; Oyez has 597).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| CHIEF JUSTICE ROBERTS | 0:00:00.000 | 0:00:06.580 | 18 |
| JUSTICE KAGAN | 0:00:07.560 | 0:03:58.540 | 584 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] CHIEF JUSTICE ROBERTS: Justice Kagan has the opinion of the court this morning in case 2321 Harrow versus Department of Defense.

[0:00:07.560] JUSTICE KAGAN: This case began when the Department of Defense furloughed a longtime employee named Stuart Harrow for six days. Harrow challenged the furlough before the Merit Systems Protection Board, an agency that exists to resolve federal employment disputes. For various reasons it took the board over five years to issue a decision, but at long last the board denied Harrow's claim. It said the furlough was regrettable but not unlawful. Under federal law Harrow could appeal that decision to the Court of Appeals for the Federal Circuit, but there's a time limit for seeking appellate review. Harrow was supposed to have filed a notice of appeal within 60 days of the board's decision. He didn't. He missed the deadline by a couple of months, but he told the court that he had a pretty good excuse. During the more than five years he waited for a board decision, his work email address changed and eventually his old address stopped forwarding to his new one. So when the board sent notice of its decision to the email address it had on file, which was the old one, Harrow never got the message. He learned about the decision only after the 60-day deadline had come and gone from a search he did of the board's website. The question in this case is how strict is that 60-day deadline? Is it a hard and fast rule or can a court excuse the rule for good reasons? The Federal Circuit thought it couldn't excuse the rule for any reason, no matter how good. The rule the court said was jurisdictional. That means a violation of the rule deprives a court of all power to hear a case. Today we reject that view. Hundreds of rules governing the litigation process are written in absolute terms. They say things like, a person shall file in this court, shall file by the state, shall file these particular documents. But those rules are usually not as strict as they seem. When Congress enacts them it does so against a long-standing principle that a court may excuse non-compliance for equitable reasons. So we generally treat even mandatory sounding requirements as allowing equitable exceptions. That is almost always true for time limits. It's true that some rules which we label jurisdictional cannot be forgiven because they deprive a court of all power to hear a case. But we won't treat a court as jurisdictional unless Congress makes quite clear that it is. For that to happen Congress has to speak in terms of a court's jurisdiction

### Words Whisper invented

None found.

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:02:10.780 | the state, | this date, |
| 0:03:08.500 | excuse me, within a set | (nothing) |
