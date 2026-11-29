a = "3"
b = 5
try: 
    suma = a + b
    print(suma)
except TypeError:
    suma = int(a) + int(b)
    print(suma)