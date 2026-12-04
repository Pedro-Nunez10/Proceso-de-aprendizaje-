nota = int(input('Ingrese la nota del estudiante (0-100): '))



if nota >= 0 and nota <= 100:
    if 90 <= nota <= 100:
        print('Excelente')
    elif 70 <= nota <= 89:
        print('Aprobado')
    elif 0 <= nota <= 69:
        print('Reprobado')
else:
    print('Nota inválida')