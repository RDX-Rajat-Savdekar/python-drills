# Narration for the "Python Drill for DSA" videos

`narration/<section>.json` holds the spoken script for every drill of a section that is not yet in a video, plus the
per-video intro, map and recap. The video pipeline (`lv pydrill-make <section>` in toolsmith-lab/learn) turns it into
videos and YouTube Shorts with no hand edits, so it must pass the checker:

    cd ~/Documents/toolsmith-lab/learn && uv run python -m lv.pydrill check <section>

## Shape
```json
{
 "section": "01-core",
 "drills": {
  "core-50": {
   "narration": "Chained comparisons. Here i is three, n is five. ... Pause and predict the output. Trace it. ... The output is True, False. Gotcha: ...",
   "cues": {"code": ["here", 1], "run": ["trace", 1], "output": ["output", 2], "gotcha": ["gotcha", 1]}
  }
 },
 "videos": [
  {
   "drills": ["core-50", "...", "core-72"],
   "title": "Builtins, comprehensions and functions",
   "subtitle": "builtins · comprehensions · functions",
   "items": ["sorted vs .sort", "... one short title (<= 34 chars) per drill, same order ..."],
   "map": "spoken: the series map, ~60-90 words",
   "intro": "spoken: what this video covers, ~50-70 words",
   "recap": "spoken: the recap, ~90-130 words",
   "recap_ids": ["core-52", "... 4-12 drill ids whose gotchas the recap card shows ..."],
   "summary": "YouTube description paragraph, 2-4 sentences, plain text (the pipeline appends the Episode N line)"
  }
 ]
}
```
A cue is `[word, nth]`: the visual beat fires on the nth time that word is spoken (case and punctuation ignored).
- `code`: the code types on (usually the "Here" that starts the code reading).
- `run`: the dry-run table starts filling ("Trace it.").
- `output`: the green output box (the "output" in "The output is", which is the 2nd "output" after "Pause and predict the output").
- `gotcha`: the pink gotcha sticker ("Gotcha:").

## Drill narration (80-110 words, hard max 125; calm spoken English)
Order, every drill:
1. The drill title in a few words ("Chained comparisons.").
2. Read the code aloud, starting with "Here": inputs first, then what the lines do. Say code in words: "b equals a,
   bracket, colon, bracket", "x mod two", "n floor divided by two", "d dot get of k, zero", "print a and b".
3. Exactly: "Pause and predict the output." (the video pauses 2 s there).
4. "Trace it." then the line-by-line dry run in 2-4 short sentences: what changes and why.
5. "The output is ..." with the printed values, in words.
6. "Gotcha:" the drill's gotcha, re-said in plain spoken words; optionally one short line on where interviews use it
   (from the drill's "why", e.g. "Number of Islands uses it for bounds.").

Keep it tight: read the code once, briefly; the dry run is 2-4 short sentences, not every step. The output sentence
must say every printed value (in words), not paraphrase it.

Rules: no symbols or code characters at all (`[ ] ( ) { } = < > _ * / % # + | ^ ~ @` and backticks are rejected; spell
them out). Digits are fine but prefer words for small numbers. Short sentences. No hype, no "Great!", no emojis. Use
the drill's real values from `dist/drills.json` (code, expected, trace, gotcha, why): never invent an output.

## Per-video text
The split into videos is fixed (<= 26 drills per video); copy each video's `drills` list from the plan below.
- `map` (segment 1): "This is Python Drill for DSA, episode N." A one-line reminder of how a drill works (predict,
  dry run, output, gotcha), the two parts (Part A Python for DSA, sections one to eighteen; Part B Python for LLD,
  sections nineteen to twenty five), "We are in section N, <name>." and "You can practise every drill in the browser,
  in QBank. The link is in the description."
- `intro` (segment 2): "Today is section N, <name> (part)." How many drills, grouped into 2-4 ideas. End with "Let's begin."
- `recap` (last segment): "Let's recap the traps." Numbered (One:, Two:, ...) one sentence each, matching
  `recap_ids`. Then "Next time, ..." naming the next video from the plan, then "Until then, practise all N of these
  in QBank. The link is in the description." The last video of the series says it is the final episode instead.
- `title`: 3-6 words for the video title (the video title becomes "Python Drill for DSA · NN <Section> <part>: <title>").
- `subtitle`: 2-4 topics joined by " · ".

## Reference
The published episodes follow exactly this pattern:
`~/Documents/toolsmith-lab/learn/videos/pyd-02-core-2/script.src.json` (segments s1 map, s2 intro, s3.. drills, last recap).

## Plan (playlist order)
- pyd-03-core-3  (01-core, 23 drills: core-50..core-72)
- pyd-04-strings-1  (02-strings, 16 drills: str-01..str-16)
- pyd-05-strings-2  (02-strings, 15 drills: str-17..str-31)
- pyd-06-lists-1  (03-lists, 17 drills: list-01..list-17)
- pyd-07-lists-2  (03-lists, 16 drills: list-18..list-33)
- pyd-08-hashing-1  (04-hashing, 24 drills: hash-01..hash-24)
- pyd-09-hashing-2  (04-hashing, 23 drills: hash-25..hash-47)
- pyd-10-two-pointers  (05-two-pointers, 20 drills: tp-01..tp-20)
- pyd-11-stack  (06-stack, 15 drills: stack-01..stack-15)
- pyd-12-queue  (07-queue, 17 drills: queue-01..queue-17)
- pyd-13-binary-search  (08-binary-search, 23 drills: bs-01..bs-23)
- pyd-14-heap  (09-heap, 20 drills: heap-01..heap-20)
- pyd-15-linked-list  (10-linked-list, 17 drills: ll-01..ll-17)
- pyd-16-trees  (11-trees, 23 drills: tree-01..tree-23)
- pyd-17-tries  (12-tries, 10 drills: trie-01..trie-10)
- pyd-18-graphs-1  (13-graphs, 15 drills: graph-01..graph-15)
- pyd-19-graphs-2  (13-graphs, 15 drills: graph-16..graph-30)
- pyd-20-intervals-sorting  (14-intervals-sorting, 24 drills: intv-01..intv-24)
- pyd-21-backtracking  (15-backtracking, 21 drills: bt-01..bt-21)
- pyd-22-dp  (16-dp, 19 drills: dp-01..dp-19)
- pyd-23-bits-math  (17-bits-math, 23 drills: bit-01..bit-23)
- pyd-24-itertools  (18-itertools, 18 drills: itl-01..itl-18)
- pyd-25-classes  (19-classes, 25 drills: cls-01..cls-25)
- pyd-26-dunders-1  (20-dunders, 14 drills: dun-01..dun-14)
- pyd-27-dunders-2  (20-dunders, 14 drills: dun-15..dun-28)
- pyd-28-decorators  (21-decorators, 23 drills: deco-01..deco-23)
- pyd-29-inheritance-1  (22-inheritance, 14 drills: inh-01..inh-14)
- pyd-30-inheritance-2  (22-inheritance, 13 drills: inh-15..inh-27)
- pyd-31-dataclass-enum-typing-1  (23-dataclass-enum-typing, 18 drills: dc-01..dc-18)
- pyd-32-dataclass-enum-typing-2  (23-dataclass-enum-typing, 18 drills: dc-19..dc-36)
- pyd-33-iter-gen-ctx-1  (24-iter-gen-ctx, 20 drills: gen-01..gen-20)
- pyd-34-iter-gen-ctx-2  (24-iter-gen-ctx, 19 drills: gen-21..gen-39)
- pyd-35-concurrency  (25-concurrency, 20 drills: conc-01..conc-20)
