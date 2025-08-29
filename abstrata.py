from abc import ABC, abstractmethod

class Forma(ABC):
    @abstractmethod
    def area(self):
        pass

class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * self.lado

# Instancie uma subclasse concreta (com método 'area' implementado)
quadrado = Quadrado(9)
print(f"A área do quadrado é: {quadrado.area()}")

# Tentativa de instanciar Forma gera erro:
try:
    forma = Forma()
except TypeError as e:
    print(f"\nErro ao tentar instanciar a classe Forma: {e}")

