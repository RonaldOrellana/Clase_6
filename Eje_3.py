# crear una una clase abstracta llamada figura 

from abc import ABC, abstractmethod
import math

class Figura(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

# Prueba
rect = Rectangulo(5, 3)
circ = Circulo(4)

print(f"Área del rectángulo: {rect.area()}")
print(f"Área del círculo: {circ.area()}")