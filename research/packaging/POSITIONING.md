# Positioning and Packaging

What the channel says about itself, and the rules for titles, descriptions and thumbnail text. Written 2026-12-04. Nothing here has been tested against live data yet, because nothing has been published.

## The position

**Manifestation for skeptics.**

One sentence a viewer would see:

> Short, grounded meditations for getting clear on what you want and showing up for it, with no talk of the universe and no promises.

Why this position: every competitor transcript in `research/timing/transcripts/` opens with some version of "dear soul," "bright orange energy" or "co-creator with the universe." Nobody in that sample is talking to the person who wants the practice and distrusts the packaging. The scripts are already written for that person (see `research/timing/pipeline/NARRATOR.md`), so the packaging should say so.

What the position rules out, everywhere a viewer can see it: "powerful," "instantly," "works fast," "attract," "abundance," "law of attraction," "the universe," "raise your vibration," "while you sleep" as a promise of results, and any claim that a video will cause an outcome.

## Titles

People search with the genre's words, so the title leads with them and the position comes second.

1. Start with length and the search term: "5 Minute Morning Manifestation Meditation."
2. Follow with the angle in plain words: who it is for, or the one thing the listener does.
3. Keep it under about 60 characters where possible so it is not cut off on mobile.
4. No promise of a result. No capitals for emphasis.

"For skeptics" and "no woo" are the two short ways to carry the position. Use one per title at most, and not on every video: on some, the plain description of the practice is enough.

`research/manifestation/title_patterns.md` is an older list of formulas. It was not checked against data and several of its formulas ("Works Instantly," "Attract Money Fast") contradict this position. Use it for the search terms it lists and nothing else.

## Descriptions

The first two lines show before "more," so they carry everything:

- Line 1: what the listener will do, concretely, and how long it takes.
- Line 2: the position, in one sentence.

Then: chapters with real timestamps from the final audio, one line about the channel, the narration note below, and a soft invitation to the next video. No hashtag wall. Three to five tags.

## Narration note (recommended)

> About the narrator: the voice on this channel is synthetic, and the narrator is a persona. The stories come from one real person's life, with identifying details removed.

This is Dan's call. The case for it: the channel's whole pitch is that it does not oversell, a synthetic first-person narrator will get asked about in the comments sooner or later, and saying it first costs one line.

## Thumbnail text

Four words or fewer, readable at phone size, saying what the listener does or who it is for: "One thing today," "For skeptics," "Five quiet minutes." No "POWERFUL." Visual direction is in `research/manifestation/cover_analysis.md`.

## Two platform rules to check before the first upload

These are written from memory of policies that change, so read the current versions.

- **Monetization and repetitive content.** YouTube's partner program excludes mass-produced, repetitive content, and tightened the wording in 2025 ("inauthentic content"). A library of near-identical videos from one template is what that rule is aimed at. The pipeline's answer is variety by design (`playbooks/manifestation.md`, "Ways scripts should differ") and the repetition check in `tools/check_script.py`.
- **Synthetic content disclosure.** YouTube asks creators to label realistic altered or synthetic content. Whether a synthetic narrator needs the label is worth confirming; the narration note above covers the spirit of it either way.
