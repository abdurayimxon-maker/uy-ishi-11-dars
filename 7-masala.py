def filter_drinks(products):
    result = []
    
    for product in products:
        if product['narx'] < 10000 and product['tur'] == 'ichimlik':
            result.append(product)
    
    return result

products = [
    {'nom': 'Cola', 'narx': 9000, 'tur': 'ichimlik'},
    {'nom': 'Non', 'narx': 3000, 'tur': 'ovqat'},
    {'nom': 'Suv', 'narx': 5000, 'tur': 'ichimlik'}
]

print(filter_drinks(products))