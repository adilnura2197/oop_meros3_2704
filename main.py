#20
class Film:
    def __init__(self, nomi):
        self.nomi = nomi

    def korsatich(self):
        print("Film boshlandi", end=" ")


class Multfilm(Film):
    def korsatich(self):
        super().korsatich()
        print(", Multfilm boshlandi")


f1 = Film("Avatar2")
m1 = Multfilm("Mr.Bean")

f1.korsatich()
m1.korsatich()


#21
class Yozuvchi:
    def __init__(self, ism):
        self.ism = ism

    def yozish(self):
        print("Yozmoqda", end=" ")


class Shoir(Yozuvchi):
    def yozish(self):
        super().yozish()
        print(", She'r yozmoqda")


y1 = Yozuvchi("Abdulla Qodiriy")
s1 = Shoir("G'afur G'ulom")

y1.yozish()
s1.yozish()
