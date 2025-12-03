class Cake:
    def __init__(self, frosting: bool, sprinkles: bool, layers: int, flavor: str, candles: int):
        self.frosting = frosting
        self.sprinkles = sprinkles
        self.layers = layers
        self.flavor = flavor
        self.candles = candles
        self.slices = 8
        self.ingredients = ['eggs', 'flour', 'water', 'sugar', 'butter', 'vanilla']
    
    def eat(self) -> str:
        if self.slices > 0:
            self.slices -= 1
            return "You eat a slice of the cake."
        else:
            return "No more slices left!"
    
    def bake(self) -> str:
        return f'baking a {self.flavor} cake with {self.layers} layers at 425 degrees.'
    
    def add_ingredient(self, ingredient: str) -> str:
        self.ingredients.append(ingredient)
        return f'added {ingredient} to the cake.'