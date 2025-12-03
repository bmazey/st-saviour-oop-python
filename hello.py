from cake import Cake

if __name__ == '__main__':
    cake = Cake(True, True, 3, 'chocolate', 5)
    print(cake.bake())
    print(cake.eat())