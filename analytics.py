def sort_by_price(products):
    return list(sorted(products, key=lambda x: x['price']))

def top_rated(products, n=3):
    return sorted(products, key=lambda x: x['rating'], reverse=True)[:n]

def in_stock(products):
    return list(filter(lambda x: x['stock'] > 0,products))

def by_category(products, category):
    return list(filter(lambda x: x['category']==category, products))

def names(products):
    return  list(map(lambda x: x["name"], products))

def discounted(products, percent):
    return list(map(lambda x: (x['name'], x['price'] * (100-percent)//100), products))

def most_expensive(products):
    return max(products, key=lambda x: x['price'])

def cheapest(products):
    return min(products, key=lambda x: x['price'])

def stock_value(products):
    return sum(map(lambda x: x['price'] * x['stock'], products))

price_label = lambda x: "cheap" if x< 30_000 else "expensive"

def low_stock(products, limit=10):
    return list(filter(lambda x: 0 < x['stock'] < limit, products))
    
def sort_by_category_then_price(products):
    return sorted(products, key=lambda x: (x['category'], x['price']))
