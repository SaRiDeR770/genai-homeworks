# HW6 Audio QA: acceptance review

The exported `final_voiced.mp4` was checked by speech-to-text (`transcript.txt`), by a loudness meter and by ear

## 1. Voice comparison (two services)

Same 3 lines, same spoken text, checked with Whisper small

| Key word | Gemini 3.8 Flash TTS (Tavi, Friendly) | Kokoro-82M (am_michael) |
|---|---|---|
| 417 | ✅ "Order 417" | ✅ "Order 417" |
| twelve minutes | ✅ "12 minutes" | ✅ "12 minutes" |
| Timur | ⚠️ written as "Timor" | ⚠️ written as "Timmer" |
| Line lengths | 3.2 s, 2.8 s, 3.5 s (0.6 s pause inside line 3, 0.5 s pause before "still hot") | 3.2 s, 3.3 s, 2.9 s |

Kept: Kokoro. Numbers were equal by speech-to-text; by ear the reviewer preferred Kokoro

## 2. Script vs transcript of the MP4

| Shot | Script (spoken text) | Transcript | Result |
|---|---|---|---|
| 1 | Order four one seven is picked up, still hot. | Order 417 is picked up, still hot. | ✅ (Whisper writes the number as digits) |
| 2 | Rain on the avenue. Timur takes the short route. | Rain on the Avenue, Timmer takes the short route. | ⚠️ name written wrong, OK by ear |
| 3 (scene, Veo) | Here is your order, enjoy! / Thank you! | Here is your order, enjoy! / Thank you! | ✅ expected scene lines from the L05 prompt |
| 3 | Twelve minutes, door to door. Order delivered. | 12 minutes door-to-door, order delivered. | ✅ |

No extra or missing lines. Shot 1 has no stray Veo line because its audio was muted in L05

**"Timur":** speech-to-text spelled the name wrong for both voices, but by ear the name sounds correct in the final video. The name is the hard word of the script: speech-to-text alone is not enough for names, so the ear check decides

## 3. Acceptance checklist (slide 18)

| # | Check | Result |
|---|---|---|
| 1 | Words match the script | ✅ all 3 lines, no extra words (see table above) |
| 2 | Names and numbers by ear | ✅ "four one seven", "Timur", "twelve minutes" sound right |
| 3 | Lines fit their shots | ✅ line 1 at 1.0–4.2 s (shot 0–7.4), line 2 at 8.6–11.9 s (shot 7.4–14.9), line 3 at 19.3–22.2 s (shot 14.9–22.8) |
| 4 | Voice is clear over the background | ✅ by ear; background ducked while the narrator speaks; line 3 placed after the Veo scene lines, no overlap |
| 5 | Loudness and peak meet the target | ✅ −14.3 LUFS (target −14 ± 1), −1.2 dBTP (≤ −1), measured on the MP4 (`loudness_meter.png`) |
| 6 | Rights and label checked | ✅ library voice of an open model (Apache-2.0), Veo audio under Google's terms, no music, no real person's voice; labelled "AI-generated voice" |

## 4. Notes

- Speech rate is 2.5–2.8 words per second, a bit above the 2–2.5 plan. It fits because the lines are short (7–9 words) and each shot has room left
- Shot 1 has no background sound (Veo audio muted in L05). A cafe room tone would make the shot feel more natural
- Whisper writes numbers as digits ("417", "12"), so the script and transcript are compared by meaning, not character by character

## Takeaways

1. Write the spoken text the way it must sound: "four one seven", not "417"
2. Speech-to-text is a good automatic check for words and numbers, but names still need an ear check
3. Place the voice-over around the lines the video model already speaks, or they collide
4. Measure loudness on the exported file, not on the separate tracks
