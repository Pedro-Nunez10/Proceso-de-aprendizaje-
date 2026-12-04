def calificar_nota(nota):
    if nota >= 0 and nota <= 100:
        if 90 <= nota <= 100:
            return ('Excelente')
        elif 70 <= nota <= 89:
            return ('Aprobado')
        elif 0 <= nota <= 69:
            return ('Reprobado')
    else:
        return ('Nota inválida')


print(calificar_nota(95))  
print(calificar_nota(75))  
print(calificar_nota(50))
print(calificar_nota(105))
print(calificar_nota(-10))    