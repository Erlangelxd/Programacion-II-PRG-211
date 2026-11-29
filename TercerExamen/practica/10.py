class Fraccion:
    def __init__(self) -> None:
        self.numerador = 3
        self.denominador = 0
    def evaluar(self):
        try:
            print(self.numerador / self.denominador)
        except ZeroDivisionError:
            print("Error de división por cero")

ob = Fraccion()
ob.evaluar()