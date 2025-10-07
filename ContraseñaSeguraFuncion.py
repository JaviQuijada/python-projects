 # CONTRASENA SEGURA 
'''
Crea un script que solicite una contraseña, analice si es segura y si no lo es 
sugiera una nueva contraseña. Para ello puedes crear un script validador.py 
que contenga una funcion validar_contrasena que reciba una cadena y 
verifique si cumple con los requisitos mínimos de una contraseña segura 
(por ejemplo, longitud mínima, presencia de letras mayúsculas, letras 
minúsculas, números y caracteres especiales). La función debe devolver un 
valor booleano que indique si la contraseña es válida o no. Por otro lado 
puedes crear otro script creador.py con una función llamada 
generar_contrasena que genere contraseñas seguras de forma aleatoria. La 
función debe permitir especificar la longitud de la contraseña y qué tipos de 
caracteres deben incluirse (por ejemplo, letras mayúsculas, letras 
minúsculas, números y caracteres especiales).
 (Para el generador de contraseñas puedes probar a usar los modulos 
random y string)
'''

# Importar el modulos donde se encuentra la funcion de validacion de contraseña y creador de contraseña
import Validador as vl
import creador as cr

# Pedir a usuario que introduzca su contraseña
pasword = input("\nIntroduce tu contraseña: ")

if vl.validar_contrasena(pasword):
    print("\nLa contraseña es segura.")
else:
    print("\nLa contraseña NO es segura.")
    sugerida = cr.generar_contraseña()
    print("\nSugerencia de contraseña segura:", sugerida)
       
