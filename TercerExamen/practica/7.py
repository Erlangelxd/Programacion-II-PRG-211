def promedio_edad_varones(archivo):
    with(open(archivo, "r", encoding="utf-8")) as file:
        total_edad = 0
        total_varones = 0
        for linea in file:
            pasajero = linea.strip().split(",")
            if pasajero[1] == "masculino":
                total_edad += int(pasajero[2])
                total_varones += 1
        promedio = total_edad / total_varones
        print(f"El promedio de edad entre varones es de {promedio} años")

def promedio_edad_mujeres(archivo):
    with(open(archivo, "r", encoding="utf-8")) as file:
        total_edad = 0
        total_mujeres = 0
        for linea in file:
            pasajero = linea.strip().split(",")
            if pasajero[1] == "femenino":
                total_edad += int(pasajero[2])
                total_mujeres += 1
        promedio = total_edad / total_mujeres
        print(f"El promedio de edad entre mujeres es de {promedio} años")

def lista_niños_1a5(archivo):
    with(open(archivo, "r", encoding="utf-8")) as file:
        for linea in file:
            pasajero = linea.strip().split(",")
            if int(pasajero[2]) >= 1 and int(pasajero[2]) <= 5:
                print(linea) 

def hombres_vivos(archivo):
    with(open(archivo, "r")) as file:
        c = 0
        for linea in file:
            pasajero = linea.strip().split(",")
            if pasajero[1] == "masculino" and pasajero[4] == "SI":
                c += 1
    print(f"Sobrevivieron {c} hombres")

def mujeres_vivas(archivo):
    with(open(archivo, "r")) as file:
        c = 0
        for linea in file:
            pasajero = linea.strip().split(",")
            if pasajero[1] == "femenino" and pasajero[4] == "SI":
                c += 1
    print(f"Sobrevivieron {c} mujeres")

archivo = "/home/erlan/Documentos/Programacion-II-PRG211/TercerExamen/practica/titanic.csv"
# promedio_edad_varones(archivo)
# promedio_edad_mujeres(archivo)
# lista_niños_1a5(archivo)
hombres_vivos(archivo)
mujeres_vivas(archivo)