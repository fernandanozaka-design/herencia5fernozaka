from herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, nombre, punto1, punto2):
        super().__init__(nombre)
        
        self.punto1 = punto1
        self.punto2 = punto2

    def __str__(self):
        return super().__str__() + " " + str(self.punto1) + " " + str(self.punto2)

    def dibujar(self):
        print("dibujando rectangulo")
        
    def establecercolor(self):
        print("estableciendo color")
        
    def obtenercolor(self):
        print("obteniendo color del rectangulo")