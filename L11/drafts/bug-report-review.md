# Bug report review: test_checkout_with_promo_code

Source of facts: `test-log.txt`. Draft reviewed: `draft-bug-report.md`. Method: review-bug-report skill and its checklist.

## Findings

| # | Field | Draft says | Log says | Log line |
|---|---|---|---|---|
| 1 | Title | "Checkout fails with 500 when the promo code is expired" | The log never says the promo code is expired. The code `WINTER10` was accepted: `200 OK, discount 10%`. The cause is **not in the log**. | 8, 9 |
| 2 | Environment | production | stage | 3 |
| 3 | Build | shop-web 4.8.0 | shop-web 4.8.1 | 4 |
| 4 | Step 2 response | 200 OK | 200 OK, discount 10% (the draft leaves out that the discount was applied) | 8 |
| 5 | Step 3 response | No status given | 500 Internal Server Error | 9 |
| 6 | Expected result | 200 OK, the order is created | `expected status 201`. The log does not say "the order is created"; that part is **not in the log**. | 10 |
| 7 | Retry | not retried | Retried once: `Retry 1: same result (500 Internal Server Error)` | 11 |

Fields that match the log: Browser (line 5), Test (line 6), Step 1 (line 7), the endpoint and body of Steps 2 and 3 (lines 8, 9), and Actual result (lines 9, 10).

## Corrected bug report

**Title:** test_checkout_with_promo_code: POST /api/v1/orders returns 500 Internal Server Error instead of 201

**Environment:** stage

**Build:** shop-web 4.8.1

**Browser:** Chromium (headless)

**Test:** tests/test_checkout.py::test_checkout_with_promo_code

**Steps:**
1. POST /api/v1/cart/items {"sku": "SKU-1001", "qty": 2} → 200 OK (passed)
2. POST /api/v1/cart/promo {"code": "WINTER10"} → 200 OK, discount 10% (passed)
3. POST /api/v1/orders {"payment": "card"} → 500 Internal Server Error (failed)

**Expected result:** status 201

**Actual result:** 500 Internal Server Error at Step 3 (`AssertionError: expected status 201, got 500`)

**Retry:** retried once, same result (500 Internal Server Error)

**Context from the log:**
- Run: nightly regression, run ID R-1217, 17 December 2026, 02:00 (Asia/Tashkent).
- In the same run, `tests/test_checkout.py::test_checkout_without_promo_code` passed, and its Step 3 returned 201 Created.

## Open questions

- Why does the order request fail? The cause is unknown: the log has no server error, stack trace or response body for the 500.
- Is `WINTER10` expired or otherwise special? Unknown. The log shows it was accepted with a 10% discount.
- Does the failure happen with other promo codes, SKUs or payment methods? Unknown.
- Does it happen on builds other than shop-web 4.8.1, or in environments other than stage? Unknown.
- When did this test last pass? Unknown.
- Are there request IDs or server logs for run R-1217 that a developer could check? Unknown.
