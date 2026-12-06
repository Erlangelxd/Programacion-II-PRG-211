class Vehiculo:
    def __init__(self, marca, placa, color, anio):
        self.marca = marca
        self.placa = placa
        self.color = color
        self.anio = anio
    def __str__(self):
        return f"{self.marca},{self.placa},{self.color},{self.anio}"

def crear(archivo):
    with(open(archivo, "w")) as file:
        file.write(f"MARCA,PLACA,COLOR,AÑO\n")

def registrar_vehiculo(archivo):
    with(open(archivo, "a")) as file:
        marca = input("Marca: ")
        placa = input("Placa: ")
        color = input("Color: ")
        anio = input("Año: ")
        v1 = Vehiculo(marca, placa, color, anio)
        file.write(f"{v1}\n")

def busqueda_placa(archivo):
    with(open(archivo, "r")) as file:
        placa = input("Placa: ")
        for linea in file:
            vehiculo = linea.strip().split(",")
            if placa.upper() == vehiculo[1]:
                print(linea)
            else:
                print("El auto no existe")

def filtrar_por_anio(archivo):
    with(open(archivo, "r")) as file:
        anio = int(input("Año: "))
        for linea in file:
            try: 
                vehiculo = linea.strip().split(",")
                if int(vehiculo[3]) >= anio:
                    print(linea)
            except ValueError:
                pass

ARCHIVO = "./TercerExamen/archivos/vehiculos.txt"

while True:
    opcion = int(input("Opcion: "))
    match opcion:
        case 1:
            crear(ARCHIVO)
            print("Archivo creado")
        case 2:
            registrar_vehiculo(ARCHIVO)
        case 3:
            busqueda_placa(ARCHIVO)
        case 4:
            filtrar_por_anio(ARCHIVO)
        case 5:
            break