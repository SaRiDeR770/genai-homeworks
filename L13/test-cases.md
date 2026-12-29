# Demo Shop test cases

Site under test: http://127.0.0.1:8013 (local training site, synthetic data).
Test account: username `demo`, password `demo123` (test values for this site only).
Every case starts from a fresh session: open http://127.0.0.1:8013/#/reset first.

## TC-01 Sign in with valid credentials
Preconditions: Fresh session.
Steps:
1. Enter username `demo` and password `demo123`.
2. Click "Sign in".
Expected:
- The page heading is "Catalog".
- The header shows "Signed in as demo".

## TC-02 Sign in with a wrong password
Preconditions: Fresh session.
Steps:
1. Enter username `demo` and password `wrong-pass`.
2. Click "Sign in".
Expected:
- The message "Invalid username or password" is shown.
- The page heading is still "Sign in".

## TC-03 Add two products to the cart
Preconditions: Fresh session, signed in as `demo`.
Steps:
1. On the Catalog page click "Add to cart" for "Mug".
2. Click "Add to cart" for "T-shirt".
Expected:
- The header shows "Cart (2)".

## TC-04 Apply promo code SAVE10
Preconditions: Fresh session, signed in as `demo`.
Steps:
1. On the Catalog page click "Add to cart" for "Notebook" ($40.00).
2. Click "Add to cart" for "T-shirt" ($20.00).
3. Open the cart.
4. Enter promo code `SAVE10` and click "Apply".
Expected:
- Subtotal is $60.00.
- Discount is -$6.00 (10% of the order).
- Total is $54.00.

## TC-05 Remove a product from the cart
Preconditions: Fresh session, signed in as `demo`.
Steps:
1. On the Catalog page click "Add to cart" for "Mug".
2. Click "Add to cart" for "T-shirt".
3. Open the cart and click "Remove" for "Mug".
Expected:
- "Mug" is no longer in the cart.
- The header shows "Cart (1)".
- Subtotal is $20.00.

## TC-06 Checkout
Preconditions: Fresh session, signed in as `demo`, one product in the cart.
Steps:
1. Open the cart and click "Checkout".
2. Click "Place order".
Expected:
- Checkout works correctly.

## TC-07 Product details page
Preconditions: Fresh session, signed in as `demo`.
Steps:
1. On the Catalog page open "Sticker pack".
Expected:
- The page shows the name "Sticker pack".
- The page shows "Price: $3.00".
