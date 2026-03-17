from herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, color, radio):
        super().__init__(color)
        self.radio = radio

    def __str__(self):
        return super().__str__() + " radio: " + str(self.radio)

    def dibujar(self):
        print(f"Dibujando círculo con radio {self.radio}")