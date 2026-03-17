
from herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, color, punto1, punto2):
        super().__init__(color)
        #inicializando las propiedades de la clase
        self.punto1 = punto1
        self.punto2 = punto2

    #método STR
    def __str__(self):
        return super().__str__() + " " + str(self.punto1) + " " + str(self.punto2)

    #métodos funcionales
    def dibujar(self):
        print("preparando el lienzo")
        print("eligiendo la herramienta de dibujo")
        print("seleccionando el color " + self._color)
        print("dibujando rectángulo de " + str(self.punto1) + " a " + str(self.punto2))
        print("finalizando el dibujo")

