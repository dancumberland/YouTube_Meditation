# Voice model test, 2026-12-04

What was tested: whether the generator's pause and pacing rules, written in February against `eleven_multilingual_v2`, still hold on that model and on the newer ones the account now offers. Voice: "Meditation Guide" from `src/voice/voice_config.json`. Every number below was measured from generated audio. The ElevenLabs documentation site could not be reached from the test environment, so nothing here is taken from the docs except where marked.

## What each model honors

| Model | `speed` setting | `<break time>` tags | `previous_text` / `next_text` | Audio tags such as `[slowly]` |
|-------|-----------------|---------------------|-------------------------------|-------------------------------|
| `eleven_multilingual_v2` | Yes. One 21-word test sentence ran 5.7 s at 1.0 and 8.1 s at 0.7 | Yes, capped. A 2.0 s tag gave 2.2 s of silence. A 5.0 s tag gave 3.2 s | Yes | Not tested |
| `eleven_v4`, `eleven_v4_turbo` | Accepted and ignored (6.5 s at both speeds) | Accepted and ignored (0.9 s of silence for a 2 s tag and for a 5 s tag) | Yes | Yes. `[slowly]` took the test sentence from 194 to 164 words a minute. The tag was not spoken |
| `eleven_v3` | Accepted and ignored | Accepted and ignored | Rejected with an error | Yes, weaker and less consistent than v4 |

A search summary of the ElevenLabs docs agrees on the two points that matter: v3 and v4 do not support SSML break tags, and the speed slider is not available on v4.

## What this means

1. **The break-tag cap is real, and it shortened pauses in the February audio.** The generator used to merge any phrase under four words into the one before it and turn the pause between them into a break tag. Pauses of 4 and 5 seconds before short phrases came out near 3. The generator now merges only across pauses of 3 seconds or less, and only on a model that honors break tags. Every scripted silence is real silence.
2. **Multilingual v2 is still the model to use.** It is the only one that honors the slow speed setting the body section depends on. On v4 the same script ran 19 seconds shorter because the voice cannot be slowed as far.
3. **v4 is worth one listen.** It may simply sound better. If Dan prefers it, pace has to come from the script (more silence) or from time-stretching the audio, because the model will not slow down on request.

## Full renders of the v3 reference script

`scripts/drafts/261204_manifestation_5min_todays_win_v3.md`, voice only, 344 words, 134 s of scripted silence.

| | Multilingual v2 | v4 with `[slowly]` |
|---|---|---|
| Length | 5:02 | 4:43 |
| Opening, words a minute while speaking | 125 | 135 |
| Body | 116 | 134 |
| Closing | 144 | 155 |
| Transcribed back and compared with the script | 344 of 344 words | 344 of 344 words |

The checker's `SPEAKING_WPM` was refit to the Multilingual v2 column (125, 115, 140). It now estimates this script at 5:04 against a real 5:02.

## Short phrases voiced alone

The rule under test: a phrase of one to three words, sent to the model by itself, gets odd intonation. Four phrases were voiced alone and again as part of their sentence, on both models. Pitch movement is the spread between the 5th and 95th percentile of estimated pitch, in semitones. The estimator is crude and makes octave errors, so read large numbers as "something unusual happened," not as a measurement of the voice.

| Phrase | Model | Alone | In its sentence |
|--------|-------|-------|-----------------|
| "Welcome." | Multilingual v2 | 20.3 | 10.6 |
| "You still chose." | Multilingual v2 | 4.1 | 9.2 |
| "Pick one." | Multilingual v2 | 16.8 | 5.0 |
| "Just arrive." | Multilingual v2 | 3.5 | 4.1 |
| "Welcome." | v4 | 4.9 | 9.6 |
| "You still chose." | v4 | 4.5 | 7.5 |
| "Pick one." | v4 | 27.3 | 7.7 |
| "Just arrive." | v4 | 3.8 | 7.0 |

Every phrase was transcribed back correctly on both models, so nothing is garbled. Two of four isolated phrases on Multilingual v2 and one of four on v4 show a pitch swing far outside what the same words get inside a sentence. That is consistent with the February finding: it does not happen every time, and that is the problem, because a render cannot be trusted without listening.

**Conclusion: keep the four-word rule on both models.** It matters more on v4, where the generator cannot rescue a short phrase by merging it. This conclusion rests on a pitch estimate and no human listening. The sample files below settle it in two minutes.

## Files

Generated audio is not tracked in git. These were made in a cloud session and sent to Dan directly.

- `audio/v3_reference/multilingual_v2/261204_manifestation_5min_todays_win_v3_voice.mp3`
- `audio/v3_reference/v4/261204_manifestation_5min_todays_win_v3_voice.mp3`
- `audio/v3_reference/short_phrase_test/short_phrases_eleven_multilingual_v2.mp3`
- `audio/v3_reference/short_phrase_test/short_phrases_eleven_v4.mp3` (each phrase alone, then in its sentence)

The timing manifests and the short-phrase numbers are tracked beside them as JSON.

## Not done

- No music was mixed in. The approved music bed is not in the repository.
- Nobody has listened to any of this audio. The checks above confirm the words and the timing, not how it sounds.
