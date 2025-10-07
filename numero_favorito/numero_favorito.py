 #NUMERO FAVORITO 
'''
Escribe un programa que solicite al usuario su número favorito. Utiliza 
json.dump() para almacenar este número en un archivo. Escribe un 
programa separado que lea este valor e imprima el mensaje: "Sé cuál es tu 
número favorito… Es ____.” Combina ambos programas en un solo archivo 
(puedes crear tantas funciones como necesites). Si el número ya está 
almacenado, muestra el número favorito al usuario. Si no lo está, solicita al 
usuario su número favorito y guárdalo en un archivo. Ejecuta el programa al 
menos dos veces para asegurarte de que funciona correctamente.
'''
import json

# Pedir el número favorito
# Guardar el numero favorito
# Comprobar si tenemos el número favorito
# Imprimir el número favorito

def comprobar_num_fav():
    '''Comprobar si existe una archivo con el
    número favorito y si existe va adevolver
    dicho número'''

    try:
        with open("numero_fav.json", "r") as file:
            num_fav = json.load(file)
            return(num_fav)
    except FileNotFoundError:
        return None

def guardar_num_fav(numero_favorito):
    '''Guarda el número favorito introducido por el usuario'''
    #abrimos el archivo
    with open ("numero_fav.json", "w") as file:
        #guardamos número favorito en archivo
        json.dump(numero_favorito, file)

def preguntar_num_fav():
    num_fav = int(input("Introduce tu número favorito "))
    guardar_num_fav(num_fav)
    return(num_fav)

def print_num_fav(numero_favorito):
    print(f"Se cual es tu número favorito...es {numero_favorito}")

# Caso de uso:
numero_favorito = comprobar_num_fav()

if numero_favorito:
    print_num_fav(numero_favorito)
else:
    numero_favorito = preguntar_num_fav()
    print_num_fav(numero_favorito)    