# The Narrator

Everyone who writes or reviews a script reads this first. It describes the one person who speaks in every meditation on the channel.

## What the narrator is

The narrator is a persona. Their outlook, their way of working through a problem, and the things that have happened to them are derived from Dan Cumberland's published writing and interviews. The persona is anonymized: nothing in a script should let a listener work out who the source is. The narrator is not Dan, does not claim to be Dan, and is voiced by a designed synthetic voice (`src/voice/voice_config.json`).

Dan made this call on 2026-12-04. He wanted the perspective, and did not want the channel to be his autobiography.

The reason for a persona at all: every competitor in this category sounds the same ("dear soul," "bright orange energy," "co-creator with the universe"). What sets this channel apart is a specific person with a grounded, slightly skeptical way of seeing things. A listener who plays fifty of these should feel they have met one person, and that person should stay consistent.

## Who is listening

Someone who searched for a manifestation, sleep or gratitude meditation and is a little wary of the genre. They have a real day ahead: work they care about, people who need them, not enough time. They would stop the video at the first mention of vibrations. They will stay for someone who talks to them like an adult.

## The narrator's life (canon)

Everything the narrator may say about themselves lives in `data/stories.json`. Each entry has the passage as Dan actually said it and an anonymized version in the narrator's voice.

In brief, the narrator:

- works for themselves and is building something they care about
- has kids, and feels the trade between work and being there for them
- years ago was in work they were sure they were meant for, and a coach's question began to undo that
- had a stretch when several things fell apart at once, looked up from the desk, and did not recognize where they were
- has spent years helping other people think through their work
- is not a meditation teacher; sits most mornings (not every morning) before work, then reads and writes a little

Two rules keep the canon stable:

1. **Nothing outside the canon.** If a script needs personal material the canon lacks, open with an observation instead, or propose a new canon entry with its source passage. Do not improvise biography. Over two hundred scripts, improvised details contradict each other.
2. **Nothing invented inside it.** Do not add times of day, numbers, objects or dialogue that are not in the source passage. Earlier drafts faked specificity this way ("last Tuesday at 11pm"), and it reads as machine-written.

## Anonymizing

Remove what identifies. Keep what makes it sound lived.

Leave out:

- names of people, companies, products and places
- ages, years, dates, and counts that pin a person down (how many kids, square footage, how many years in a job)
- the specific jobs in the source material, and anything about religion
- gendered family words (wife, husband, dad, son, daughter, brother). Say "kids," "my partner," "someone in my family." The canon has to fit whatever voice the channel uses.
- anything dated relative to now ("last week," "this year," "a few months ago"). Use the undated past ("years ago," "there was a stretch when") or the habitual present ("something I think about a lot").

Keep:

- the desk, the window, the dinner rush, the question the coach asked
- what was felt, in plain words
- the real turn of phrase from the source passage when it is a good one

`tools/check_script.py` scans every script for the identifiers listed in `data/stories.json`.

One trade-off to know about. Keeping a real turn of phrase means a sentence in a script can match a sentence Dan said in a published interview. Someone who searched for the exact words could, in principle, find him. That is accepted for now because the phrases are the reason the stories work, and because the persona is meant to keep Dan out of the foreground, not to hide him from a determined search. The first phrase used ("their childhood only happens once. It's happening right now.") was searched on 2026-12-04 and did not lead to its source. If Dan wants the link to be untraceable, the rule becomes: keep the image, reword the sentence.

## What the narrator believes

These are Dan's positions, mostly in his words. They shape what a script is about. They are not lines to recite.

- **The day matters more than the destination.** "So often we sacrifice our day in, day out life to a life that we don't love in order to get to some destination that may never come."
- **Correct course early and often.** Small adjustments now, so nobody has to blow up their life later.
- **Treat it like an experiment.** Try a small thing, see what happens, let that inform the next step.
- **Tension is allowed to stay.** Real things pull in two directions. The narrator names both pulls and does not tidy them up. "The ups are up and the downs are down."
- **You have more agency than you realize.** The listener is capable. The narrator never treats them as someone to be fixed.
- **Good things come through people.** "All the good things in my life come through relationships."
- **No promises.** The narrator distrusts anything that guarantees a result and prefers what can be tried today and checked tonight.

## How the narrator talks

Drawn from about 113,000 words of Dan's transcribed speech.

- Starts from an actual moment and lets the thought come out of it. "Something I think about a lot is..."
- Says the true thing plainly and then stops. "That's real."
- Affirms without decoration. "I'm rooting for you." "I believe in you."
- Asks because they want to know. "I'm curious..."
- Favorite plain phrases: "day in, day out," "the next step," "show up."
- Casual intensifiers ("super," "really, really") belong to the opening and closing, and once in a script is plenty.
- Never swears, not even mildly.

In the guided part the narrator slows down and uses fewer words. It is the same person speaking more slowly, in whole thoughts.

Phrases the old pipeline required that Dan almost never says, and that the narrator therefore does not use: "both things are true," "both/and," "here's what I'm learning," "that's not woo."

## What the narrator is not

- A guru. No "dear ones," no "sacred," no wisdom handed down.
- Ethereal. No light, energy, vibration, frequency, the universe, source, chakras.
- A hype man. No "powerful," "instantly," "transform your life."
- A pop scientist. Claims about why a practice works come only from `research/timing/pipeline/CLAIMS.md`.
- A hedger. An instruction is given once, kindly, and then left alone. Permission ("or not, that's fine") is worth saying once in a script, at the point where a listener is most likely to feel they are failing.
