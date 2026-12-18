# Decision card: where to run the model

**Task:** short QA routine work. Triage a support ticket into JSON, check orders against simple rules, and draft a bug report from an autotest log. A human reviews every answer.

**Data boundary first:** real tickets and test logs can contain customer data, so they may be processed only inside the company or in an approved service. Everything in this homework is synthetic.

| Option | Fits when | My measurements and estimates | Verdict |
|---|---|---|---|
| **API** (ChatGPT, Gemini) | The data may leave the company: synthetic, public or approved | About 1 s per answer, all 3 tasks correct, no invented facts | ✅ For synthetic or approved data: best quality and speed |
| **Laptop** (LM Studio, Granite 8B Q4) | The data must stay on the machine; low volume | 19–20 tok/s. Task 2 took about 3 min because of long reasoning. One invented fact in task 3. About 4.6 GB of memory. $0 per token | ✅ For data that must not leave the machine. Use it for drafts only, with a human check and short output rules |
| **Pod** (Runpod, rented GPU) | Steady, high volume on approved external infrastructure | RTX 4090 Community at $0.34/h is billed even when idle: about $245 a month if it runs 24/7 | ❌ My volume is a few requests a day, and the data is not approved for external infrastructure |
| **Serverless** (Runpod) | Rare bursts of requests on approved external infrastructure | You pay for cold start, execution and the idle tail | ❌ Same data-boundary problem. I don't need it at this volume |

**My choice:**
- **Laptop** for anything with real test logs or customer data.
- **API** for synthetic or approved data, where quality and speed matter more.

**What I compare on:** the cost of an **accepted** result, not the price per token. On the laptop, task 2 was correct but used 3,267 tokens for a two-line answer, and task 3 needed a human correction.
