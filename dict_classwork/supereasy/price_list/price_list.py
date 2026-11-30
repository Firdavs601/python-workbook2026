def total(prices, items):
    res = 0
    for item in items:
        if item in prices:
            res += prices[item]
    return res

def cheapest(prices):
    if not prices:
        return None
    
    best_item = None
    best_price = None
    
    for item, price in prices.items():
        if best_item is None or price < best_price or (price == best_price and item < best_item):
            best_item = item
            best_price = price      
    return best_item


