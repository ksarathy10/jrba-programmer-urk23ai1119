# Billing Bug Report

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
| 1 | `round_up_kg` | Parcels with decimal weights were charged less than their actual weight. | The `int()` function removed the decimal portion instead of rounding the weight up. | Replaced `int()` with `math.ceil()` and maintained the minimum weight of 1 kg. | The `test_weight_boundaries` test showed that a parcel weighing 4.01 kg was calculated as 4 kg instead of 5 kg. |
| 2 | `chargeable_weight` | The billing calculation considered the smaller weight instead of the larger one. | The `min()` function selected the lower value between actual and volumetric weight. | Changed `min()` to `max()` so the higher weight is considered before rounding. | The `test_larger_weight` test used a 2 kg parcel measuring 40 x 30 x 20 cm. Its volumetric weight was 4.8 kg, but the function returned 2 kg instead of 5 kg. |
| 3 | `parse_amount` | The system failed to process amounts containing commas. | After removing the currency prefix, the comma remained in the string, causing `int()` to raise an error. | Removed the currency prefix, commas and unnecessary spaces before converting the value into an integer. | The `test_legacy_amounts` test produced a `ValueError` when processing `Rs 1,250`. After the correction, the function successfully returned 1250. |
| 4 | `discount_percent` | Customers who reached the discount limits did not receive the correct discount. | The `>` operator ignored amounts that were exactly equal to the specified threshold. | Replaced `>` with `>=` and checked the higher discount limit first. | The `test_discount_boundaries` test showed that Rs 5,000 received 0% instead of 5%, while Rs 20,000 received 5% instead of 10%. |
| 5 | `add_line` | Parcel details from an earlier invoice appeared in a newly created invoice. | The default list was shared between function calls because Python reused the same list object. | Changed the default argument to `None` and created a new list whenever one was not provided. | The `test_independent_invoices` test showed that adding VPS1001 and VPS1002 separately resulted in both IDs appearing in the second invoice. After the correction, each invoice contained only its own parcel. |
| 6 | `invoice_total` | The invoice subtotal, discount, GST and final amount were calculated incorrectly. | The loop started from index 1, which caused the first invoice item to be skipped. | Changed the loop to start from index 0 using `range(len(lines))`. | The `test_invoice_totals` test used amounts of Rs 3,000 and Rs 2,500, but the function calculated only Rs 2,500. After correction, the subtotal became Rs 5,500 and the final amount after discount and GST was Rs 6,165. |

## Testing

Run the following command from the repository root directory to verify the corrected functions:

```bash
python -m pytest tests/test_vps.py -v
```
