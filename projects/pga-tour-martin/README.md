# pga-tour-martin: Supreme Court No. 00-24

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: none on supremecourt.gov for this term
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2000/00-24/20010117a_00-24.delivery.mp3
  **Not from supremecourt.gov:** the Court's own site has no audio for this argument (its audio pages start with the October 2010 term), so this is Oyez's copy of the Court's recording. The transcript is the Court's own.
- Official transcript: https://www.supremecourt.gov/pdfs/transcripts/2000/00-24.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 29 min on 4 CPU cores
- Audio length: 1:00:44.421 (3644.421 s)
- `audio/argument.mp3`: mono, 64 kbps, 29.2 MB
- Official words: 7763 (plus 6 `(Laughter.)` markers), in 196 speaker turns
- ASR words: 7639
- Official words matched to an ASR word: 7316 of 7763 (**94.24%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.24% (threshold 85%).

227 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 2 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 10 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 2
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 00-24 2000 pga-tour-martin --model medium.en --pdf-url https://www.supremecourt.gov/pdfs/transcripts/2000/00-24.pdf --mp3-url https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2000/00-24/20010117a_00-24.delivery.mp3 --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-51.8 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:05:55.140 | 355.140 | medium | 1.00 | 0.65 | 21.7 | 29.7 | say we will give anybody who wants to come in and compete for a place on our team a spot. They are not going to invite me to try out. |
| 2 | 0:33:10.740 | 1990.740 | big | 2.04 | 1.55 | 25.3 | 29.3 | in that circumstance. Well, what would be your example of a superficial disability? Ingrown toenail, Your Honor. Well, I think if you have an ingrown toenail, it doesn't seem superficial. |
| 3 | 0:33:18.460 | 1998.460 | big | 2.50 | 2.35 | 24.8 | 33.0 | Honor. Well, I think if you have an ingrown toenail, it doesn't seem superficial. I agree with that, but, but the Act, the Act -- I think it's quite internal, actually. |
| 4 | 0:37:18.640 | 2238.640 | big | 2.02 | 1.65 | 28.2 | 34.2 | the game. There is no rule in the rules of golf -- I know. But you realize I'm not the one who will know that. I'm not very good at golf. |
| 5 | 0:40:13.810 | 2413.810 | under speech | 0.00 | 0.00 | - | - | lest we seem as ignorant of the rules of baseball as we may well be of the rules of golf, and the former would be a much greater sin, I -- |
| 6 | 0:40:57.230 | 2457.230 | big | 2.38 | 1.70 | 21.3 | 30.3 | base runner, it was okay. We don't have to resolve that here. I saw his -- But I just want to be on the record that we're aware of that problem. |

## Petitioner's opening, first 3 minutes

Everything said from 0:00:14.320 to 0:03:14.320, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:14.320] MR. FARR: Mr. Chief Justice and may it please the Court: The Ninth Circuit in our view made two critical mistakes in applying the Disabilities Act to this type of claim by a professional athlete. First it failed to recognize that Title 3 of the act, the public accommodations provision, apply only to claims by persons seeking to obtain inputs of a place of public accommodation, that is seeking to enjoy its goods or services, not to claims by persons seeking to supply inputs as employees or independent contractors. Second, the Ninth Circuit never took account of just what a top-level professional sport really is, nothing more or less than a competition that tests excellence in performing what its rules require. Any attempt to adjust the rules to compensate for an individual player's physical condition fundamentally alters the nature of that competition. Now in turning to the first issue, our position is simply this. That Title 3 of the act would not apply if Respondent were playing in tour events as an employee of the Tour, and the results should be no different just because he is playing in the events --

[0:01:33.800] QUESTION: Mr. Farr, the language of Part 3 of the act literally could cover the player. It says, it refers to any individual, and it refers to any kind of advantage or privilege on a golf course. So you have to construe it some way, it seems to me, to avoid that language.

[0:02:06.360] MR. FARR: That's correct, Justice O'Connor. I mean, the argument --

[0:02:08.840] QUESTION: To reach your conclusion.

[0:02:08.840] MR. FARR: That's correct. The argument made by Respondent is essentially that Title 3 covers any person who is present at a place of public accommodation, whatever he or she is doing there, whether they are a customer, an employee or an independent contractor. I think that's wrong for several reasons. First of all, just looking at the specific language that you point to, the notion of full and equal enjoyment of goods and services, it seems to me, is quite different from the notion of being allowed to provide the goods and services.

[0:02:43.660] QUESTION: Well, Mr. Farr, you keep talking about goods and services, but the statute is not limited to goods and services, as Justice O'Connor's question indicated. It covers the enjoyment of, among other things, privileges, and I, it seems to me the straightforward argument is that the person who is making a claim here is somebody who says, like any other member of the public, I paid my $3,000 and I got my two references and I want to enjoy the privilege of competing

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - May 29, 2001.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2000/00-24
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2000/00-24/20010529o_00-24.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 1.8 MB)
- Length: 0:07:16.454 (436.454 s)
- Words: 1112, transcribed by faster-whisper `medium.en` with the same settings as the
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
- Cross-check: Oyez's unofficial transcript agrees with 1051 of Whisper's 1112 words (94.5%; Oyez has 1095).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| UNKNOWN | 0:00:00.000 | 0:00:06.840 | 19 |
| JUSTICE STEVENS | 0:00:08.580 | 0:07:15.080 | 1086 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] UNKNOWN: The opinion of the Court in No. 0024, PGA Tour, Inc. v. Martin, will be announced by Justice Stevens.

[0:00:08.580] JUSTICE STEVENS: This case comes to us from the United States Court of Appeals for the Ninth Circuit. It raises two questions concerning the application of the Americans with Disabilities Act of 1990 to a gifted athlete. First, whether the act protects access to professional golf tournaments by a qualified entrant with a disability. And second, whether a disabled contestant may be denied the use of a golf cart because it would, quote, fundamentally alter the nature, unquote, of the tournaments to allow him to ride when all other contestants must walk. Petitioner, the PGA Tour, Inc., sponsors professional golf tournaments conducted on three annual tours, the PGA Tour, the Nike Tour, and the senior PGA Tour. A player may gain entry into the PGA Tour or Nike Tour by successfully competing in a three-stage qualifying tournament known as the Q School, which is open to any member of the public, armed with two letters of reference and a $3,000 entry fee. Three sets of rules govern Petitioner's tours. First, the rules of golf, which apply not only to Petitioner's tours but to all levels of amateur and professional golf and which do not prohibit the use of golf carts. Second, the so-called hard cards, which apply only to Petitioner's tours. Those cards require players to walk during most tournaments but allow them to use carts during the first two stages of the Q School in open qualifying rounds for each tournament and in senior PGA Tour events. The third are the notices to competitors which are issued for each specific tournament and may authorize the use of golf carts in certain limited situations. Respondent Casey Martin is a talented golfer. He is also an individual with a disability under the Americans with Disabilities Act. From birth, he has been afflicted with a degenerative circulatory disorder that causes severe pain and atrophying in his right leg that puts the leg at risk of hemorrhaging, fracturing, and possible amputation. And that, as the district court found, prevents him from walking an 18-hole round of golf. Under the PGA rules, he was allowed to use a golf cart during the first two rounds of the Q School, but not during the third stage. He made a request supported by detailed medical records for permission to use a cart, but the PGA refused to review those records or to waive its walking rule. Martin, therefore, filed this action under Title III of the Disabilities Act. The district court granted Martin a preliminary injunction requiring the PGA to

### Words Whisper invented

Words that only Whisper has, and runs of 3 or more words where Whisper and Oyez's transcript disagree, were re-transcribed on their own, with 6 s either side. These Whisper words aren't in Oyez and weren't heard again, so they were dropped from the files:

- 0:02:06.320-0:02:08.540: "Disabilities Act of the"

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:39.360 | unquote, | (nothing) |
| 0:01:08.280 | open | opened |
| 0:01:09.900 | armed | and |
| 0:01:12.140 | a $3 ,000 | the $3,000 |
| 0:01:16.500 | govern | governed |
| 0:01:22.180 | but to | that the |
| 0:01:37.440 | but | that |
| 0:01:48.800 | The | (nothing) |
| 0:01:56.320 | (nothing) | the |
| 0:02:04.140 | with a | of the |
| 0:02:20.180 | (nothing) | a |
| 0:03:10.900 | that | the |
| 0:03:15.000 | a | it |
| 0:03:18.200 | in | and |
| 0:03:21.620 | the | a |
| 0:03:36.560 | lists | list |
| 0:03:37.840 | as | is |
| 0:03:48.040 | that | they |
| 0:03:54.100 | Q School and | Q-school |
| 0:04:07.020 | prize | price |
| 0:04:37.540 | it | (nothing) |
| 0:04:39.520 | the games of golf, | (nothing) |
| 0:04:44.140 | the elite | athlete |
| 0:04:57.780 | a player's | the player is |
| 0:05:15.320 | contends | contains |
| 0:05:22.520 | tournament events. | tournaments. |
| 0:05:38.940 | tournament. | tournaments. |
| 0:05:47.020 | (nothing) | affect |
| 0:05:58.140 | the | a |
| 0:06:01.680 | endures | endorse |
| 0:06:19.000 | is | has |
| 0:06:33.640 | enable | unable |
| 0:06:38.260 | are | our |
| 0:07:02.940 | (nothing) | the |

## Speakers (12 Dec 2026)
The Court's 2000-term transcript marks every justice as QUESTION. PR pick relabelled those words in `audio/words.json` and `lines.json` to the justice speaking, from Oyez's turn list for this argument (api.oyez.org/case_media/oral_argument_audio/22753): each QUESTION word takes the justice whose Oyez turn starts last before it (1 s slack). Spot-checked on every line used in the Reel (Rehnquist, Stevens, Scalia, Souter, Breyer).
