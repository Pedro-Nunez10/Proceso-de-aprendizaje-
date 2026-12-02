usuario1 = "  Pedro_2006  "
usuario2 = "  juanperez  "
usuario3 = "  MARIA_99  "
usuario4 = "  Alex_2026  "

def validar_usuario(usuario):
    usuario_limpiecito = usuario.strip()
    usuario_en_minusculas = usuario_limpiecito.lower()
    tiene_5 = len(usuario_en_minusculas) >= 5
    tiene_guiones = '_' in usuario_en_minusculas
    if tiene_5 and tiene_guiones and usuario_en_minusculas.endswith(('06', '99', '26')):
        return (f'Usuario válido')
    else:
        return (f'Usuario inválido')

print(validar_usuario(usuario1))
print(validar_usuario(usuario2))
print(validar_usuario(usuario3))
print(validar_usuario(usuario4))
