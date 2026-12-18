# Results: 3 work tasks, local model vs cloud

Local: `ibm-granite/granite-4.2-8b-GGUF` (Q4_K_S, 5.09 GB) in LM Studio 0.4.31, MacBook Pro M1 Pro 16 GB, Think off.
Cloud: ChatGPT Free, Think off.
Each task was run once, in a new chat, with the same prompt in both tools. All data is synthetic.

## Summary

| Task | Expected (my answer key) | Local Granite 8B | ChatGPT |
|---|---|---|---|
| 1. Ticket → JSON | Valid JSON, exactly 3 fields, urgency is low / medium / high | ✅ Correct. 72 tokens, about 4 s | ✅ Correct. About 1 s |
| 2. Free-delivery rules | 2001, 2003, 2005, 2006; count 4 | ✅ Correct answer, ⚠️ but 3,267 tokens of visible reasoning, a leaked `</think>` tag and about 3 min | ✅ Correct and short. About 1 s |
| 3. Bug report from a log | Only facts from the log | ⚠️ Invented "when code is valid". 149 tokens, about 8 s | ✅ No invented facts. About 1 s |

Local time = tokens ÷ tok/s from LM Studio, plus time to first token. ChatGPT time was measured by eye.

## Task 1: ticket → JSON

```
Ticket: "The customer cannot reset their password after changing phones."
Return only JSON with three fields: issue, urgency (low/medium/high), next_step.
```

**Local:** `{"issue": "Customer unable to reset password after switching to a new phone", "urgency": "medium", "next_step": "Verify that the customer has received and entered the correct verification code via SMS or email associated with their account; if not, resend the verification code and confirm device association."}`

19.00 tok/s, 72 tokens, 0.66 s to first token.

**ChatGPT:** `{"issue": "Customer is unable to reset their password after changing phones.", "urgency": "medium", "next_step": "Verify the customer's identity, check whether their registered phone number or recovery method needs updating, and provide an alternative password reset process."}`

**Check:** both answers are clean JSON with exactly 3 fields, and urgency comes from the allowed list ✅

## Task 2: free-delivery rules

```
Delivery rules:
- Prime customers in zone CITY get free delivery when the order total is $75.00 or more.
- Any customer in any zone gets free delivery when the order total is $100.00 or more.
- Otherwise delivery is not free.

Orders:
order_id,plan,zone,order_total_usd
2001,Prime,CITY,82.40
2002,Prime,CITY,74.99
2003,Prime,CITY,75.00
2004,Prime,OUTSIDE,88.00
2005,Prime,OUTSIDE,130.00
2006,Basic,CITY,112.00

Which orders get free delivery? Answer with the list of order_ids and the count. Use only the rules above.
```

**Answer key:**

| Order | Result | Reason |
|---|---|---|
| 2001 | Free | Prime CITY, $82.40 ≥ $75 |
| 2002 | Not free | $74.99, one cent below $75 |
| 2003 | Free | Exactly $75.00 |
| 2004 | Not free | OUTSIDE, under $100 |
| 2005 | Free | ≥ $100 |
| 2006 | Free | Basic, but ≥ $100 |

Count: **4**

**Local:** "Order IDs with free delivery: 2001, 2003, 2005, 2006. Count: 4".

18.56 tok/s, **3,267 tokens**, 1.08 s to first token, about 176 s of generation.

- ✅ The answer is correct, and both boundary cases ($75.00 and $74.99) are right.
- ⚠️ Think was off, but the model still wrote several screens of reasoning ("Wait: …" many times) and then a raw `</think>` tag before the answer. The prompt asked only for the list and the count.

**ChatGPT:** "Free delivery orders: 2001, 2003, 2005, 2006. Count: 4 orders", with one line of reason per order ✅

## Task 3: bug report draft from an autotest log

```
Write a short bug report draft from this autotest log. Use only facts from the log; if something is missing, write "unknown". Fields: Title, Environment, Steps, Expected result, Actual result.

Log:
FAILED tests/test_login.py::test_login_with_otp
Environment: stage
Step 1: POST /api/v1/login {"phone": "+000000000"} -> 200 OK
Step 2: POST /api/v1/otp/verify {"code": "111111"} -> 500 Internal Server Error
AssertionError: expected status 200, got 500
Retry 1: same result
```

**Local:**
- Title: "OTP verification returns 500 Internal Server Error **when code is valid**".
- Expected result: "… **with a valid OTP code** should return HTTP status 200 OK".
- Environment, steps and actual result match the log. It added an extra "Retry result" field, but the fact in it comes from the log.
- 20.35 tok/s, 149 tokens, 0.90 s to first token.
- ⚠️ The log never says that code `111111` is valid. The model invented this assumption, and a bug report built on it could send a developer the wrong way.

**ChatGPT:**
- Title: "OTP verification fails with HTTP 500". Environment: stage.
- 4 steps from the log, including the retry. Expected: HTTP 200. Actual: HTTP 500 and the same result on retry.
- ✅ No invented facts.
