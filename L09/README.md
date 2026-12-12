# HW9 Claude Ecosystem and Artifacts: two things of different types

Task (lesson slide 21): make two things of different types: 1) a deck or a document on a work or study topic, 2) a dashboard, diagram or coach from your own anonymised data. Hand in 2 prompts, 2 links or screenshots and one fix you asked for after checking.

Tool: claude.ai, Free plan, model Sonnet 5.5 (Medium). Made on 12 Dec 2026. No real company or people names.

## 1. Slides: How to Check an AI Answer Before You Trust It

Type: Slides (5 slides). Exported PDF: [slides_check_ai_answer.pdf](slides_check_ai_answer.pdf)

Prompt:

```
Make a 5-slide deck for new QA interns: how to check an AI answer before you trust it. Cover: count the rows before and after, check one number against the source, ask "percent of what", look for invented facts, never paste personal data. One short example on each slide.
```

![Slides](slides.png)

Check:

| Check | Result |
|---|---|
| All 5 points, one per slide, each with an example | ✅ |
| Numbers in the examples | ✅ arithmetic is right (500 − 412 = 88). Claude said itself that the example numbers are made up, so they are illustrations, not real data |
| Personal data | ✅ none |
| Format | ⚠️ no title slide, the deck starts with "Check 1 of 5". Claude pointed this out itself and offered to add one |

## 2. Diagram: how failed autotests are triaged

Type: diagram, from my own work process (the same process as in my HW1), anonymised.

Prompt:

```
Draw a diagram of how failed autotests are triaged in a QA team (anonymised, no company or people names): a nightly regression of 994 autotests (Python, Playwright, pytest, Allure) → failed tests are grouped by error → each failed test is re-run once → each group is classified as bug, flaky, test data or environment → only "bug" groups get a draft bug report written by an LLM → a QA engineer confirms each group → a Jira bug is created only after the QA engineer clicks Create. Show who does each step: script, ML classifier, LLM or QA engineer.
```

![Diagram before the fix](diagram_before.png)

Check:

| Check | Result |
|---|---|
| Lanes: script, ML classifier, LLM, QA engineer | ✅ |
| Steps and their order as in the prompt | ✅ |
| Draft report only for "bug" groups | ✅ |
| Where non-bug groups go (not in my prompt) | ✅ Claude said it made an assumption: it sent them to QA confirmation. That matches my process |
| After "Confirm groups" | ❌ every group goes to "Click Create → Jira bug created", so flaky, test data and environment groups would also become Jira bugs. Claude's own text under the diagram says the opposite ("non-bug groups never get one") |

## The fix I asked for

```
Fix one thing: only bug groups may reach "Click Create". After "Confirm groups", confirmed bug groups go to "Click Create → Jira bug created"; confirmed flaky, test data and environment groups go to a separate end box "No Jira bug: fix the test, data or environment". Keep everything else the same.
```

![Diagram after the fix](diagram_after.png)

Result: ✅ only bug groups reach "Click Create"; the other groups go to "No Jira bug". Everything else stayed the same. A small point left: the arrow to "No Jira bug" has no label.

By mistake I first sent the fix in a new chat. There Claude said it could not see any diagram and asked me to paste it, instead of drawing one from memory.

## Sharing

Both artifacts stay private ("Only you"). I hand in screenshots and the PDF instead of a public link, because a public link is a publication (lesson slide 20).
