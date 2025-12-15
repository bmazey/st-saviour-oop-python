from animal import Animal
from mammal import Mammal
from reptile import Reptile
from platypus import Platypus

if __name__ == '__main__':

    # isinstance
    perry = Platypus('Perry', 0)
    print(perry.eat('shrimp'))
    print(perry.sleep())

    assert perry.warm_blooded
    assert perry.venomous

    assert isinstance(perry, Animal)
    assert isinstance(perry, Mammal)
    assert isinstance(perry, Platypus)

    iggy = Reptile('Iggy')
    print(iggy.sleep())

    assert isinstance(iggy, Animal)
    assert isinstance(iggy, Reptile)
