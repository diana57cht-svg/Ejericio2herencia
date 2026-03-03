class Figura (object):
    def __init__(self):
        self.nombre = ""
        self.color = ""
        
    def leerDatos(self):
        self.nombre = int(input("Ingresar el nombre de la figura: "))
        self.color = int(input("Ingresar el color de la figura: "))
    
    def mostrarDatos(self):
        print("Nombre: ", self.nombre)
        print("Color: ", self.color)