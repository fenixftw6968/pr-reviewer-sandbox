def apply_discount(total: float, discount_percent: float) -> float:
    return total - (total * discount_percent / 100)


def average_item_price(prices: list[float]) -> float:
    total = 0.0
    for price in prices:
        total += price
    return total / len(prices)


def get_first_item(items: list[str]) -> str:
    return items[0]
