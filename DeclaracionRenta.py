# Declaracion de la Renta

'''Para tributar en un determinado país es necesario ser mayor de edad y cobrar más de 1000 euros 
al mes. Además los tramos impositivos de la renta anual son los siguientes:
 RENTA
 Menos de 15.000 eu
 Entre 15.000 y 25.000 eu
 Entre 25.000 y 35.000 eu
 Entre 35.000 y 60.000 eu
 Más de 60.000 eu
 TIPO IMPOSITIVO
 5%
 15%
 20%
 30%
 45%
 Escribe un script que primero compruebe si eres susceptible de que se te aplique algún tipo 
impositivo y en caso afirmativo imprima por pantalla cuál te tocaría.'''
# Pedimos el nombre para dirigirnos a la persona
print("Declaracion de la Renta")
print("Introduce tu nombtre")
nombre = input()
edad = int(input("Introduce tu edad: "))
# Comprobamos si la persona es mayor de edad
if edad < 18:
    print("No puedes tributar")
    exit()
# Pedimos el salario mensual para calcular el salario anual
print("introduce tu salario mensual")
salario = float(input())
salarioAnual = salario * 12 # Calculamos el salario anual
# Segun el salario anual calculamos el impuesto a pagar
if salarioAnual < 15000:
    impositivo = salarioAnual * 5 / 100
elif salarioAnual >= 15000 and salarioAnual <= 25000:
    impositivo = salarioAnual * 15 / 100
elif salarioAnual >= 25000 and salarioAnual <= 35000:
    impositivo = salarioAnual * 20 / 100
elif salarioAnual >= 35000 and salarioAnual <= 60000:
    impositivo = salarioAnual * 30 / 100
else:
    impositivo = salarioAnual * 45 / 100
# Mostramos el resultado
print(nombre, "Tu salirio anual es : ", salarioAnual, "euros y el impuesto a pagar es: ", impositivo, "euros")
