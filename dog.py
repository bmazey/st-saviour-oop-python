




class Dog:
    def __init__(self, name: str, tail: bool):
        self.name = name
        self.tail = tail
        self.legs = 4

    def horrible_accident(self):
        if self.legs > 0:
            self.legs -= 1
        return f'{self.name} the dog was in a horrible accident and now has {self.legs} legs!'

    