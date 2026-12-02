
def evaluar_estudiantes(estudiante, nota1, nota2, nota3, porcentaje1, porcentaje2, porcentaje3):
     nota_primer_parcial = nota1 * porcentaje1
     nota_segundo_parcial = nota2 * porcentaje2
     nota_trabajo_practico = nota3 * porcentaje3
     nota_final = nota_primer_parcial + nota_segundo_parcial + nota_trabajo_practico

     if nota_final >= 70:
        estado = 'Aprobado'
     else:
        estado = 'Reprobado'

     return estudiante, round(nota_final, 2), estado



nombre3, nota_de_marcos, estado_de_marcos = evaluar_estudiantes('Marcos',90,95,85,0.20,0.40,0.40)
nombre2, nota_de_daniel, estado_de_daniel = evaluar_estudiantes('Daniel',55,65,70,0.20,0.40,0.40)
nombre1, nota_de_laura, estado_de_laura = evaluar_estudiantes('Laura',95,82,88,0.20,0.40,0.40)

print(f'Nombre: {nombre1}');\
print(f'Nota final: {nota_de_laura}');\
print(f'Estado de Estudiante: {estado_de_laura}');\
print(f'Nombre: {nombre2}');\
print(f'Nota final: {nota_de_daniel}');\
print(f'Estado de Estudiante: {estado_de_daniel}');\
print(f'Nombre: {nombre3}');\
print(f'Nota final: {nota_de_marcos}');\
print(f'Estado de Estudiante: {estado_de_marcos}');
