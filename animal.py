
class Animal:
    def __init__(self, name: str):
        self.name = name

    def eat(self, food: str) -> str:
        return self.name + ' eats ' + food + '!'
