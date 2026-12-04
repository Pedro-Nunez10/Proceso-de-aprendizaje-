def calcular(num1, num2, operacion):
    if not isinstance(operacion, str):
        return "Error: La operación debe ser un texto"
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        return "Error: Los valores a calcular deben ser números"
        
    operacion = operacion.lower().strip()
    if operacion in ("suma", "resta", "multiplicacion", "division"):
        if operacion == "suma":
            return num1 + num2
        elif operacion == "resta":
            return num1 - num2
        elif operacion == "multiplicacion":
            return num1 * num2
        elif operacion == "division":
            if num2 == 0:
                return 'Error manito, acuerdate que no se puede dividir entre cero'
            return num1 / num2
    else:
        return "Operación no válida"

print(calcular(10, 5, "suma"))          # Output: 15
print(calcular(10, 5, "resta"))         # Output: 5
print(calcular(10, 5, "multiplicacion")) # Output: 50
print(calcular(10, 5, "division"))       # Output: 2.0      
print(calcular(10, 5, " SUMA "))
print(calcular(10, 5, "Resta"))
print(calcular(10, 5, "multiplicacion"))
print(calcular(10, 0, "division"))
print(calcular(10, 5, "potencia"))
print(calcular(10, 5, 123))