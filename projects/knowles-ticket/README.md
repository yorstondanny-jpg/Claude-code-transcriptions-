# knowles-ticket: Supreme Court No. 97-7597

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: none on supremecourt.gov for this term
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/1998/97-7597/19981103a_97-7597.delivery.mp3
  **Not from supremecourt.gov:** the Court's own site has no audio for this argument (its audio pages start with the October 2010 term), so this is Oyez's copy of the Court's recording. The transcript is the Court's own.
- Official transcript: https://www.supremecourt.gov/pdfs/transcripts/1998/97-7597_11-03-1998.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 32 min on 4 CPU cores
- Audio length: 0:58:08.078 (3488.078 s)
- `audio/argument.mp3`: mono, 64 kbps, 27.9 MB
- Official words: 9478 (plus 10 `(Laughter.)` markers), in 260 speaker turns
- ASR words: 9327
- Official words matched to an ASR word: 8969 of 9478 (**94.63%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 94.63% (threshold 85%).

317 words are shorter than 20 ms. These are official words the ASR didn't produce,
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
happened 9 times. ASR words with no official counterpart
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
to that sound, at least 0.2 s from its start. This trimmed 30 words.

Any word still longer than 3 s gets the audio 3 s either side of it re-transcribed on its own
and that stretch of official words re-aligned to the fresh ASR. Without an hour of context,
Whisper often hears the cross-talk it skipped the first time. The new times are kept only if they
fit between the untouched neighbours and bring the word under 3 s. This fixed 0
words; the window ASR is cached in `work/asr_windows_*.json`. These rules are the only places a
matched word's ASR time changes.

Regenerate with:

    python3 transcribe.py 97-7597 1998 knowles-ticket --model medium.en --pdf-url https://www.supremecourt.gov/pdfs/transcripts/1998/97-7597_11-03-1998.pdf --mp3-url https://s3.amazonaws.com/oyez.case-media.mp3/case_data/1998/97-7597/19981103a_97-7597.delivery.mp3

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-47.2 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:17:47.120 | 1067.120 | under speech | 0.12 | 0.00 | - | - | or historical sources in this respect were scarce. And the Court -- Well, I guess we didn't have a lot of cars and trucks back in the 1600's and the 1700's. |
| 2 | 0:24:10.900 | 1450.900 | under speech | 0.06 | 0.00 | - | - | law? No. Those are arrestable offenses too. The Iowa -- They are arrestable for failure to curb your dog? Yes. Wow. Because the Iowa Supreme Court recently - - They're tough out there -- |
| 3 | 0:24:13.860 | 1453.860 | big | 5.30 | 4.40 | 25.2 | 33.6 | Iowa -- They are arrestable for failure to curb your dog? Yes. Wow. Because the Iowa Supreme Court recently - - They're tough out there -- Yes, they are. And that's why we're here. |
| 4 | 0:25:38.580 | 1538.580 | medium | 0.96 | 0.80 | 20.8 | 24.4 | the officer incident to the citation for burglary search the car without more? I'm surprised you're conceding that. No, no, no. Your answer is no. I have to say no. |
| 5 | 0:26:50.180 | 1610.180 | big | 6.78 | 6.65 | 30.5 | 38.8 | burglars anyway. Do you know if they've ever done that? I'm not aware that they do it. It's a theoretical position. Writing --do they ever just give them a warning? |
| 6 | 0:33:09.220 | 1989.220 | medium | 1.36 | 0.95 | 27.2 | 33.9 | issued in the right name, or has to make a custodial arrest. And it simply - Well, I think you're -- I don't know whether that's -- I'm from a small town too. |
| 7 | 0:44:52.480 | 2692.480 | medium | 1.08 | 0.95 | 26.7 | 30.7 | Yes, you can do it if you arrest, but you -- you have to do the paperwork. That would - - Police don't like to do paperwork I gather from watching television movies. |
| 8 | 0:45:17.480 | 2717.480 | under speech | 0.26 | 0.00 | 8.4 | 9.3 | can promptly release on citation, those -- those practical limits that might -- that might arise don't -- Excuse me. They can arrest, search, and then say never mind the arrest? Yes. Wow. |
| 9 | 0:49:46.040 | 2986.040 | under speech | 0.00 | 0.00 | - | - | course, that's not this case, and it raises I think the question of pretext. Well, but you were the one that said we have the right for a lot - - Right. |
| 10 | 0:54:36.880 | 3276.880 | under speech | 0.00 | 0.00 | - | - | 1983, and secondly, if -- unless it violates the Fourth Amendment, that kind of discriminatory or abusive police procedure, while objectionable -- Or better yet, they might save it for out-of-state motorists. |

## Petitioner's opening, first 3 minutes

Everything said from 0:00:34.540 to 0:03:34.540, official wording, with each turn's start time. Interruptions from the bench are included.

[0:00:34.540] MR. ROSENBERG: Mr. Chief Justice, and may it please the Court: By statute in Iowa, police are authorized to search any motor vehicle in which the driver receives a traffic citation. The question presented here is whether Iowa's search incident citation statute shall be adopted by this Court as a new category of per se reasonable searches. It was in March of 19 --

[0:01:02.100] QUESTION: I'm not sure that's what the statute does. The statute says, I believe, the issuance of a citation in lieu of arrest or in lieu of continued custody does not affect the officer's authority to conduct an otherwise lawful search. So, I took it that the issue was whether this was a lawful search, not whether the statute said there can be a full-blown search. I thought it left it to the subsequent determination of whether the search was lawful. Now, in this case, the Iowa court said that a full search was lawful but, in the course of that, seemed to rely, at least in part, on Federal law under the Fourth Amendment.

[0:01:53.540] MR. ROSENBERG: Well, the Iowa Supreme Court has construed this language that says otherwise lawful search to extend the search incident to - - excuse me - - search incident to arrest exception to encompass those circumstances where a citation is issued and there is in fact --

[0:02:10.420] QUESTION: Well, I thought what the court below did was to say that a full search on the occasion of a traffic citation was lawful in their view. Isn't that what happened?

[0:02:25.200] MR. ROSENBERG: Yes. Yes, they did say that.

[0:02:26.260] QUESTION: Yes. It isn't that the statute requires that result. They said that kind of a search is lawful. So, I guess what we have to decide is whether under the Federal Constitution that's correct.

[0:02:40.260] MR. ROSENBERG: That's correct, Your Honor. In March of 1996, Mr. Knowles was pulled over for speeding in Newton, Iowa. In all respects, this was a routine traffic encounter. Mr. Knowles was obedient to the single deterrent to pull over. He produced a valid driver's license. A computer check revealed that there were no warrants for his arrest, and the police officer testified that he had no suspicion --

[0:03:05.620] QUESTION: Mr. Rosenberg, could you just back up for a minute because in your answer to Justice O'Connor, you said something that I didn't understand you had challenged. That is, I didn't understand that you had contested the authority to make a full custodial arrest for speeding. You had only contested that if they don't and they merely give him a citation, then they can't search. But I hadn't realized that you had raised the question that Justice Stewart left over in the Gustafson case,

## Notes (PR pick, 13 Dec 2026)
- The 1998 transcript names every justice "QUESTION". Each justice's words were given the speaker of Oyez's timed transcript turn that covers them (Oyez case 1998/97-7597, oral argument audio 20890), 4,183 words. "j aywalking" joined to "jaywalking".
- No opinion announcement audio exists on Oyez for this case. The answer goes on screen as the verdict strip: Knowles v. Iowa, 525 U.S. 113 (1998), 9 to 0, Chief Justice Rehnquist for the Court: a traffic ticket alone does not allow a full search of the car.
- The official transcript's page footer ("FOURTEENTH STREET, N.W.") leaked into one turn at about 2726 s: never caption that turn without removing it.
