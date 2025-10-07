# Par o impar

'''Crea un script que dado un número y una potencia compruebe si ese numero elevado a esa 
potencia es par o impar. (Pista: los números pares tiene resto = 0 al dividirlos por 2)'''
print("Par o impar")
numero = int(input("Ingrese un número: "))
potencia = int(input("Ingrese una potencia: "))
resultado = numero ** potencia  
if resultado % 2 == 0:
    print("El número", resultado, "es par")
else:
    print("El número", resultado, "es impar")
