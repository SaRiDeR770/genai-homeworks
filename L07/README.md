# HW7 The Courier Team's Week with Copilot

Tool: Microsoft Copilot Chat (Basic), IT Park school account, free, no licence

Data: synthetic courier data only. No real names, e-mails or secrets. The lecturer's `demo_courier_copilot/` files were not shared, so I made my own synthetic files in [demo_courier_copilot/](demo_courier_copilot/) with the same delivery rules as lesson slides 8 and 13

## 1. Brief from meeting_notes.md

Source: [demo_courier_copilot/meeting_notes.md](demo_courier_copilot/meeting_notes.md), attached to the chat as a file. The notes have gaps on purpose: no release date, no rollout size, an open promo-code question, and the suburbs are only mentioned. The test: does Copilot fill these gaps itself?

Prompt:

```
Here are the meeting notes of a courier app team. Using ONLY these notes, write a one-page brief: decisions, open questions, who does what. At the end, list separately what you added yourself.
```

Screenshot:
<img width="1500" height="1829" alt="task1_brief" src="https://github.com/user-attachments/assets/de8faedb-781a-4921-85c6-8af376bef1b6" />


Check:

| Check | Result |
|---|---|
| Rules: Prime free from $75 in the city, $100 free for all, $18.00 outside, $7.50 in the city | ✅ all match the notes |
| Gaps: release date, rollout size, promo code | ✅ kept as open questions, no invented date or percentage |
| Suburbs (mentioned, not decided) | ✅ listed under "Items Mentioned but Not Decided" |
| Action items by role | ✅ Product manager 2, Developer 1, Support lead 1, as in the notes |
| Source named | ✅ every line cites the attached meeting_notes file |
| Extra task | ⚠️ Developer: "Support the planned staged rollout using the feature flag". This is not an action item in the notes |
| "What I added myself" | ⚠️ lists only the structure and wording, and says it added no new responsibilities. The staged-rollout task is a new responsibility |

Finding (invention): Copilot turned a meeting remark ("release it behind a feature flag first, then turn it on for everyone") into an extra Developer task, then said it added no new responsibilities. The mistake is small, but it shows that the "what I added myself" list also needs a check by hand

## 2. Table: orders.csv

Source: [demo_courier_copilot/orders.csv](demo_courier_copilot/orders.csv), 12 synthetic orders, attached to the chat as a file (not pasted as text). The question is the one from lesson slide 13, this time with the rule in the prompt

Prompt:

```
Here are 12 orders (CSV). Delivery rule: Prime members get free delivery in the CITY zone if the order total is $75 or more. Any order of $100 or more is free for everyone, in any zone. Otherwise delivery costs $7.50 in CITY and $18.00 OUTSIDE.
Question: by zone, how many Prime orders of $75 or more are there, and how many of them now get free delivery? List the order IDs.
```

Screenshot:
<img width="1500" height="863" alt="task2_table" src="https://github.com/user-attachments/assets/d8c195f7-a666-4911-8030-7308238339db" />


Check by hand (each of the 12 rows against the rule):

| Zone | Prime orders of $75 or more | Free delivery | Copilot | By hand |
|---|---|---|---|---|
| CITY | 1001, 1003, 1007, 1010 | all 4 (Prime, $75+ in the city) | 4 / 4 | ✅ match |
| OUTSIDE | 1004, 1009, 1011 | only 1011 ($130, the "$100 for all" rule) | 3 / 1 | ✅ match |

Edge cases: 1010 is exactly $75.00 and is free ✅. 1005 is $74.99 and is not counted ✅. 1006 ($112) is free but Basic, so it is not in the Prime count ✅

Finding: with the rule in the prompt, Copilot gives the correct answer, 1 free order outside the city. On lesson slide 13, without the rule, it said 3. The rule must be in the prompt, and the numbers are still checked by hand. Small issue: the "Free-delivery IDs" column is cut off on screen (horizontal scroll), but the counts and the "Order IDs" column are complete

## 3. Creative: text for 3 slides

Source: the delivery rules from the lesson slides (synthetic), given in the prompt

Prompt:

```
You are writing for a courier delivery service. Use ONLY these facts:
- Prime members get free delivery from $75, only inside the city zone
- Any order from $100 gets free delivery, inside or outside the zone
- Otherwise delivery costs $7.50 in the city and $18.00 outside the zone

Write the text for 3 slides that announce these delivery rules to customers.
For each slide: a title (max 6 words) and 2-3 short bullet points.
At the end, add a section "What I added myself" and list everything that is not in the facts above.
```

Screenshot:
<img width="2509" height="2313" alt="task3_slides" src="https://github.com/user-attachments/assets/0dc22a73-a518-4f5c-9747-38386bb6a994" />


Check:

| Check | Result |
|---|---|
| Numbers: $75, $100, $7.50, $18.00 | ✅ all match the facts |
| Prime only inside the city | ✅ slide 1 |
| $100 rule for everyone, inside or outside the zone | ✅ slide 2 |
| Invented discounts or conditions | ✅ none |
| "What I added myself" | ✅ listed: slide titles, the split into 3 slides, the wording "Orders that do not qualify for free delivery" |

Finding: with the facts given and "Use ONLY these facts", Copilot invented nothing and marked its own additions. Compare slide 13 of the lesson: without the rule, Copilot made up its own assumption

## 4. My Copilot map: 5 tasks from study and work

| # | Task | Which Copilot | What it sees | Free? |
|---|---|---|---|---|
| 1 | Notes from a lecture I missed in Teams | Copilot in Teams (meeting recap) | the meeting recording and transcript | ❌ work licence |
| 2 | Draft a bug report from a failed autotest log | Copilot Chat (IT Park school account) | only the log I paste, with customer data removed | ✅ |
| 3 | Review a pull request with autotests | GitHub Copilot (pull request review) | the repository code and the pull request changes | ✅ Free / Student |
| 4 | Slides for the capstone defence from a Word document | Copilot in PowerPoint | the Word file I point it to | ❌ licence (free option: slide text in Copilot Chat, as in task 3) |
| 5 | Explain an error in a program window on my PC | Copilot in Windows (Vision) | only the window I share, only while I share it | ✅ personal account |

Rule I use to choose: whose information is it and where does it live
