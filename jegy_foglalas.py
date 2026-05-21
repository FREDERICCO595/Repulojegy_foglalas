import uuid

class JegyFoglalas:

    def __init__(self, utas_nev, jarat):
        self.foglalas_id = str(uuid.uuid4())[:5]
        self.utas_nev = utas_nev
        self.jarat = jarat

    def __str__(self):
        return (
            f"Foglalás ID: {self.foglalas_id} | "
            f"Utas: {self.utas_nev} | "
            f"Járat: {self.jarat.jaratszam} | "
            f"Célállomás: {self.jarat.celallomas} | "
            f"Ár {self.jarat.jegyar} Ft"
        )