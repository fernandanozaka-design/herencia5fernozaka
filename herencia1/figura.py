class Figura(object):
    def __init__(self, nombre):
        self.nombre = nombre

  
    def __str__(self):
        return str(self.nombre)

 
    def prepararLienzo(self):
        print("preparando el lienzo")

    def dibujar(self):
        print("dibujando la figura")

    def finalizarDibujo(self):
        print("finalizando la figura")