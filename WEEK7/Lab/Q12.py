def items_purchased(stock,money):
    can_afford = []

    for i in stock:
        if stock[i] <= money:
            can_afford.append(i)

    return can_afford

store = {"Water": 1.19, "Bread": 2.99, "Apple": 0.99, "Banana": 0.59, "Milk": 3.49}
wallet = 10.00
print(items_purchased(store, wallet))