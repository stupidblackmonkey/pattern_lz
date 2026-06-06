# Вариант 4
from builder import Burgerbilder
from composite import predmet, Papka
from command import Light, comand


if __name__ == "__main__":
    print("патер строителя")
    my_burger = (Burgerbilder()
                 .set_size("XXL")
                 .set_meat("дабл сайз")
                 .set_cheese(3)
                 .set_sauce("острый барбекю")
                 .build())
                 
    print(my_burger)


#КОМПАНОВЩИК

    print("\nпатерн компановщик ")
    root = Papka("Диск")
    sub_papka = Papka("Папка")
    sub_papka.add(predmet("фото.png"))
    root.add(predmet("файл.txt"))
    root.add(sub_papka)
    root.show()


#КОМАНДА

    print("\nпатерн команда")
    slight = Light()
    
    comand(slight, "on")
    comand(slight, "offff")
    
    slight.break_lamp()
    comand(slight, "on")