#вариант 4
class burger:
    def __init__(self):
        # Дефолтные значения остаются на случай, если какой-то метод не вызовут
        self.size, self.meat, self.cheese, self.sauce = "M", "Говядина", 1, "Классический"

    def __str__(self):
        return f"Бургер {self.size} -> Котлета: {self.meat}, ломтиков сыра: {self.cheese}, Соус: {self.sauce}"

class Burgerbilder:
    def __init__(self): 
        self.burger = burger()
        
    def set_size(self, size: str):
        self.burger.size = size
        return self  

    def set_meat(self, meat: str):
        self.burger.meat = meat
        return self

    def set_cheese(self, cheese: int):
        self.burger.cheese = cheese
        return self

    def set_sauce(self, sauce: str):
        self.burger.sauce = sauce
        return self
        
    def build(self) -> burger: 
        return self.burger
