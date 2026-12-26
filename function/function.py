shopping_cart_total = 0
items = {
    "item1000" : {"name": "Black T Shirt", "price": 100,"quantity":100},
    "item1001" : {"name": "Blue Jeans", "price": 200,"quantity":50},
    "item1002" : {"name": "White Sneakers", "price": 300,"quantity":30},
    "item1003" : {"name": "Red Hat", "price": 50,"quantity":20},
    "item1004" : {"name": "Green Scarf", "price": 75,"quantity":15},    
    "item1005" : {"name": "Yellow Belt", "price": 40,"quantity":25},
    "item1006" : {"name": "Purple Gloves", "price": 60,"quantity":10},
    "item1007" : {"name": "Orange Socks", "price": 30,"quantity":50},   
    "item1008" : {"name": "Brown Wallet", "price": 80,"quantity":40}, 
    "item1009" : {"name": "Gray Jacket", "price": 150,"quantity":20},
    "item1010" : {"name": "Black Shoes", "price": 250,"quantity":15}
}
# Dictionary to store items added to the shopping cart with their quantities
shopping_cart_dic = {
}


def add_to_card(item_id):
    global shopping_cart_total
    global shopping_cart_dic
    if(item_id in items):
        shopping_cart_total += items[item_id]["price"]
        if item_id in shopping_cart_dic:
            shopping_cart_dic[item_id] += 1         
        else:
            shopping_cart_dic[item_id] = 1

        items[item_id]["quantity"] -= 1
        return True
    return False
        
add_to_card("item1000")
   

print("Total amount: "+str(shopping_cart_total))
print("Shopping cart contents: "+str(shopping_cart_dic))









