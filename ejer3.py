from abc import ABC, abstractmethod
import math

# Clase abstracta
class Figura(ABC):

    @abstractmethod
    def area(self):
        """Método abstracto que deben implementar las subclases"""
        pass


# Subclase Rectangulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        """Calcula el área del rectángulo"""
        return self.base * self.altura


# Subclase Circulo
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        """Calcula el área del círculo"""
        return math.pi * (self.radio ** 2)


# PROGRAMA PRINCIPAL

# Pedir datos del rectángulo
base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))
rect = Rectangulo(base, altura)

# Pedir datos del círculo
radio = float(input("Ingrese el radio del círculo: "))
cir = Circulo(radio)

# Mostrar resultados llamando al método area() de cada clase
print("\n Resultados: ")
print(f"Área del rectángulo ({base} x {altura}): {rect.area()}")
print(f"Área del círculo (radio {radio}): {cir.area():.2f}")
