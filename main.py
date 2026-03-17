from herencia2.circulo import Circulo
from herencia2.triangulo import Triangulo
from herencia2.rectangulo import Rectangulo


def main():
    print("iniciando...")  # ← agrega esta línea

    circulo = Circulo("rojo", 5)
    print(circulo)
    circulo.dibujar()

    triangulo = Triangulo("azul", 10, 7)
    print(triangulo)
    triangulo.dibujar()

    rectangulo = Rectangulo("verde", (0, 0), (4, 3))
    print(rectangulo)
    rectangulo.dibujar()


if __name__ == "__main__":
    main()