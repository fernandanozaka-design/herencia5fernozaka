from herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, color, punto1, punto2):
        super().__init__(color)
        self.punto1 = punto1
        self.punto2 = punto2

    def __str__(self):
        return super().__str__() + " punto1: " + str(self.punto1) + " punto2: " + str(self.punto2)

    def dibujar(self):
        print(f"Dibujando rectángulo de {self.punto1} a {self.punto2}")

