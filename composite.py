# Вариант 4
class predmet:
    def __init__(self, name: str):
        self.name = name

    def show(self, ind: str = ""):
        print(f"{ind} {self.name}")

class Papka:
    def __init__(self, name: str):
        self.name = name
        self.children = []

    def add(self, item):
        self.children.append(item)
        return self

    def show(self, ind: str = ""):
        print(f"{ind} {self.name}")
        for i in self.children:
            i.show(ind + "  ")
