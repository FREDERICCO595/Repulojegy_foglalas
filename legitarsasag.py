from jegy_foglalas import JegyFoglalas

class LegiTarsasag: 

    def __init__(self, nev):
        self.nev = nev
        self.jaratok = []
        self.foglalasok = []

    def jarat_hozzaadas(self, jarat):

        for letezo_jarat in self.jaratok:
            if letezo_jarat.jaratszam == jarat.jaratszam:
                print("Már létezik ilyen járatszám!")
                return
            
        self.jaratok.append(jarat)
        print(f"{jarat.jaratszam} járat sikeresen hozzáadva!")

    def jaratok_listazasa(self):

        if len(self.jaratok) == 0:
            print("Nincenek elérhető járatok!")
            return
        
        print("Elérhető Járatok:")
        for jarat in self.jaratok:
            print(jarat)

    def jarat_kereses(self, jaratszam):

        for jarat in self.jaratok:
            if jarat.jaratszam == jaratszam:
                return jarat
        return None
    
    def jegy_foglalas(self, utas_nev, jaratszam):

        if utas_nev.strip() == "":
            print("Az utas neve nem lehet üres!")
            return
        
        jarat = self.jarat_kereses(jaratszam)

        if jarat is None:
            print("Nincs ilyen járat!")
            return
        
        foglalas_db = 0

        for foglalas in self.foglalasok:
            if foglalas.jarat.jaratszam == jaratszam:
                foglalas_db += 1
        
        if foglalas_db >= 5:
            print("A járat megtelt! Nem lehet több foglalást készíteni.")
            return
        
        foglalas = JegyFoglalas(utas_nev, jarat)
        self.foglalasok.append(foglalas)

        print("Sikeres foglalás!")
        print(foglalas)

    def foglalasok_listazasa(self):

        if len(self.foglalasok) == 0:
            print("Nincsenek foglalások!")
            return
        
        print("Aktuális foglalások:")

        for foglalas in self.foglalasok:
            print(foglalas)
        
    def foglalas_lemondas(self, foglalas_id):

        if foglalas_id.strip() == "":
            print("A foglalas azonosító nem lehet üres!")
            return
        for foglalas in self.foglalasok:
            if foglalas.foglalas_id == foglalas_id:
                self.foglalasok.remove(foglalas)
                print("Foglalás sikeresen törölve!")
                return
        print("Nincs ilyen foglalás")