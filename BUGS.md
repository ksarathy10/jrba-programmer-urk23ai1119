# Billing bug worksheet

The observations below come from automated pytest runs by Codex. Review each change and replace the final column with your own debugging observations before submission.

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | round_up_kg | 4.01 kg gave 4 kg | int truncates the fraction | math.ceil | Review test_weight_boundaries |
| 2 | chargeable_weight | 2 kg actual and 4.8 kg volumetric gave 2 kg | min selected the smaller weight | max before rounding | Review test_larger_weight |
| 3 | parse_amount | Rs 1,250 raised ValueError | int received a comma | Remove commas before conversion | Review test_legacy_amounts |
| 4 | discount_percent | 5000 and 20000 received 0% and 5% | Strict greater-than excluded equality | Use >= for each minimum | Review test_discount_boundaries |
| 5 | add_line | The second invoice contained both parcels | Default list shared across calls | Create a list when lines is None | Review test_independent_invoices |
| 6 | invoice_total | Subtotal was 2500 instead of 5500 | Loop started at index 1 | Start at index 0 | Review test_invoice_totals |
