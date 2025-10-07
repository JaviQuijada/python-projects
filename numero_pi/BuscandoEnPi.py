# BUSCANDO EN PI 
'''
Busca si tu fecha de nacimiento esta en los primeros 10000 digitos de pi (y 
en que posición. Puedes usar find()).
 Puedes usar el archivo pi_10000.txt
 '''

# Leer el archivo pi_10000
# Guardar el contenido --> .read
# Buscar un string dentro de pi --> .find()

def buscar_en_pi(filename, string):
    '''Busca la fecha de nacimiento dentro del 
    archivo de las 10000 primeras cifras de pi'''

    with open(filename, "r") as file:
        digitos = file.read()
        posicion = digitos.find(string)
        return (posicion)
    
# Ejemplo dee uso
filename = "pi_10000.txt"
fecha = "250485"

posicion = buscar_en_pi(filename, fecha)
if posicion != -1:
    print(f"Tu fecha de nacimiento '{fecha}' se encontro en la posición {posicion}")
else:
    print(f"Tu fecha de nacimiento '{fecha}' no se encontro en los 10000 digitos de pi")    
