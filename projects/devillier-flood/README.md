# devillier-flood: Supreme Court No. 22-913

Word-timed transcript of the oral argument, for video editing. Wording is the official
transcript's, verbatim; times come from ASR.

## Sources

- Argument page: https://www.supremecourt.gov/oral_arguments/audio/2023/22-913
- Audio: https://www.supremecourt.gov/media/audio/mp3files/22-913.mp3
- Official transcript: https://www.supremecourt.gov/oral_arguments/argument_transcripts/2023/22-913_9pg7.pdf

## Numbers

- ASR model: faster-whisper `medium.en`, CPU, int8, `word_timestamps=True`, `vad_filter=False`, beam size 5
- ASR run time: 17 min on 4 CPU cores
- Audio length: 1:11:55.032 (4315.032 s)
- `audio/argument.mp3`: mono, 64 kbps, 34.5 MB
- Official words: 4260 (plus 3 `(Laughter.)` markers), in 222 speaker turns
- ASR words: 4047
- Official words matched to an ASR word: 3884 of 4260 (**91.17%**)

## Sanity checks

- PASS: words in time order. 0 words start before the previous word; 0 words end before they start.
  (0 spread words had to be nudged forward to keep order before this check ran.)
- PASS: no word longer than 3 s except before a laugh. 0 words longer than 3 s outside laugh positions.
- PASS: match rate over 85%. 91.17% (threshold 85%).

221 words are shorter than 20 ms. These are official words the ASR didn't produce,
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

    python3 transcribe.py 22-913 2023 devillier-flood --model medium.en --opinion

## The official laughs, measured in the audio

Each `(Laughter.)` in the transcript, at the end of the word before it, with the 30 words before. The room is measured in the pause that follows, up to the next transcribed word: its length, how many seconds are 12 dB or more over the silence floor (-43.1 dBFS, the quietest 5% of the recording), and the mean and peak loudness over that floor. "Big" is at least 1 s loud at a mean of 20 dB or more; "medium" at least 0.4 s loud. "Under speech" means the next word starts within 0.3 s, so any laughter is under someone's voice and can't be measured this way: listen to those.

| # | time | time (s) | size | pause (s) | loud (s) | mean dB over floor | peak dB over floor | 30 words before |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:34:47.024 | 2087.024 | under speech | 0.00 | 0.00 | - | - | to award money damages against the government." Now we've -- we've said those in many cases. Those are just two recent ones -- Correct, Your Honor. -- where I wrote the opinions. So -- |
| 2 | 0:42:18.004 | 2538.004 | under speech | 0.12 | 0.00 | - | - | between the time of the Constitution and, you know, someplace in the late 19th Century. But suppose that I'm not such an originalist and I don't really care about that. |
| 3 | 0:52:06.504 | 3126.504 | under speech | 0.00 | 0.00 | - | - | couple of affirmative points. Well, no, you can do that later. Oh, I apologize, Your Honor. Yeah. Justice Thomas? Justice Alito? Well, why don't you quickly make an affirmative point. |

## Petitioner's opening, first 3 minutes

Everything said from 0:31:23.064 to 0:34:23.064, official wording, with each turn's start time. Interruptions from the bench are included.

[0:31:23.064] CHIEF JUSTICE ROBERTS: Thank you, counsel.

[0:31:23.784] MR. MCNAMARA: Thank you, Your Honor.

[0:31:26.664] CHIEF JUSTICE ROBERTS: Mr. Nielson.

[0:31:28.304] MR. NIELSON: Mr. Chief Justice, and may it please the Court: The Court will be hard-pressed to find any government more committed to property than Texas. The Texas Constitution is more protective than the federal Constitution, and Texas courts under a Texas cause of action adjudicate takings claims under both constitutions. This appeal thus isn't about substantive rights. All Petitioners had to do was use Texas's cause of action. Instead, Petitioners insist they can bring a cause of action directly under the federal Takings Clause itself. This argument is wrong for many reasons. For one, it ignores what the Constitution says. Governments must provide just compensation, but the Takings Clause says nothing about how they must do it, whether through commissions, private bills, or litigation. For another, this Court held in Williams that Congress may constitutionally -- and I'm going to quote here -- "retain for itself, the power to hear and determine controversies respecting claims against the United States." It follows that, again, a quote, "there is no constitutional right to a judicial remedy." As Petitioners concede, Congress did just that for nearly a century. We don't see how this Court could hold for Petitioners without overruling Williams. And as this Court explained in Knick, states didn't start recognizing state causes of action until after the Fourteenth Amendment's ratification. Petitioners argue none of this matters because of First English, but the Court went out of its way in First English to emphasize that its decision was about substance, not procedure. And if first Williams somehow did include a procedural holding, Texas satisfies it. We have a cause of action for federal takings claims. Petitioners simply refuse to use it. We welcome the Court's questions.

[0:33:17.684] JUSTICE THOMAS: How would that cause of action look -- what would it look like?

[0:33:21.084] MR. NIELSON: So I would point the Court to the Texas Supreme Court's decision in City of Baytown --

[0:33:24.624] JUSTICE THOMAS: Yeah.

[0:33:24.744] MR. NIELSON: -- and they say, we hear claims under both the Texas Constitution and under the federal Constitution, and then they resolve the claim under Penn Central, which, of course, is a decision of this Court.

[0:33:37.804] JUSTICE THOMAS: Let's say we affirm here. Can Petitioners' constitutional right be vindicated now in -- in Texas courts?

[0:33:46.884] MR. NIELSON: Well, in federal court. The problem is they haven't pleaded the claim. So, at this point, you'd have to have leave from the district court to amend their complaint if they wanted to bring a claim under the Texas cause of action. There's still live claims here. There's still a claim under the Texas Constitution itself and they have federal due process claims. This is an interlocutory appeal. So they would have to get leave from the district court to amend their complaint to bring a claim under Texas common law. They've just never done it because they say they don't have to.

[0:34:15.064] JUSTICE SOTOMAYOR: I'm --

[0:34:17.244] CHIEF JUSTICE ROBERTS: Counsel, in -- just a couple of quotes from cases. In Cedar Point, we

## Opinion announcement

The justice reading the decision from the bench, Opinion Announcement - April 16, 2024.

- Source: this recording comes from Oyez (oyez.org), not from the Supreme Court's own website,
  which publishes argument audio but not opinion announcements. The argument audio above is the
  Court's own.
- Oyez page: https://www.oyez.org/cases/2023/22-913
- Audio: https://s3.amazonaws.com/oyez.case-media.mp3/case_data/2023/22-913/22-913_20240416-opinion.delivery.mp3 (saved unchanged as `audio/opinion.mp3`: 3.4 MB)
- Length: 0:02:49.896 (169.896 s)
- Words: 365, transcribed by faster-whisper `medium.en` with the same settings as the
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
- Cross-check: Oyez's unofficial transcript agrees with 351 of Whisper's 365 words (96.2%; Oyez has 360).

Files: `opinion_words.json` (`{"w", "s", "e", "speaker"}`) and `opinion_lines.json`
(`{"speaker", "s", "e", "text"}`, one entry per speaker turn).

| speaker | start | end | words |
|---|---|---|---|
| CHIEF JUSTICE ROBERTS | 0:00:00.000 | 0:00:06.500 | 16 |
| JUSTICE THOMAS | 0:00:07.500 | 0:02:49.340 | 345 |

### First 3 minutes, as plain text

Whisper's wording, 0:00:00.000 to 0:03:00.000, with each speaker's start time.

[0:00:00.000] CHIEF JUSTICE ROBERTS: Justice Thomas has the opinion of the court this morning in case 22-9-13, Duvelier versus Texas.

[0:00:07.500] JUSTICE THOMAS: This case comes to us on a writ of certiorari to the United States Court of Appeals for the Fifth Circuit. Richard Duvelier and more than 120 other petitioners own property north of interstate 10 between Houston and Beaumont, Texas. The state of Texas decided to use portions of the highway as a flood evacuation route. To that end, it installed a three-foot barrier along the highway median to act as a dam during those storms. The dam worked, but it flooded petitioner's property. Petitioners brought claims based on the takings clause. The Fifth Circuit held that the takings clause does not provide a right of action for takings claims against a state. Petitioners ask us to determine whether a person whose property is taken without compensation may seek redress under the takings clause, even if the legislature has not affirmatively provided a cause of action. In an opinion filed with the clerk today, we vacate and remand. Constitutional rights do not generally come with a built-in cause of action that allows for private enforcement in courts. They are typically asserted offensively using an independent cause of action designed for that purpose. This case asks what would happen if a property owner had no cause of action to vindicate his rights under the takings clause. But it would be imprudent to decide that question without first satisfying ourselves of the premise that these petitioners have no such cause of action. Texas confirmed an oral argument that its state law in inverse condemnation cause of action allows petitioner to bring their claims under the takings clause. This case therefore does not present the circumstance in which a property owner has no cause of action to seek just compensation. On remand, the petitioner should be permitted to pursue all of their claims under the takings clause through the cause of action available under Texas law. For these reasons and others set forth in our opinion, we vacate and remand to the Fifth Circuit for further proceedings consistent with this opinion. The opinion of the court is unanimous.

### Words Whisper invented

None found.

### Where Whisper and Oyez disagree

Whisper's wording is what's in the files. Check these by ear; Oyez is not always right either ("--" there often marks a repeat Oyez left out). Spelling and formatting differences ("video games"/"videogames", hyphens, spoken "quote" and "close quote") are not listed.

| time | Whisper | Oyez |
|---|---|---|
| 0:00:03.100 | 22 -9 -13, Duvelier | 22-913, DeVillier |
| 0:00:15.580 | Duvelier | DeVillier, |
| 0:00:36.860 | three -foot | 3-foot |
| 0:01:00.020 | a | the |
| 0:01:42.820 | asks | asked |
| 0:02:04.580 | an | at |
