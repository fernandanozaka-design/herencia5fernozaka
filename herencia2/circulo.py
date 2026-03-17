
from herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
       
        self.radio = radio

    
    def __str__(self):
        return super().__str__() + " " + str(self.radio)

   
    def dibujar(self):
        print("dibujando circulo")
        
    def establecercolor(self):
        print("estableciendo color")
        
    def obtenercolor(self):
        print("obteniendo color del circulo")