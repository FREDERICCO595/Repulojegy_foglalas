from jarat import BelfoldiJarat, NemzetkoziJarat
from legitarsasag import LegiTarsasag

try:
    # Előre feltöltött adatok
    legitarsasag = LegiTarsasag("WizzAir")

    j1 = BelfoldiJarat("B101", "Denbrecen", 150000)
    j2 = BelfoldiJarat("B102", "Pécs", 12000)
    j3 = NemzetkoziJarat("N201", "London", 55000)

    legitarsasag.jarat_hozzaadas(j1)
    legitarsasag.jarat_hozzaadas(j2)
    legitarsasag.jarat_hozzaadas(j3)

    legitarsasag.jegy_foglalas("Kiss Péter", "B101")
    legitarsasag.jegy_foglalas("Nagy Anna", "B101")
    legitarsasag.jegy_foglalas("Tóth Béla", "B102")
    legitarsasag.jegy_foglalas("Szabó Lili", "N201")
    legitarsasag.jegy_foglalas("Varga Márk", "N201")
    legitarsasag.jegy_foglalas("Kovács Júlia", "B102")

except Exception as hiba:
    print("Hiba történt az indulás során:", hiba)

while True:

    print("===== REPÜLŐJEGY FOGLALÁSI RENDSZER =====")
    print("1 - Járatok listázása")
    print("2 - Jegy foglalása")
    print("3 - Foglalás lemondása")
    print("4 - Foglalások listázása")
    print("5 - Kilépés")

    valasztas = input("Válassz egy menüpontot: ")

    if valasztas == "1":
        legitarsasag.jaratok_listazasa()

    elif valasztas == "2":
        try:
            utas_nev = input("Add meg az utas nevét: ")
            jaratszam = input("Add meg a járatszámot: ")

            legitarsasag.jegy_foglalas(utas_nev, jaratszam)
        
        except Exception as hiba:
            print("Hiba történt:", hiba)
    
    elif valasztas == "3":
        try:
            legitarsasag.foglalasok_listazasa()
            foglalas_id = input("Add meg a törlendő foglalás ID-ját: ")
            legitarsasag.foglalas_lemondas(foglalas_id)

        except Exception as hiba:
            print("Hiba történt:", hiba)

    elif valasztas == "4":
        legitarsasag.foglalasok_listazasa()

    elif valasztas == "5":
        print("Kilépés...")
        break

    else: print("Érvénytelen menüpont!")