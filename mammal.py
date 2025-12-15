from animal import Animal

class Mammal(Animal):
    def __init__(self, name: str):
        super().__init__(name)
        self.warm_blooded = True
        self.hair = True

    def sleep(self) -> str:
        return self.name + ' sleeps ... zZzZz'
