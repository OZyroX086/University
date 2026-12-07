
import math


# Class asli
class Shekl:
    def masahat(self):
        pass

    def mohit(self):
        pass

    def rasm(self):
        pass


# Class Morabba
class Morabba(Shekl):
    def __init__(self, zel):
        self.zel = zel

    def masahat(self):
        return self.zel * self.zel

    def mohit(self):
        return 4 * self.zel

    def rasm(self):
        for i in range(int(self.zel)):
            print("* " * int(self.zel))


# Class Mostatil
class Mostatil(Shekl):
    def __init__(self, tool, arz):
        self.tool = tool
        self.arz = arz

    def masahat(self):
        return self.tool * self.arz

    def mohit(self):
        return 2 * (self.tool + self.arz)

    def rasm(self):
        for i in range(int(self.arz)):
            print("* " * int(self.tool))


# Class Dayere
class Dayere(Shekl):
    def __init__(self, shoaa):
        self.shoaa = shoaa

    def masahat(self):
        return math.pi * self.shoaa ** 2

    def mohit(self):
        return 2 * math.pi * self.shoaa

    def rasm(self):
        r = max(1, int(self.shoaa))

        for y in range(-r, r + 1):
            for x in range(-2 * r, 2 * r + 1):
                if (x / 2) ** 2 + y ** 2 <= r ** 2:
                    print("*", end="")
                else:
                    print(" ", end="")
            print()


# Barname asli
while True:

    print("\n===== Shekl Haye Hendesi =====")
    print("1. Morabba")
    print("2. Mostatil")
    print("3. Dayere")
    print("0. Khorooj")

    gozine = input("\nGozine morede nazar ra entekhab konid: ")

    if gozine == "1":

        zel = float(input("Zele Morabba ra vared konid: "))

        if zel <= 0:
            print("Andaze bayad bishtar az sefr bashad!")
            continue

        shekl = Morabba(zel)

        print("\n===== Morabba =====")
        shekl.rasm()

        print("Masahat:", shekl.masahat())
        print("Mohit:", shekl.mohit())

    elif gozine == "2":

        tool = float(input("Toole Mostatil ra vared konid: "))
        arz = float(input("Arze Mostatil ra vared konid: "))

        if tool <= 0 or arz <= 0:
            print("Andaze bayad bishtar az sefr bashad!")
            continue

        shekl = Mostatil(tool, arz)

        print("\n===== Mostatil =====")
        shekl.rasm()

        print("Masahat:", shekl.masahat())
        print("Mohit:", shekl.mohit())

    elif gozine == "3":

        shoaa = float(input("Shoae Dayere ra vared konid: "))

        if shoaa <= 0:
            print("Shoaa bayad bishtar az sefr bashad!")
            continue

        shekl = Dayere(shoaa)

        print("\n===== Dayere =====")
        shekl.rasm()

        print("Masahat:", round(shekl.masahat(), 2))
        print("Mohit:", round(shekl.mohit(), 2))

    elif gozine == "0":

        print("Barname be payan resid!")
        break

    else:
        print("Gozine eshtebah ast!")
