# HW8 AI for Data Analysis: answer to Anna

Task (lesson slide 30): answer the commercial director's e-mail with a pack you can send to a manager: how did sales go this year, and what should we check next? This folder is the analysis pack.

Status: **partly done, agreed with the lecturer.** The free ChatGPT data-analysis limit ran out on 10 Dec 2026. Not done yet: `report.docx`, the revenue-by-month chart and the Python script. They all come from prompt 6 (slide 28), see [recipe.md](recipe.md).

Tool: ChatGPT (free account), one chat. Data: synthetic, no real people or companies. The lecturer's `northstar_2025_EN.xlsx` was not shared, so I made my own synthetic file with the same structure as the lesson slides (sheets Sales and Reviews, 1,261 sales rows, 357 reviews, the same kinds of traps). Because I made it, I could check every AI number against the true values.

## Files

| File | What it is | Status |
|---|---|---|
| [analysis.xlsx](analysis.xlsx) | the workbook from ChatGPT: Sales and Reviews (data), Ad return (SUMIFS formulas + line chart), Returns (formula table + heatmap) | ✅ |
| [northstar_2025_synthetic.xlsx](northstar_2025_synthetic.xlsx) | the input data file | ✅ |
| [checks.md](checks.md) | the 60-second check, every AI mistake found, "what this data does not prove" | ✅ |
| [recipe.md](recipe.md) | all prompts in order | ✅ prompts, script not yet |
| Charts (below) | ad return, returns heatmap, N2 complaints before / after | ✅ 3 of 4, revenue by month not yet |
| `report.docx` | one page for the manager | ❌ not yet |

## Findings so far (numbers checked by code)

1. **Advertising:** Search earns about $5 per $1 of ads all year. Social earns about $4 in January–June and about $2 from July: spend in the second half is up 186%, revenue only 44%.
2. **Returns:** warehouse N2 has 25–30% returns every month from September, other warehouses about 5%.
3. **Reviews:** in September–December, 60% of N2 reviews (27 of 45) complain about damaged parcels, at other warehouses 4–9%.

What to check next: packaging and handling at N2 (and link reviews to returned orders), and what changed in the Social campaigns in July.

Not proven by this data: that packaging damage caused the N2 returns. Reviews are not linked to orders (see [checks.md](checks.md)).

## Charts

All charts are made by ChatGPT from [analysis.xlsx](analysis.xlsx). Numbers checked in [checks.md](checks.md).

### 1. Ad return by month, Search vs Social

Sheet "Ad return" opened in Google Sheets. The formula bar shows the SUMIFS formula behind the cell.

![Ad return by month](ad_return.png)

### 2. Return rate heatmap, region × category, September–December

Sheet "Returns" after the fix prompt. The North rows are red: 7–13% for September–December, other regions about 5%.

![Returns heatmap](returns_heatmap.png)

### 3. N2 damage complaints, September–December: before and after

Before (default chart):

![Damage complaints, before](damage_before.png)

After (slide-ready: the title states the finding, sorted, value labels, no legend or gridlines, N2 in one accent colour):

![Damage complaints, after](damage_after.png)
