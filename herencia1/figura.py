class Figura:
    def __init__(self, color):
        #inicializando las propiedades de la clase
        self._color = color

    def get_color(self):
        return self._color

    def set_color(self, color):
        self._color = color

    def establecer_color(self, color):
        self._color = color

    def obtener_color(self):
        return self._color

    #método STR
    def __str__(self):
        return str(self._color)

    #métodos funcionales
    def prepararLienzo(self):
        print("preparando el lienzo")

    def elegirHerramienta(self):
        print("eligiendo la herramienta de dibujo")
        print("seleccionando el color " + self._color)

    def dibujar(self):
        print("dibujando la figura")

    def finalizarDibujo(self):
        print("finalizando el dibujo")