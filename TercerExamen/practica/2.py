def mostrar_errores(archivo):
    with(open(archivo, "r")) as file:
        c = 0
        for linea in file:
            V = linea.strip().split(" ")
            if V[0] == "ERROR":
                c += 1
                print(linea)
    print(f"Se encontraron {c} errores")

archivo = "/home/erlan/Documentos/Programacion-II-PRG211/TercerExamen/practica/servidorlog.txt"
mostrar_errores(archivo)