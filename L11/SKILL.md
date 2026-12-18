---
name: review-bug-report
description: Check a draft bug report against the autotest log it was written from, list every mismatch with the log line, and write a corrected draft. Use when asked to review or fix a bug report draft against a test log.
---

# Review a bug report draft against an autotest log

## Inputs
- The draft bug report, for example draft-bug-report.md.
- The autotest log, for example test-log.txt. The log is the only source of facts.

## Steps
1. Read the log and note its line numbers.
2. Check every field of the draft against the log, using checklist.md in this folder.
3. For each field, decide: matches the log, contradicts the log, or not in the log.
4. List every mismatch in a table: field, what the draft says, what the log says, log line.
5. If the draft claims something the log does not contain (for example a cause of the failure), mark it "not in the log". Remove it from the corrected draft, or write "unknown". Do not guess.
6. Write the corrected bug report using only facts from the log.
7. Save the result to drafts/bug-report-review.md. Do not change the input files.

## Output: drafts/bug-report-review.md

### Findings
| # | Field | Draft says | Log says | Log line |
|---|---|---|---|---|

### Corrected bug report
Title, Environment, Build, Browser, Test, Steps (with the status of each step), Expected result, Actual result, Retry.

### Open questions
Anything a developer would need that the log does not answer.
