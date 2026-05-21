from abc import ABC, abstractmethod

class Jarat(ABC):

    def __init__(self, jaratszam, celallomas, jegyar):
        
        if jegyar <= 0:
            raise ValueError("A jegyárnak pozitív számnak kell lennie!")
        
        if jaratszam.strip() == "":
            raise ValueError("A járatszám nem lehet ürse!")
        
        if celallomas.strip() == "":
            raise ValueError("A célállomás nem lehet ürse!")
        
        self.jaratszam = jaratszam
        self.celallomas = celallomas
        self.jegyar = jegyar
    
    @abstractmethod
    def jarat_tipus(self):
        pass

    def __str__(self):
        return f"{self.jaratszam} | {self.celallomas} | {self.jegyar} Ft | {self.jarat_tipus()}"
    
class BelfoldiJarat(Jarat):

        def jarat_tipus(self):
            return "Belföldi"
    
class NemzetkoziJarat(Jarat):

        def jarat_tipus(self):
            return "Nemzetközi"