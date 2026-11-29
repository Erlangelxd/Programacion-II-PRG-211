V = [3, 8, 5]

while True:
    k = int(input("k: "))
    try:
        print(V[k])
    except IndexError:
        print(f"En el vector, no existe la posición {k}")