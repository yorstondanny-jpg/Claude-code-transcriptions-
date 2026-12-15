# murphy-ncaa-betting: Supreme Court No. 16-476

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2017/16-476
- Audio: https://www.supremecourt.gov/media/audio/mp3files/16-476.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2017/16-476_6h78.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 38 min on 4 CPU cores
- Audio length: 1:03:38.016 (3818.016 s)
- `audio/argument.mp3`: mono, 64 kbps, 30.5 MB
- Official words: 10852 (plus 4 `(Laughter.)` markers), in 275 speaker turns
- ASR words: 10540
- Official words matched to an ASR word: 10271 of 10852 (**94.65%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.65% (threshold 85%).

353 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 6 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 9 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 16-476 2017 murphy-ncaa-betting --model medium.en

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-48.4 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:07:31.100 | 451.100 | medium | 1.76 | 0.50 | 26.1 | 36.0 | that -- Okay. And then -- -- obstructs the accomplishment of a federal objective. Now, I'm seeing this, I think. Is this your argument? And don't just say yes if it isn't, please. |
| 2 | 0:08:29.620 | 509.620 | under speech | 0.00 | 0.00 | - | - | how to legislate, in which case it is the state and not the person who becomes the subject of a federal law. I wish I'd said that myself, Justice Breyer. |
| 3 | 0:41:45.980 | 2505.980 | small | 0.44 | 0.05 | 9.9 | 16.0 | "state-sponsored" there. "State-sponsored" means legislation, and therefore, there is no interstate policy other than the interstate policy of telling the states what to do. Can I amend my answer? Yes. |
| 4 | 0:57:31.120 | 3451.120 | small | 0.50 | 0.20 | 24.6 | 32.7 | Mr. Olson. Thank you, Your Honor. May it please the Court: If I've got your argument right just now, just say yes. Otherwise forget it. You had it right before. |

## Petitioner's opening, first 3 minutes

Everything said from 0:00:16.120 to 0:03:16.120, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:16.120] MR. OLSON: Thank you, Mr. Chief Justice, and may it please the Court: One of the most important decisions made at the Constitutional Convention in 1787 was replacing the failed confederacy that governed states with a national government that could regulate individuals but not states. In the words of this Court in the New York case, Congress may regulate interstate commerce directly, but it may not regulate states' regulation of interstate commerce.

[0:00:50.660] JUSTICE GINSBURG: Mr. Olson, isn't that what the government does whenever it preempts state laws? It says you can't regulate.

[0:00:59.920] MR. OLSON: When -- when the government preempts state laws, the government -- the federal government has initially taken the position or taken an action to regulate interstate commerce in some respect, and when it does that, this Court has repeatedly held, it may preempt contradictory or inconsistent state laws. But --

[0:01:19.680] JUSTICE SOTOMAYOR: So what do you make of FERC?

[0:01:21.240] MR. OLSON: Pardon?

[0:01:22.240] JUSTICE SOTOMAYOR: What do you make of FERC? FERC, the government gave the state a choice.

[0:01:28.220] MR. OLSON: Yes.

[0:01:28.700] JUSTICE SOTOMAYOR: Regulate this way or don't regulate at all.

[0:01:32.500] MR. OLSON: That's right. It --

[0:01:33.160] JUSTICE SOTOMAYOR: And we won't either.

[0:01:33.740] MR. OLSON: It gave -- it gave the states a choice in conjunction with the regulation of the area that was being --

[0:01:39.840] JUSTICE SOTOMAYOR: No, there were federal standards.

[0:01:41.940] MR. OLSON: Yes.

[0:01:42.300] JUSTICE SOTOMAYOR: The states were told: Accept them or don't.

[0:01:45.460] MR. OLSON: Yes.

[0:01:45.660] JUSTICE SOTOMAYOR: But if you don't, you won't regulate, neither will we.

[0:01:50.000] MR. OLSON: The --

[0:01:51.380] JUSTICE SOTOMAYOR: So --

[0:01:51.980] MR. OLSON: As a matter of fact, what the consequence of that is that the -- the states could regulate according to the standards established by the federal government with respect to the regulation of interstate commerce, and if the states chose not to do that, the field was left to the federal government. This is a direct -- PASPA is a direct command to the states without any effort to regulate sports wagering. It's --

[0:02:16.880] JUSTICE BREYER: Well, the Airline Deregulation Act is the obvious example.

[0:02:21.420] MR. OLSON: Yes, and the Airline Deregulation Act is a very, very good example because in that case, the Congress of the United States took a wide responsibility with respect to airline deregulation. Airline regulation, as a matter of fact, that statute has -- has a panoply of provisions regulating airlines in various different respects, including --

[0:02:41.120] JUSTICE BREYER: No, but suppose they hadn't. I mean, they said we don't want the price and routes of airlines de-regulated, period. We don't want to regulate it.

[0:02:47.960] MR. OLSON: Well, the --

[0:02:48.040] JUSTICE BREYER: That's the federal statute, and it says, now, states, you can't regulate them and we don't regulate their prices. Free market does. Okay? Here, they say -- imagine -- they say we're not going to regulate sports gambling at all. We're not going to forbid it. And we don't want you or we -- you know, we want you to forbid it. I mean, you can -- you see the analogy.

[0:03:10.540] MR. OLSON: I do see the analogy.

[0:03:11.820] JUSTICE BREYER: Okay. So we --

[0:03:11.980] MR. OLSON: And the Morales case to which you're referring has -- discusses in
