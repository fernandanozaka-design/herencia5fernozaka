from herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.base = base
        self.altura = altura

    def __str__(self):
        return super().__str__() + " base: " + str(self.base) + " altura: " + str(self.altura)

    def dibujar(self):
        print(f"Dibujando triángulo con base {self.base} y altura {self.altura}")

