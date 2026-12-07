# HW6 Script: voice-over for the L05 courier video (Track B)

Video: `L05` final, 22.8 s, 3 shots

Plan: 2–2.5 words per second, about 1 s of silence at each cut, so up to 12–15 words per 8 s shot

Key words (checked by ear and by speech-to-text): **417**, **Timur**, **twelve minutes**

| Shot | Shot time | Script (what the viewer reads) | Spoken text (what the model reads) | Words | Voice placed at | Background |
|---|---|---|---|---|---|---|
| 1 cafe | 0–7.4 s | Order **417** is picked up, still hot. | Order four one seven is picked up, still hot. | 9 | 1.0–4.2 s | none: Veo audio of shot 1 is muted (wrong speaker, see L05) |
| 2 ride | 7.4–14.9 s | Rain on the avenue. **Timur** takes the short route. | Rain on the avenue. Timur takes the short route. | 9 | 8.6–11.9 s | Veo audio: rain, bicycle |
| 3 door | 14.9–22.8 s | **12 min** door to door. Order delivered. | Twelve minutes, door to door. Order delivered. | 7 | 19.3–22.2 s | Veo audio: street and the two scene lines |

Scene lines from Veo in shot 3 (kept on purpose, written in the L05 prompt): courier "Here is your order, enjoy!", customer "Thank you!" (about 14.9–18.0 s). The voice-over of shot 3 starts after them, so the voices do not overlap

Style instruction (separate from the text): Calm, friendly dispatcher. Medium pace, clear diction. In Google AI Studio the style was set with the preset "Friendly"

Why spoken text differs from the script:

- `417` is an order ID, so digit by digit ("four one seven"), not "four hundred seventeen"
- `12 min` is an abbreviation, so it is written out ("twelve minutes")
