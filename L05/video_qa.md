# HW5 Video QA: acceptance review

Every clip was reviewed against the slide 18 checklist, frame by frame (1–2 frames per second) and by listening to the audio

1. Hands and objects in contact: no merging or vanishing
2. Text and numbers: readable and stable
3. Face and clothes: match the reference
4. Motion: speed and direction
5. First frame: matches the approved one
6. Shot joins: light and colour match

## Shot 1: pickup (2 takes, same prompt)

| Check | Take 1 | Take 2 |
|---|---|---|
| 1. Hands and bag | ✅ takes the bag with one hand, it stays in his hand | ✅ the bag is clearly in his hand at 3 s and 7 s |
| 2. Text | ⚠️ an EXIT sign appears (readable) | ✅ |
| 3. Face and clothes | ✅ | ✅ |
| 4. Motion | ✅ takes the bag, turns, walks to the exit | ✅ same |
| 5. First frame | ✅ | ✅ |
| Extra objects | ✅ | ⚠️ another person appears at the right edge at ~7 s |
| **Audio** | ❌ the courier says "Here is your delivery order", the line belongs to the barista | ❌ the same error |

Selected for the final: take 2

**Defect: wrong speaker.** The prompt had no dialogue. Veo 3.1 generates audio by itself, invented a line and gave it to the wrong person. The error repeated in both takes, so it is stable, not random

**Fix in editing:** the audio of shot 1 is muted in `final.mp4`, so the wrong line is not in the final video

## Shot 2: ride

| Check | Result |
|---|---|
| 1. Hands and objects | ✅ hands on the handlebars |
| 2. Text | ⚠️ shop signs in the background have unreadable letters (from ~4 s) |
| 3. Face and clothes | ✅ glasses, yellow jacket with stripes, dark-green backpack, orange sneakers |
| 4. Motion | ✅ pedals forward, wheels spin forward, water splashes from puddles |
| 5. First frame | ✅ |
| Camera | ✅ tracking alongside |
| Audio | ✅ rain and bicycle only, no speech (as asked) |

## Shot 3: delivery

| Check | Result |
|---|---|
| 1. Hands and bag | ✅ the bag passes from his hands to hers at ~4.5 s, no merging seen |
| 2. Text | ✅ no text (the door number was removed in L04) |
| 3. Face and clothes | ✅ |
| 4. Motion | ✅ hands over the bag; then he turns and walks away (not asked, but logical) |
| 5. First frame | ✅ |
| Camera | ✅ static |
| Audio | ✅ the courier says "Here is your order, enjoy!", the woman says "Thank you!" |

**The audio fix works:** when the lines were written in the prompt with the speaker for each line, the speakers were correct

## Comparison: shot 2 with and without a key frame

Same prompt, the only difference is the key frame (A/B test)

| Check | With key frame (`shot2_ride`) | Without key frame (`shot2_text_only`) |
|---|---|---|
| Face | ✅ our courier | ❌ hood up, face hidden |
| Glasses | ✅ | ❌ not visible |
| Jacket with grey stripes | ✅ | ⚠️ yellow jacket only |
| Dark-green backpack | ✅ | ❌ yellow box backpack |
| Orange sneakers | ✅ | ❌ dark shoes |
| Street | as in the approved frame | a different street, blue hour |
| Motion, camera, audio | ✅ | ✅ |

Without a key frame only the words from the prompt ("yellow jacket", "bicycle", "rain") survived. Everything else the model chose itself, and the courier became a different person. The key frame carries the identity, the prompt only carries the motion

## Shot joins (final.mp4)

| Check | Result |
|---|---|
| 6. Light and colour between shots | ❌ morning cafe → rain at dusk → daylight at the door |

The story has a time-of-day jump. It comes from the key frames: shot 2 reused the L04 rain scene at dusk. It should have been caught at the storyboard step. Fix: a new shot 2 key frame in daylight rain, then one more take (10 credits)

Transitions and timing: ✅ 22.8 s, inside the required 15–25 s

## Takeaways

1. The key frame is what keeps the character the same. Without it the model draws a new courier
2. If the prompt does not say who speaks, the model decides, and it can give the line to the wrong person. Write every line with its speaker, or write "no dialogue"
3. One action per shot worked: no skipped actions in any shot
4. Check continuity (time of day, weather) at the storyboard step, before spending credits
5. Count every billed take: 5 takes = 50 credits for 3 accepted shots
6. A defect that is only in the audio can be fixed in editing, without a new generation
