# HW4 QA: Observations

Every image was checked against a checklist, not "by eye"

**Character anchors:** round black-framed glasses, bright yellow jacket with grey stripes on both sleeves, square dark-green thermal backpack, black cargo trousers, bright orange sneakers

**Also checked:** the same face, light stubble, short black hair with fade, no text and no logos

## 1. Naive prompt: a new person every time

| | 01_free_a | 01_free_b |
|---|---|---|
| Face | about 30, full beard | about 20, no beard |
| Helmet | no | yes |
| Jacket | yellow | black with reflective stripes |
| Backpack | blue, Foodora-like logo | turquoise, Wolt logo |
| City | British-style street | European street with neon |

- Without "Generate an image:" Gemini did not even draw. It answered with text tips. A vague prompt lets the model decide everything
- The model added real brand logos (Wolt, Foodora-like) that nobody asked for. Third-party trademarks are a red zone, so "No brand names, no logos" is needed

## 2. Same prompt in two tools: Gemini vs ChatGPT

| Check | Gemini (2 runs) | ChatGPT (2 runs) |
|---|---|---|
| 5 anchors | ✅ all | ✅ all |
| Light stubble | ⚠️ barely visible | ✅ clearly visible |
| Plain background | ⚠️ a floor in run a / ✅ run b | ✅ both |
| No logos, no text | ✅ | ⚠️ small emblem or label on the jacket chest |
| Detail | good | higher (pockets, seams, shoes) |

- Both tools kept all 5 anchors
- Each tool drew a different face: Gemini a rounder face, ChatGPT a narrower face
- The structured prompt in 2 runs of the same tool gave almost the same person. The naive prompt gave 2 different people

## 3. Final scenes (master: 02_sheet_gemini_a)

| Check | Scene 1 rain | Scene 2 door | Scene 3 park |
|---|---|---|---|
| Face as in master, light stubble | ✅ | ✅ | ✅ |
| Glasses, hair with fade | ✅ | ✅ | ✅ |
| Yellow jacket with stripes | ✅ | ✅ | ✅ |
| Dark-green backpack | ✅ | ✅ | ✅ on the bench |
| Black cargo trousers | ✅ | ⚠️ partly visible | ⚠️ look like joggers |
| Orange sneakers | ✅ | ⚠️ out of frame | ✅ |
| No text | ✅ | ❌ door number "87" | ✅ |
| Camera and light as asked | ✅ 16:9, wet street, but light rain | ✅ 35mm | ✅ 85mm, bokeh, autumn |

## 4. Bugs found: wrong reference image

**Bug 1: the naive image was attached instead of the master sheet**

- Result: all 3 scenes showed the bearded man from `01_free_a`, although the prompt said "light stubble"
- Scene 1 also copied the street from the reference (buses, a PHARMACY sign)
- With the correct master the same prompts gave the right face (A/B test: only the reference changed)
- Conclusion: the reference image is stronger than the text. A reference with a scene also transfers the scene, so the master sheet must be on a plain background

**Bug 2: a ChatGPT sheet was used for scene 1**

- Result: a narrower face and a hood that hid the hair anchor
- With the Gemini master the face matched scenes 2 and 3
- Conclusion: one character = one master sheet for all scenes

Prevention: check the reference thumbnail before sending, rename downloaded files right away (Gemini names them `Gemini_Generated_Image_xxx`)

## 5. Targeted edit: diff check

Input `03_scene2_door`, edit "remove only the number 87", output `04_edit_scene2`

| Check | Result |
|---|---|
| Number "87" removed | ✅ |
| Composition, door, walls, steps | ✅ the same |
| Courier, backpack, paper bag | ✅ the same |
| Lighting and camera angle | ✅ the same |
| Faces | no visible drift found by eye |

One defect was fixed by one targeted edit, not by a new generation

## 6. Limits

The Gemini free daily image limit was reached after about 11 images. The edit was done in ChatGPT. It did not break consistency, because the edit works on the finished scene and does not draw a new person

## Takeaways

1. Structure beats freeform: 6 slots + 5 anchors gave the same person, the naive prompt gave a random one
2. The reference image beats the text, so the reference must be the right one and neutral
3. One master sheet per character, do not mix sheets from different tools
4. Check every image against a checklist. A failed item is fixed by a targeted edit, not a reroll
5. In the final scene 1 the positive phrase "plain unbranded shop windows" gave no shop signs. This was one run, not a controlled test
