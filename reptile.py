from animal import Animal

class Reptile(Animal):
    def __init__(self, name: str):
        super().__init__(name)
        self.scales = True

    def sleep(self) -> str:
        return self.name + ' sleeps under a rock.'
