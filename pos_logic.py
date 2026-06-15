DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


def calculate_total(order):
    total = 0
    for item in order:
        total += item["price"] * item["quantity"]
    return total
