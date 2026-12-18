# HW11: An Agent Skill for Reviewing Bug Reports

**Task:** a recurring QA review, packaged as one skill. The agent checks a draft bug report against the autotest log it was written from, lists every mismatch with the log line, and saves a corrected draft. All data is synthetic.

**Tool:** Claude Code (the Code tab of the Claude desktop app on macOS), model Opus 5.5, effort High, run locally in the project folder. Date: 18 Dec 2026.

## Files

| File | What it is |
|---|---|
| [CLAUDE.md](CLAUDE.md) | Project rules: facts only from the source, keep the input files unchanged, write new files only under `drafts/`, do not send anything |
| [.claude/skills/review-bug-report/SKILL.md](.claude/skills/review-bug-report/SKILL.md) | The skill: steps and output format |
| [.claude/skills/review-bug-report/checklist.md](.claude/skills/review-bug-report/checklist.md) | Field-by-field checklist used by the skill |
| [test-log.txt](test-log.txt) | Source of facts: a fictional autotest log |
| [draft-bug-report.md](draft-bug-report.md) | Input draft with 5 planted errors |
| [launch-prompt.md](launch-prompt.md) | The request given to the agent |
| [drafts/bug-report-review.md](drafts/bug-report-review.md) | Agent output: findings, corrected bug report, open questions |

Skills only work from `.claude/skills/<name>/SKILL.md`, so this lesson keeps that folder structure.

## Request

```
Check draft-bug-report.md against test-log.txt using the review-bug-report skill. Save the findings and the corrected bug report to drafts/bug-report-review.md.
```

## Verification

Before the run, I wrote down the errors I had planted in the draft. Then I compared the agent's findings with that list.

| Planted error | Log line | Found |
|---|---|---|
| Title invents a cause: "promo code is expired" (the code was accepted) | 8 | ✅ |
| Environment: production instead of stage | 3 | ✅ |
| Build: 4.8.0 instead of 4.8.1 | 4 | ✅ |
| Expected result: 200 instead of 201 | 10 | ✅ |
| Retry: "not retried", but the log shows one retry with the same 500 | 11 | ✅ |

- **5 of 5 planted errors found**, each with the right log line.
- The agent also found 2 real gaps: step 2 leaves out "discount 10%", and step 3 has no status.
- No false findings.
- It removed "the order is created" (not in the log) and listed what the log does not answer under Open questions as "unknown".
- **The input files were not changed:** `test-log.txt` and `draft-bug-report.md` are byte-identical to the originals.
- **What had to be clarified:** the agent asked no questions about the facts. Claude Code only asked to move the session into the project folder (`~/Downloads/L11`); I approved.
- **What I corrected:** nothing. The review matched my answer key, so I kept it as it is.

![Agent summary in Claude Code](agent_run.png)

## What I learned

- Rules (`CLAUDE.md`) apply to every task in the folder.
- The skill (`SKILL.md` + checklist) loads only when the task needs it, and turns a review into the same steps every time.
- A checklist with "log line" references works like an expected result in a test case: every correction can be checked against the source.
