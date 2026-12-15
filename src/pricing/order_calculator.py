from src.pricing.exceptions import EmptyBasketError

def calculate_bill(items: list, is_takeaway: bool=True, include_bag: bool=False, is_late_night: bool=False) -> dict:
    if not items:
        raise EmptyBasketError("Order can NOT empty.")

    total = 0.0
    vat_total = 0.0
    units_total = 0

    for item in items:
        qty = item.get("quantity", 0)
        price = item.get("price", 0.0)
        category = str(item.get("category", "HOT_FOOD")).strip().upper()

        if qty <= 0 or price < 0:
            raise EmptyBasketError(f"Invalid quantity: ({qty}) or price: ({price})")

        line_net = price * qty
        total += line_net
        units_total += qty
    
        if category == "COLD_FOOD" and is_takeaway:
            line_vat = 0.0
        elif category == "SOFT_DRINK":
            line_vat = (line_net * 0.20) + (0.20 * qty)
        else:
            line_vat = line_net * 0.20

        vat_total += line_vat


    FeeForSmallOrders = 2.00 if total < 10.00 else 0.0

    FeeForBag = 0.0
    if include_bag:
        if units_total <= 4:
            FeeForBag = 0.30
        elif units_total <= 9:
            FeeForBag = 0.60
        else:
            FeeForBag = 0.90

    FeeForLateNight = 2.50 if is_late_night else 0.0

    gross_total = total + vat_total + FeeForSmallOrders + FeeForBag + FeeForLateNight

    return {
        "subtotal": round(total, 2),
        "vat": round(vat_total, 2),
        "SmallOrderFEE": round(FeeForSmallOrders, 2),
        "bagFee": round(FeeForBag, 2),
        "LateOrderFEE": round(FeeForLateNight, 2),
        "total": round(gross_total, 2),
    }