# HW10: Open Models: Granite 8B on a Mac vs ChatGPT

**Task:**
1. Run an open model locally (3–9B at Q4).
2. Give it 3 work tasks and the same tasks to a cloud model.
3. Measure speed and memory, and check correctness.
4. Decide where such a model should run.

All data is synthetic. Date: 18 Dec 2026.

## Files

| File | What it is |
|---|---|
| [results.md](results.md) | 3 tasks: prompts, answer key, local vs ChatGPT answers |
| [speed.png](speed.png) | LM Studio screenshot with tok/s for each task |
| [decision.md](decision.md) | Decision card: API / laptop / Pod / Serverless |

## Setup

| | |
|---|---|
| App | LM Studio 0.4.31 (classic app, not Bionic) |
| Model | `ibm-granite/granite-4.2-8b-GGUF`, Q4_K_S, 5.09 GB, licence Apache-2.0. LM Studio showed "Full GPU Offload Possible" |
| Computer | MacBook Pro 14" (2021), Apple M1 Pro, 16 GB, macOS 26.6.2 |
| Cloud | ChatGPT Free |
| Settings | Think off in both tools, a new chat for each task |

## Results

| Task | Local Granite 8B | ChatGPT |
|---|---|---|
| 1. Ticket → JSON | ✅ 19.00 tok/s, about 4 s | ✅ about 1 s |
| 2. Free-delivery rules | ✅ correct, ⚠️ 3,267 tokens of reasoning, about 3 min, leaked `</think>` | ✅ about 1 s |
| 3. Bug report from a log | ⚠️ invented "code is valid", 20.35 tok/s, about 8 s | ✅ about 1 s |

![Speed in LM Studio](speed.png)

## Memory

Activity Monitor, with the model loaded and then ejected:

| | Model loaded | Model ejected | Difference |
|---|---|---|---|
| Wired Memory | 7.11 GB | 2.55 GB | **4.56 GB** |
| Memory Used | 13.84 GB | 10.03 GB | 3.81 GB |
| Memory pressure | yellow | green | |

- The model process (`llama-server`) itself showed only 2.46 GB. On Apple Silicon the weights given to the GPU are counted as Wired Memory, so I measured the model by comparing memory before and after ejecting it.
- The result is about 4.6 GB, close to the file size (5.09 GB) and below the "file × 1.25" rule of thumb (about 6.4 GB).
- Chrome, Teams and Zoom were open at the same time, so the Mac was already using swap.

## Conclusion

- **A local 8B model works for simple QA tasks.** Its answers were correct, 19–20 tok/s is comfortable for short answers, it costs $0 per token, and no data leaves the Mac.
- **Its answers still need checking.** It invented a fact in the bug report and ignored the output format in task 2: it showed long reasoning and a `</think>` tag even with Think off. That one correct answer cost about 3 minutes.
- **ChatGPT was faster and more accurate** on all 3 tasks, but the data goes to the vendor.
- **Choice:** laptop for real logs and customer data, API for synthetic or approved data. Pod and Serverless are not needed at this volume. See [decision.md](decision.md).
