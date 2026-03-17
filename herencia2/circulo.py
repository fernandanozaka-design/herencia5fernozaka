#referencia de la clase
from herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, color, radio):
        super().__init__(color)
        #inicializando las propiedades de la clase
        self.radio = radio

    #método STR
    def __str__(self):
        return super().__str__() + " " + str(self.radio)

    #métodos funcionales
    def dibujar(self):
        print("preparando el lienzo")
        print("eligiendo la herramienta de dibujo")
        print("seleccionando el color " + self._color)
        print("dibujando círculo con radio " + str(self.radio))
        print("finalizando el dibujo")