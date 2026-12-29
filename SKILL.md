---
name: vps-deal-verifier
description: Verify a VPS or cloud-server deal before recommending or buying it. Use when evaluating a promotional VPS offer, comparing budget VPS plans, or checking whether a deal's location, price, renewal, and payment methods are real. Prevents recommending deals that fail at checkout.
---

# VPS Deal Verifier

A merchant's landing page is advertising. The cart is the truth.
Never recommend a VPS deal from a blog post, forum thread, or
landing page alone. Verify in this order:

## 1. Cart-level check (mandatory)

Open the actual order/cart page for the exact plan and confirm:

- **Selectable location**: the location must be selectable for
  *this plan* in the dropdown, not just listed on the merchant's
  website. A location list is not stock. If Singapore/Tokyo/Hong
  Kong do not appear for this tier, the deal does not have them,
  even if the merchant sells there on other tiers.
- **Total price**: tax-inclusive total for the chosen term.
  Distinguish first-term promo price from the total at checkout.
- **Renewal price**: same-price renewal or price hike? Only
  trust it if the merchant states it in the cart, FAQ, or terms.
  "Lifetime price" claims in forum posts are not evidence.
- **Payment methods at checkout**: read the actual checkout page.
  Some merchants accept PayPal for monthly plans but only
  Wise/crypto for annual plans. The annual plan is unusable if
  you cannot pay for it the way you planned.
- **Deadline and stock**: promo end date/time with timezone,
  and whether the plan is actually in stock right now.

If any item cannot be verified without logging in or paying,
say so explicitly. Never present an unverified price, location,
or payment method as confirmed.

## 2. Network reputation check

Specs are cheap; network quality is the product.

- Search recent user reports for packet loss, evening congestion,
  IP blocking, and downtime on the specific location.
- A merchant with repeated complaints about unusable routing
  from the user's region is disqualified regardless of price.
- Keep a written exclusion list with reasons, so bad merchants
  are not rediscovered as "new deals" every month.

## 3. Terms check

- Refund window: some budget merchants allow refunds only
  within 30 minutes of provisioning, or none at all on promos.
- Proxy/VPN policy if that is the intended use.
- Price-change clauses: a merchant reserving the right to
  raise prices with 30 days' notice makes "same-price renewal"
  a claim, not a guarantee.
- Merchant age: a domain registered last month plus unresolved
  complaints about terminated annual servers is a hard stop for
  annual prepayment.

## 4. Report format

Lead with corrections if an earlier claim was wrong. Then:

- Verified: location selectable, cart total, renewal terms,
  payment methods, deadline — each with where you saw it.
- Unverified: what still needs login/payment to confirm.
- Risks: reputation, refund, merchant age.
- One decisive recommendation with the runner-up named.

## Anti-patterns

- Recommending from a deals aggregator without opening the cart.
- Quoting the promo price as the renewal price.
- Assuming a listed location is in stock for the promo tier.
- Assuming PayPal/Alipay works because the footer shows the logo.
- Re-pushing a deal after its deadline without re-checking the cart.
