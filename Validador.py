# validador.py
print("Introduce tu contraseña con los siguentes requisitos: ")
print("------------------------------------------------------")
print("\nMínimo 8 caracteres")
print("Al menos una letra mayúscula")
print("Al menos una letra minúscula")
print("Al menos un número")
print("Al menos un carácter especial")

def validar_contrasena(contrasena):
    errores = []
    especiales = "!@#$%^&*()_-+=<>?/{}[]|:;.,"

    if len(contrasena) < 8:
        errores.append("Necesitas al menos 8 caracteres")

    if not any(c.isupper() for c in contrasena):
        errores.append("- Al menos una letra mayúscula")

    if not any(c.islower() for c in contrasena):
        errores.append("- Al menos una letra minúscula")

    if not any(c.isdigit() for c in contrasena):
        errores.append("- Al menos un número")

    if not any(c in especiales for c in contrasena):
        errores.append("- Al menos un carácter especial (!@#$... etc.)")

    if errores:
        for error in errores:
            print(error)
        return False
    else:
        return True



