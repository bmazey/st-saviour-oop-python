from order import Order


from dog import Dog

if __name__ == '__main__':

    bluey = Dog('Bluey', True)

    lassie = Dog('Lassie', False)

    print('Lassie has this many legs: ' + str(lassie.legs))
    print('Bluey has this many legs: ' + str(bluey.legs))

    print(lassie.horrible_accident())

    print('Lassie has this many legs: ' + str(lassie.legs))

    # imagine we're at a drive-thru
    # my_order = Order()
    # my_order.add_item('toasted vanilla latte')
    # my_order.add_item('chocolate croissant')
    # my_order.add_item('strawberry banana parfait')
    # my_order.price = 30.17

    # jolibee = Order()
    # jolibee.add_item('honey bbq fried chicken tenders 6pc')
    # jolibee.add_item('spaghetti')
    # jolibee.add_item('XL sprite')
    # jolibee.price = 35.24

    # print('starbucks order: ' + str(my_order))
    # print('jolibee order: ' + str(jolibee))

    # print('combination order: ' + str(my_order + jolibee))
