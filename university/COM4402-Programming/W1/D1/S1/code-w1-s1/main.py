def display_menu():
    print('----SHOPPING CART MENU----')
    options = [
        "display avaliable products",
        "display cart",
        "add products to cart" ,
        'remove products from cart',
        "checkout",
        "exit",
    ]
    for i, option in enumerate(options):
        print(f'{i+1}. {option}')

def clear_space():
    input("\n\nPress ENTER to continue...")
    print("\n\n")

# create an inventory
products = [
    ('apple', 1.50),
    ('banana', 2.00),
    ('carrots', 2.80),
    ('orange', 2.50),
    ('mango', 1.07),
]

def display_available_products():
    print('----AVAILABLE PRODUCTS MENU ----')
    for fruit, price in products:
        print(f" {fruit} : {price}")
    clear_space()




#create a cart
cart = [
    ('apple',1.50, 2),
    ('banana', 2.00, 3)
]

def display_cart(cart):
    if main_menu_option == '2':
        print('----CART----')
        for fruit, price, quantity in cart:
            print(f'{fruit}: {price:.2f}, {int( quantity)}')
    clear_space()


def add_product_to_cart():
    # ask user for details like cart, fruits, price, quantity
    # cart.append((fruits, price, quantity))
    # add_fruit_to_cart(cart, 'carrots',2.80, 2)
    pass



#
def remove_fruit_from_cart(cart, fruit, option):
    pass
#     if option == '4':
#         print('product removed from cart')
#         for product in cart:
#             if product[0] == fruit:
#                 cart.remove()
#                 break

def checkout():
    print('----CHECKOUT----')
    print('checkout summary')
    for fruit, price, quantity in cart:
        print(f'{fruit}:{price:.2f} X {int(quantity)}')
        total = 0
        for fruit, price, quantity in cart:
            total += price * quantity
        print('TOTAL:', total)
        print('Thanks for shopping !')


main_menu_option = None
while main_menu_option != '6':
    display_menu()
    main_menu_option = input("Enter number to choose an option: ")

    if main_menu_option == '1':
        display_available_products()
    elif main_menu_option == '2':
        display_cart(cart)
    elif main_menu_option == '3':
        add_product_to_cart()
    elif main_menu_option == '4':
        # remove prodcut function
        pass
    elif main_menu_option == '5':
        checkout()
        # checkout
        pass
    elif main_menu_option == '6':
        # EXIT - break from while loop
        print("Option 6: EXIT chosen!")
        break











