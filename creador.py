# hacer una funcion que genere una contraseña

import random
import string

def generar_contraseña(longitud=8):
    if longitud < 8:
        raise ValueError("La longitud mínima de la contraseña debe ser de 8 caracteres.")

    # Caracteres requeridos
    mayusculas = random.choice(string.ascii_uppercase)
    minusculas = random.choice(string.ascii_lowercase)
    numeros = random.choice(string.digits)
    especiales = random.choice(string.punctuation)

    # El resto de la contraseña puede ser cualquier tipo de carácter
    caracteres_restantes = longitud - 4
    todos_los_caracteres = string.ascii_letters + string.digits + string.punctuation
    otros = random.choices(todos_los_caracteres, k=caracteres_restantes)

    # Combinar todos y mezclar
    contraseña_lista = list(mayusculas + minusculas + numeros + especiales + ''.join(otros))
    random.shuffle(contraseña_lista)
    contraseña = ''.join(contraseña_lista)
    return contraseña


