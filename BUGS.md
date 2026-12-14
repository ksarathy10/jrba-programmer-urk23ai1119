# Billing bug report

AI-assisted draft by ChatGPT Codex for independent review.

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | `round_up_kg` | Fractional kilograms were undercharged. | `int()` drops the fractional part. | Use `math.ceil()` and keep the 1 kg minimum. | `test_weight_boundaries` returned 4 kg for 4.01 kg. The expected charge was for 5 kg. |
| 2 | `chargeable_weight` | The lighter weight determined the price. | `min()` selected the smaller of the two weights. | Use `max()` before rounding up. | `test_larger_weight` used a 2 kg parcel measuring 40 x 30 x 20 cm. Its volumetric weight was 4.8 kg, so the result should have been 5 kg. The function returned 2 kg. |
| 3 | `parse_amount` | Reading a comma-separated amount stopped billing. | Removing the currency prefix left a comma in the string passed to `int()`. | Strip the prefix, commas and surrounding spaces before conversion. | `test_legacy_amounts` raised `ValueError` on `Rs 1,250`. After the fix it returned 1250. |
| 4 | `discount_percent` | Customers at either threshold received too little discount. | The strict comparison `>` excluded the minimum itself. | Use `>=` and check the higher threshold first. | `test_discount_boundaries` showed that Rs 5,000 received 0% and Rs 20,000 received 5%. The rules require 5% and 10% respectively. |
| 5 | `add_line` | A new invoice included a previous customer's parcel. | Python created the default list once and reused it across calls. | Default to `None` and create a fresh list only when needed. | `test_independent_invoices` added VPS1001 and VPS1002 in separate calls without supplying a list. The second invoice contained both IDs instead of only VPS1002. |
| 6 | `invoice_total` | The subtotal, discount, GST and final amount were wrong. | The loop started at index 1 and skipped the first line. | Start at index 0 with `range(len(lines))`. | `test_invoice_totals` added Rs 3,000 and Rs 2,500. The subtotal was only Rs 2,500. Including both lines produced Rs 5,500 before discount and Rs 6,165 after discount and GST. |

Run `python -m pytest tests/test_vps.py -v` from the repository root to check the corrected functions.
