# Checks: 60 seconds + "what this data does not prove"

Data: [northstar_2025_synthetic.xlsx](northstar_2025_synthetic.xlsx), a synthetic file I made with Claude from lesson slides 4–10 and 20: the same columns, 1,261 sales rows, 357 reviews and the same kinds of traps. Because I made the file, I know the true numbers. Every AI number below was checked against values computed by code (pandas) from the same file, and the AI workbook was recalculated (LibreOffice) to read the formula results.

## 1. The 60-second check (slide 22)

1. **Rows before and after.** Sales has 1,261 rows. One row is an exact duplicate (2025-03-19, Social / Home / W1), so 1,260 rows after removing it. The AI formulas (Ad return, Returns) use all 1,261 rows, so the duplicate is still inside: Social March revenue is +$1,482.5 and ad spend +$383 too high. Revenue per $1 stays 3.87, so the conclusion does not change.
2. **One point against the source.** Ad return, Social, July: revenue $51,300.00, ad spend $25,769, revenue per $1 = 1.99. The same in the AI workbook and in my code. All 12 months × 2 channels match to the cent. Returns sheet: all 16 region × category cells match.
3. **Percent of what.** N2 return rate is 13.8% for the whole year, but about 5% in January–August and 25–30% in September–December. N2 damage reviews are 42% of all N2 reviews for the year, but 60% (27 of 45) for September–December. A number without its period and base is misleading.

## 2. What the AI got right, wrong or missed

Right:
- Run 1 of prompt 1 found all 4 planted traps: the duplicate row, the date stored as text, zeros in ad_spend for Email and Organic, the blank region.
- All formulas are real (SUMIFS), not pasted numbers.
- All 5 example reviews in prompt 4 exist in the file and come from N2. No invented quotes.
- Warehouse return rates (N2 13.82%, others 4.90–5.13%) and average stars (2.49 vs 3.64) are exact.

Wrong or missed:

| # | Step | What happened | Fix |
|---|---|---|---|
| 1 | Prompt 1, run 1 | Besides the traps, it found 2 real flaws in my first data version: 2 duplicate reviews and only 26 different review texts | I regenerated the reviews (357 unique). The Sales sheet did not change |
| 2 | Prompt 1, run 2 (same prompt, fixed file) | Did not mention the zeros in ad_spend and did not say that 10/05/2025 can be 10 May or 5 October. Run 1 did both | Different runs find different things, so compare runs |
| 3 | Prompt 2 | `IFERROR(…,0)` shows 0 instead of an error when ad spend is 0 | Not a problem for Search and Social (no zeros), noted |
| 4 | Prompt 3 | "(blank)" region rows showed 0%. There are no blank-region rows in September–December, so 0% meant "no data", not "no returns". The note text overwrote a table row | One fix prompt: blank rows removed, note moved, Sep–Dec column added. All 16 values then matched |
| 5 | Prompt 4 | Counted "mentions" of packaging, so praise like "the packaging was neat" counted as damage: other warehouses 13.8% instead of about 6%. Used the whole year, so the N2 autumn problem was diluted | Fix prompt: damage complaints only, September–December. Result N2 27/45 = 60%, others 4–9%, exactly my count |
| 6 | Prompt 5 | The slide chart shows counts, not shares, while warehouses have 22–45 reviews | Labels "27 / 45" help; shares would be fairer |

Prompt 1, two runs:

![Prompt 1, two runs](check_prompt1_two_runs.png)

Prompt 4 and the fix:

![Prompt 4 and the fix](check_prompt4_fix.png)

## 3. What this data does not prove

Plausible but not proven: **"Packaging damage at warehouse N2 caused the jump in returns."** The data shows two things at the same time: N2 returns are 25–30% every month from September, and 60% of N2 autumn reviews are about damage. But reviews are not linked to orders or returns, so we cannot see why each order was returned. ChatGPT itself pointed this out in prompt 4.

Also not proven:
- "Social ads stopped working in July." The data shows revenue per $1 fell from about 4 to about 2, because spend went up by 186% (second half vs first) while revenue went up only 44%. It does not show why: audience, prices or tracking.
- "Cutting Social spend in half saves money without losing revenue." That is a scenario, not a forecast (slide 23). It needs a test with a control group.
