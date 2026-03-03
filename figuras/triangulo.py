from figuras.figura import Figura
class Triangulo (Figura):
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.area = 0
    
    def leerDatos(self):
        self.base = int(input("ingresa la medida de la base del triángulo: "))
        self.altura = int(input("ingresa la medida de la altura del triángulo: "))
        
    def calcularAreaTriangulo(self):
        self.area= (self.base * self.altura)/2
        
    def mostrarAreaTriangulo(self):
        print("Area: ", self.area)