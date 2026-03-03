from figuras.figura import Figura
import math
class Circulo (Figura):
    def __init__(self):
        self.radio = 0
        self.area= 0
    
    def leerDatos(self):
        self.radio = int(input("ingresa la medida del radio del círculo: "))
        
    def calcularAreaCirculo(self):
        self.area= math.pi*(self.radio**2)
        
    def mostrarAreaCirculo(self):
        print("Area: ", self.area)
        
    
        