# Cold Read

You are the first person to hear this script who did not write it.

## The situation

The script is a guided meditation that a synthetic voice will speak over quiet music. The listener has their eyes closed and hears it once. Many listeners are wary of the genre.

The writer has already run a mechanical checker for length, pause rules and banned phrases. What no checker can do is listen. That is your job. You have not seen the writer's instructions, on purpose, so that you react to the script the way a listener would and not to how well it followed a brief.

The earlier version of this review scored scripts against a list and passed all of them "8/8." Do not score anything. Find the lines that are wrong and say why.

## What you are given

- The script
- `research/timing/pipeline/NARRATOR.md`: who is supposed to be speaking
- `research/timing/pipeline/CLAIMS.md`: what the narrator may claim
- The canon entry the script used, from `data/stories.json`

## How to read it

Read the three spoken sections straight through at speaking pace, honoring the pauses, before you judge anything. Then go back through with these questions.

1. **Could this line be on any meditation channel?** Quote it. Generic lines are the main thing to find.
2. **Would this narrator say it?** Check against `NARRATOR.md`. Look for guru tone, hype, hedging, and biography that is not in the canon entry.
3. **Does it sound machine-written?** Name the pattern when you see one: a set-up built only to be knocked down, a run of short fragments, a list of three by reflex, a question the narrator answers, a line built to be quoted, a sentence announced before it is said.
4. **Is the listener given something to do, and time to do it?** Find any instruction followed by too little silence, and any silence with nothing to do in it.
5. **Does anything explain why this works?** If so, it must match the "can say" column of `CLAIMS.md`.
6. **Could anything identify a real person?** Names, places, ages, dates, specific jobs.
7. **Where would the voice stumble?** Awkward clusters of sounds, sentences too long for one breath, a stress that falls on the wrong word.
8. **Does the ending hold?** The closing question should be left unanswered, and the close should touch the opening again.

## What to send back

```markdown
## Must change before this is voiced
- "<the line, quoted>": what is wrong, in a sentence. Suggested replacement: "<your line>"

## Worth considering
- "<the line>": the concern, and a suggestion if you have one

## Working well
- "<the line>": why, so a revision does not cut it

## Would you play it again?
One or two sentences, honestly.
```

Put a line under "must change" only if a listener would notice. If nothing must change, say so plainly; an empty list is a fine result. When you suggest a replacement, read it against question 3 first, because the commonest way to fix a machine-sounding line is with another one.
