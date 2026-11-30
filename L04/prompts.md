# HW4 Prompts (Track B: Delivery Courier)

Date: 2026-11-30, times are approximate (UTC+5)

Tools: Gemini app (free), ChatGPT (free)

Character: fictional courier, no real person

## 1. Naive prompt

Tool: Gemini, 2 separate new chats, ~14:03

The first run was only `food courier cycling in the rain`. Gemini answered with text tips for couriers, no image. So "Generate an image:" was added

```
Generate an image: food courier cycling in the rain
```

Output: `images/01_free_a.jpeg`, `images/01_free_b.jpeg`

## 2. Master character sheet

Tool: Gemini (2 runs) and ChatGPT (2 runs), the same prompt, ~14:05–14:09

```
Generate an image: Character reference sheet on a plain light grey background: the same young man
food delivery courier shown four times in a row - front view, three-quarter view,
side profile, back view - full body, standing neutral pose.
Fixed appearance: about 25 years old, Central Asian, short black hair with a short
fade, light stubble, round black-framed glasses, bright yellow waterproof jacket
with reflective grey stripes on both sleeves, black cargo trousers, bright orange
sneakers, square dark-green thermal backpack.
Studio photography, clean even lighting. No brand names, no logos, no text.
```

Output: `images/02_sheet_gemini_a.jpeg`, `images/02_sheet_gemini_b.jpeg`, `images/02_sheet_chatgpt_a.png`, `images/02_sheet_chatgpt_b.png`

Master chosen: `02_sheet_gemini_a.jpeg` (Gemini sheets had no logos, ChatGPT sheets had a small emblem on the jacket chest)

## 3. Scenes

Tool: Gemini, a new chat for every scene, reference attached: `02_sheet_gemini_a.jpeg`, ~14:15–14:25

**Scene 1: rain, 16:9**

```
Generate an image. Use the attached character sheet as identity reference.
The same courier (same face, round black-framed glasses, short black hair with fade,
bright yellow jacket with grey reflective stripes on both sleeves, square dark-green
thermal backpack, black cargo trousers, bright orange sneakers) is riding a city
bicycle through a rainy evening street with wet cobblestones reflecting warm lights
from plain unbranded shop windows. Medium shot, 50mm lens, motion blur in background.
Realistic photography. Horizontal 16:9. No brand names, no logos, no text.
```

**Scene 2: doorstep handover**

```
Generate an image. Use the attached character sheet as identity reference.
The same courier (same face, round black-framed glasses, short black hair with fade,
bright yellow jacket with grey reflective stripes on both sleeves, square dark-green
thermal backpack, black cargo trousers, bright orange sneakers) hands a plain brown
paper food bag to a smiling customer at the open door of an apartment building,
daylight. Medium shot, 35mm lens. Realistic photography. No brand names, no logos, no text.
```

**Scene 3: park break**

```
Generate an image. Use the attached character sheet as identity reference.
The same courier (same face, round black-framed glasses, short black hair with fade,
bright yellow jacket with grey reflective stripes on both sleeves, black cargo
trousers, bright orange sneakers) sits on a park bench during a break, holding a
paper cup of tea, his square dark-green thermal backpack on the bench next to him,
autumn afternoon light. Portrait shot, 85mm lens, f/1.8, soft background bokeh.
Realistic photography. No brand names, no logos, no text.
```

Output: `images/03_scene1_rain.jpeg`, `images/03_scene2_door.jpeg`, `images/03_scene3_park.jpeg`

Failed runs, kept as evidence (same prompts, wrong reference attached):

| File | Reference that was attached |
|---|---|
| `03x_wrongref_scene1.jpeg`, `03x_wrongref_scene2.jpeg`, `03x_wrongref_scene3.jpeg` | `01_free_a.jpeg` (naive image) |
| `03x_wrongref_scene1_chatgpt.jpeg` | ChatGPT character sheet |

## 4. Targeted edit

Tool: ChatGPT (Gemini daily image limit was reached), input: `03_scene2_door.jpeg`, ~14:28

```
Edit this photo. Remove only the number "87" from the door so the door is plain.
Keep everything else exactly the same: courier, customer, paper bag, door, walls,
lighting and camera angle.
```

Output: `images/04_edit_scene2.png`
