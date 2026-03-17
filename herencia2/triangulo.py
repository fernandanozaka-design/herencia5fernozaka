from herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        
        self.base = base
        self.altura = altura

    
    def __str__(self):
        return super().__str__() + " " + str(self.base) + " " + str(self.altura)

   
    def dibujar(self):
        print("dibujando triangulo")
        
    def establecercolor(self):
        print("estableciendo color")
        
    def obtenercolor(self):
        print("obteniendo color del triangulo")