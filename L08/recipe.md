# Recipe: how the analysis was made

Tool: ChatGPT (free account), one chat, file uploaded to the chat. No paid AI in Excel.
Data: `northstar_2025_synthetic.xlsx` (sheets Sales and Reviews). The same sheets are inside [analysis.xlsx](analysis.xlsx), unchanged.
Checking: every result was compared with numbers computed by code from the same file (see [checks.md](checks.md)).

## Prompts, in order

1. Describe the file (slide 11). Run twice: before and after I fixed the reviews in my data file.

```
Describe this file: what one row is, how many rows, what period, what data problems. Suggest 5 questions a manager would ask. Don't change anything yet.
```

2. Formula in words (slide 13). Result: sheet "Ad return" with SUMIFS formulas and a line chart.

```
Add a sheet "Ad return" to the workbook: by month for Search and Social, revenue, ad spend and revenue per $1 of ads. Use Excel formulas, not pasted numbers. Build a line chart and let me download the .xlsx.
```

3. Returns table (slide 19) and one fix prompt. Result: sheet "Returns" with a heatmap.

```
Compute the return rate metric: returns ÷ orders by region and category for September–December and show it as a heatmap. Add it to the workbook as a new sheet "Returns" with Excel formulas (a pivot-style table), and let me download the .xlsx.
```

```
Fix the Returns sheet: 1) remove the (blank) rows: there are no rows with a blank region in September–December, so 0% there means "no data", not "no returns"; 2) the note in row 19 overwrote a table row, move it below the table; 3) add a column "Sep–Dec" with the return rate for the whole period. Keep Excel formulas and the heatmap. Let me download the .xlsx.
```

4. Review text (slide 19).

```
For the warehouse with the highest return rate, sort the reviews into themes and compare with the other warehouses. Show 5 example reviews.
```

5. Fix the count and make the chart slide-ready (slide 21). Result: `damage_reviews_before.png` and `damage_reviews_after.png` in [charts](charts/README.md).

```
Two fixes, then a chart. 1) Count only reviews that complain about damage; a positive mention like "the packaging was neat" is not a complaint. 2) Use September–December only: N2 vs each other warehouse, show the counts (damage reviews / all reviews). Then build the chart twice and save both as PNG: a default bar chart ("before") and a version for a slide ("after"): the title states the finding, bars sorted, value labels on the bars, no legend and no gridlines, one accent colour for N2, everything else grey. Explain in 3 points what you changed.
```

## Not done yet

The free ChatGPT data-analysis limit ran out after prompt 5 (10 Dec 2026). The next step is prompt 6 (slide 28). It gives the one-page report, the third chart (revenue by month) and the Python script for next month's file:

```
Build a one-page report for a manager in Word: the question, 3 charts (revenue by month, ad return, N2 complaints), 3 findings and one point on "what this data does not prove". And give me a short Python script that builds the same 3 charts from next month's file.
```
