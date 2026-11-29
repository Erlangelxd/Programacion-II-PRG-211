class Paciente:
    def __init__(self, nombre, peso, altura):
        self.nombre = nombre
        self.peso = peso
        self.altura = altura
    def saludo(self):
        print("Hola xd")

while True:
    try:
        nombre = input("Nombre: ")
        peso = float(input("Peso:"))
        altura = float(input( "Altura: "))
        ob = Paciente(nombre, peso, altura)
        ob.saludo()
    except TypeError, ValueError:
        print("Debe introducir un número")