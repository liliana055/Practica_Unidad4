class Calculadora:
    numero1 = 0
    numero2 = 0
    _historial = []

    def __init__(self, numero1, numero2):
        self._numero1 = numero1
        self._numero2 = numero2
        self._historial = []

    # Getters y Setters
    @property
    def numero1(self):
        return self._numero1

    @numero1.setter
    def numero1(self, nuevo_numero1):
        if type(nuevo_numero1) in (int, float):  # Corregido el uso de `type()`
            self._numero1 = nuevo_numero1
        else:
            raise ValueError("Debe ser un número")

    @property
    def numero2(self):
        return self._numero2

    @numero2.setter
    def numero2(self, nuevo_numero2):
        if type(nuevo_numero2) in (int, float):  # Corregido el uso de `type()`
            self._numero2 = nuevo_numero2
        else:
            raise ValueError("Debe ser un número")

    # Métodos de operaciones
    def sumar(self):
        return self._numero1 + self._numero2

    def restar(self):
        return self._numero1 - self._numero2

    def multiplicar(self):
        return self._numero1 * self._numero2

    def dividir(self):
        if self._numero2 != 0:
            return self._numero1 / self._numero2
        else:
            return "Error: No se puede dividir entre cero."

    def ver_historial(self):
        for operacion in self._historial:
            print(operacion)

    def agregar_a_historial(self, operacion):
        self._historial.append(operacion)


# Función para interpretar la expresión
def interpretar_expresion(expresion):
    for operador in ['+', '-', '*', '/']:
        if operador in expresion:
            partes = expresion.split(operador)
            if len(partes) == 2:
                try:
                    num1 = float(partes[0].strip())
                    num2 = float(partes[1].strip())
                    return num1, num2, operador
                except ValueError:
                    return None
    return None


def main():
    calc = Calculadora(0, 0)  # Los números ya están definidos con 0 por defecto
    print("Calculadora Básica. Escribe 'salir' para terminar, 'historial' para ver operaciones, o 'limpiar' para borrar el historial.\n")

    while True:
        entrada = input("Ingresa la operación (ejemplo: 5 + 5): ")

        match entrada.strip().lower():
            case "salir":
                print("¡Hasta luego!")
                break

            case "historial":
                calc.ver_historial()
                continue

            case _:
                resultado = interpretar_expresion(entrada)
                if not resultado:
                    print("Expresión no válida. Usa el formato: número operador número (ej. 5 + 5)\n")
                    continue

                num1, num2, operador = resultado
                calc.numero1 = num1
                calc.numero2 = num2

                match operador:
                    case "+":
                        resultado = calc.sumar()
                        print(f"Resultado: {resultado}")
                        calc.agregar_a_historial(f"{num1} + {num2} = {resultado}")
                    case "-":
                        resultado = calc.restar()
                        print(f"Resultado: {resultado}")
                        calc.agregar_a_historial(f"{num1} - {num2} = {resultado}")
                    case "*":
                        resultado = calc.multiplicar()
                        print(f"Resultado: {resultado}")
                        calc.agregar_a_historial(f"{num1} * {num2} = {resultado}")
                    case "/":
                        resultado = calc.dividir()
                        print(f"Resultado: {resultado}")
                        calc.agregar_a_historial(f"{num1} / {num2} = {resultado}")


# Ejecutar el programa
main()
