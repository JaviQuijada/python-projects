#SUMA Y VALUEERROR
''' 
Un problema común al solicitar una entrada numérica ocurre cuando las 
personas ingresan texto en lugar de números. Cuando intentas convertir la 
entrada a un entero (int), obtendrás un ValueError. Escribe un programa que 
solicite dos números. Suma los números y muestra el resultado. Captura el 
ValueError si alguno de los valores de entrada no es un número e imprime un 
mensaje de error amigable. Prueba tu programa ingresando dos números y 
luego ingresando texto en lugar de un número. Envuelve tu código del en un 
bucle while para que el usuario pueda continuar ingresando números incluso 
si comete un error ingresando texto en lugar de un número.'''

# Envolver el bucle while infinito - break
# Pedir numeros al usuario 
# Controlar el error: string en vez de int
# Sumar los numeros

while True:
    try:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        resultado = num1 + num2
        print("La suma de los nueros es: ", resultado)
        break

    except ValueError:
        print("Error: Por favor, ingrese números enteros")    
