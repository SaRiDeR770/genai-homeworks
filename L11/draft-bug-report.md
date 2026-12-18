# Bug report draft

**Title:** Checkout fails with 500 when the promo code is expired

**Environment:** production

**Build:** shop-web 4.8.0

**Browser:** Chromium (headless)

**Test:** tests/test_checkout.py::test_checkout_with_promo_code

**Steps:**
1. POST /api/v1/cart/items {"sku": "SKU-1001", "qty": 2} → 200 OK
2. POST /api/v1/cart/promo {"code": "WINTER10"} → 200 OK
3. POST /api/v1/orders {"payment": "card"}

**Expected result:** 200 OK, the order is created

**Actual result:** 500 Internal Server Error

**Retry:** not retried
