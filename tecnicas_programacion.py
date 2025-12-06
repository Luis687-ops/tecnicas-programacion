"""
Tarea: Técnicas de Programación
Propósito:
    Aplicar los conceptos vistos en clase mediante la creación
    y análisis de ejemplos prácticos de:
    - Abstracción
    - Encapsulación
    - Herencia
    - Polimorfismo
"""

# ============================================================
# 1. ABSTRACCIÓN
# ============================================================

from abc import ABC, abstractmethod

class Figura(ABC):
    """Clase abstracta que representa una figura geométrica."""
    
    @abstractmethod
    def area(self):
        pass


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * self.radio ** 2


# Ejemplo de uso:
circulo = Circulo(5)
print("Área del círculo:", circulo.area())



# ============================================================
# 2. ENCAPSULACIÓN
# ============================================================

class CuentaBancaria:
    """Ejemplo de encapsulación con atributo privado."""
    
    def __init__(self, balance_inicial):
        self.__balance = balance_inicial  # atributo privado

    def depositar(self, monto):
        self.__balance += monto

    def retirar(self, monto):
        if monto <= self.__balance:
            self.__balance -= monto
        else:
            print("Fondos insuficientes.")

    def obtener_balance(self):
        return self.__balance


# Ejemplo de uso:
cuenta = CuentaBancaria(100)
cuenta.depositar(50)
cuenta.retirar(30)
print("Balance de la cuenta:", cuenta.obtener_balance())



# ============================================================
# 3. HERENCIA
# ============================================================

class Animal:
    """Clase base."""
    def hablar(self):
        return "Sonido genérico"


class Perro(Animal):
    """Clase hija que hereda de Animal."""
    def hablar(self):
        return "Guau!"


class Gato(Animal):
    def hablar(self):
        return "Miau!"


# Ejemplo de uso:
perro = Perro()
gato = Gato()

print("Perro dice:", perro.hablar())
print("Gato dice:", gato.hablar())



# ============================================================
# 4. POLIMORFISMO
# ============================================================

class Vaca:
    def sonido(self):
        return "Muuu"


class Oveja:
    def sonido(self):
        return "Beeee"


def hacer_sonido(animal):
    """Función que acepta distintos tipos de objetos."""
    print(animal.sonido())


# Ejemplo de uso:
hacer_sonido(Vaca())
hacer_sonido(Oveja())
hacer_sonido(Gato())   # reutilizando la clase Gato de herencia
