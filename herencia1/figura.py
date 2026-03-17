class Figura:
    def __init__(self, color):
        self._color = color

    def get_color(self):
        return self._color

    def set_color(self, color):
        self._color = color

    def dibujar(self):
        print(f"Dibujando figura de color {self._color}")

    def establecer_color(self, color):
        self._color = color

    def obtener_color(self):
        return self._color

    def __str__(self):
        return str(self._color)