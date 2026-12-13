def final_order_total(order_total, vat_rate=0.20):
    """Apply the discount or delivery rule, add VAT and return the final total.

    Over 100: take 10% off. Under 50: add 5.00 delivery. Otherwise no change.
    """
    if order_total > 100:
        net = order_total * 0.90
    elif order_total < 50:
        net = order_total + 5.0
    else:
        net = order_total
    return round(net * (1 + vat_rate), 2)
