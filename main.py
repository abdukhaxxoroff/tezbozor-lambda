from data import products

from analytics import *



print("=== TezBozor report ===")

print("1. By price:", names(sort_by_price(products)))

print("2. Top 3 rated:", names(top_rated(products)))

print("3. In stock:", names(in_stock(products)))

print("4. Drinks:", names(by_category(products, "drinks")))

print("5. 10% discount:", discounted(by_category(products, "dairy"), 10))

print("6. Most expensive:", most_expensive(products)["name"],
      "| Cheapest:", cheapest(products)["name"])

print("7. Stock value:", stock_value(products), "UZS")

print("8. Labels:", list(map(lambda p: (p["name"], price_label(p["price"])),
                             products[:4])))

print("9. Low stock:", names(low_stock(products)))

print("10. Category, then price:", names(sort_by_category_then_price(products)))