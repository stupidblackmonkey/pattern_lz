# Вариант 4
class Light:
    def __init__(self):
        self.is_broken = False

    def on(self): 
        if self.is_broken:
            print("o noo лампа сгорела!")
        else:
            print("Свет включен.")
            
    def offff(self): 
        print("Свет выключен.")
        
    def break_lamp(self):
        self.is_broken = True

class comand:
    def __init__(self, light: Light, action: str):
        getattr(light, action)()
