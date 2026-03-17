#referencia de la clase
from herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, color, base, altura):
        super().__init__(color)
        #inicializando las propiedades de la clase
        self.base = base
        self.altura = altura

    #método STR
    def __str__(self):
        return super().__str__() + " " + str(self.base) + " " + str(self.altura)

    #métodos funcionales
    def dibujar(self):
        print("preparando el lienzo")
        print("eligiendo la herramienta de dibujo")
        print("seleccionando el color " + self._color)
        print("dibujando triángulo con base " + str(self.base) + " y altura " + str(self.altura))
        print("finalizando el dibujo")