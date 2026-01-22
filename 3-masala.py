def cheapest_prices(products):
    result = []
    
    for name, prices in products:
        result.append([name, min(prices)])
    
    return result

products = [['Olma', [12000, 11000, 11500]], ['Banan', [13000, 12500]]]
print(cheapest_prices(products))