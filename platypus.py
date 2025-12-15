from mammal import Mammal

class Platypus(Mammal):
    def __init__(self, name: str, eggs: int):
        super().__init__(name)
        self.eggs = eggs
        self.venomous = True

    def lay_egg(self) -> None:
        self.eggs += 1

    def hatch(self) -> None:
        if self.eggs > 0:
            self.eggs -= 1
