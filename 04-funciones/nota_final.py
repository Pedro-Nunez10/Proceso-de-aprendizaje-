def nota_final(estudiante, parcial1, parcial2, trabajo, porcentaje1, porcentaje2, porcentaje3):
    primera_nota = parcial1 * porcentaje1
    segunda_nota = parcial2 * porcentaje2
    tercera_nota = trabajo * porcentaje3
    nota_final1 = primera_nota + segunda_nota + tercera_nota
    return estudiante, round(nota_final1, 2)

nombre, nota = nota_final('Mario', 78, 86, 99, 0.20, 0.40, 0.3) 
print(f"Nombre: {nombre}")
print(f"Nota final: {nota}")
