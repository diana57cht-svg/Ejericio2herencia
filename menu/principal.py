from figuras.figura import Figura
from figuras.circulo import Circulo
from figuras.triangulo import Triangulo

def menuPrincial():
    while True:
        print("\n\n :: Menú Principal ::")
        print("1.- Circulo")
        print("2.- Triangulo")
        print("3.- Salir de Programa")
        
        op= int(input("Ingrese la opción deseada: "))
        print()
        
        match(op):
            case 1:
                cir= Circulo()
                cir.leerDatos()
                cir.calcularAreaCirculo()
                cir.mostrarAreaCirculo()
                print()
            case 2:
                tri= Triangulo()
                tri.leerDatos()
                tri.calcularAreaTriangulo()
                tri.mostrarAreaTriangulo()
            
            case __:
                print("Opción no válida")