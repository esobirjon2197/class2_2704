
# 3-m
class Transport:
    def __init__(self, model):
        self.model = model

    def harakat(self):
        print("Harakatlanmoqda", end=" ")

class Mashina(Transport):
    def harakat(self):
        super().harakat()
        print("Mashina yurmoqda")

m1 = Mashina("Damas")
m1.harakat()


# 4-m
class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif

    def info(self):
        print("kitob nomi chiqaradi")

class Darslik(Kitob):
    def info(self):
        super().info()
        print("Bu darslik")

d1 = Darslik("O'tkan kunlar", "aggdafg")
d1.info()
