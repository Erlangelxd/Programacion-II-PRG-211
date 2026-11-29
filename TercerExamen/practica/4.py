class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso
    def __str__(self):
        return f"{self.nombre},{self.especie},{self.edad},{self.peso}"

def crear_archivo(archivo):
    with(open(archivo, "w")) as file:
        file.write(f"nombre,especie,edad,peso\n")

def registrar_mascotas(archivo):
    with(open(archivo, "a")) as file:
        nombre = input("Nombre: ")
        especie = input("Especie: ")
        edad = input("Edad: ")
        peso = input("Peso: ")
        mascotaN = Mascota(nombre, especie, edad, peso)
        file.write(f"{mascotaN}\n")

def mostrar_mascotas(archivo):
    with(open(archivo, "r")) as file:
        for linea in file:
            print(linea)

def buscar_nombre(archivo):
    with(open(archivo, "r")) as file:
        nombre = input("Nombre: ")
        for linea in file:
            V = linea.strip().split(",")
            if V[0].upper() == nombre.upper():
                print(f"Encontrado: {linea}")

def buscar_especie(archivo):
    with(open(archivo, "r")) as file:
        especie = input("Especie: ")
        for linea in file:
            V = linea.strip().split(",")
            if V[1].upper() == especie.upper():
                print(f"Encontrado: {linea}")

def promedio_edad(archivo):
    with(open(archivo, "r")) as file:
        total_edad = 0
        total_mascotas = 0
        for linea in file:
            V = linea.strip().split(",")
            if V[2] != "edad":
                total_edad += int(V[2])
                total_mascotas += 1
    promedio = total_edad / total_mascotas
    print(f"El promedio de edad es {promedio}")

def total_peso(archivo):
    with(open(archivo, "r")) as file:
        total_peso = 0
        for linea in file:
            V = linea.strip().split(",")
            if V[3] != "peso":
                total_peso += float(V[3])
    print(f"El peso total es {total_peso}")

def main():
    archivo = "/home/erlan/Documentos/Programacion-II-PRG211/TercerExamen/practica/mascotas.txt"
    # crear_archivo(archivo)
    # registrar_mascotas(archivo)
    # registrar_mascotas(archivo)
    # registrar_mascotas(archivo)
    # buscar_especie(archivo)
    # buscar_nombre(archivo)
    promedio_edad(archivo)
    total_peso(archivo)
main()