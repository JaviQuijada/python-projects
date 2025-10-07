# Calculadora de ahorros

''' Ahora que ya tienes soltura con los fundamentos de Python toca poner tus conocimientos en 
práctica en un proyecto más extenso. El objetivo es crear un programa con el que puedas calcular 
tus ahorros anuales. El programa deberá calcular cuánto puede ahorrar una persona dado sus 
ingresos por hora, sus horas trabajadas y su gasto de vida semanal. '''

# 1. Primero haremos que el programa nos pida nuestro nombre y después imprima un saludo por 
#pantalla de tipo: ‘Hola <Nombre>’
print("Introduce tu nombre")
nombre = input()
print("Hola", nombre)

# 2. Guarda el dinero ganado por hora y las horas trabajadas en la semana en dos variables 
#diferentes
print("Introduce el dinero ganado por hora")
dinero_hora = float(input())
print("Introduce las horas trabajadas en la semana")    
horas_semana = float(input())

# 3. Multiplica ambas variables para obtener el salario semanal
salario_semanal = dinero_hora * horas_semana
print("Tu salario semanal es: ", salario_semanal)

#4. Ahora calcula las ganancias anuales. Guarda el valor en una variable.
ganancias_anuales = salario_semanal * 52

# 5. Ahora imprime por pantalla un mensaje del tipo: ‘<Nombre> tiene unas ganancias anuales de: 
#<cantidad> euros’
print(nombre, "tiene unas ganancias anuales de: ", ganancias_anuales, "euros")

# 6. Pide los gastos semanales por pantalla y guárdalos en una variable.
print("Introduce tus gastos semanales")
gastos_semanales = float(input())

# 7. Calcula el gasto anual 
gastos_anuales = gastos_semanales * 52

# 8. Los ahorros anuales serán la resta entre lo ganado durante el año menos los gastos anuales.
ahorros_anuales = ganancias_anuales - gastos_anuales

# 10. Imprime los resultados por pantalla
print("Tu salario anual es:", ganancias_anuales, "euros")
print("Tus gastos anuales son:", gastos_anuales, "euros")
print("Por lo tanto has ahorrado en el año:", ahorros_anuales, "euros")

''' ¿Si el usuario decidiese trabajar a tiempo parcial (25 horas semanales) y decidiese reducir sus 
gastos a 3/4 de lo que gastaba antes, tendría suficiente dinero para sus gastos?
 (Pista: tan solo necesitas cambiar los valores de las variables de ‘horas trabajadas por semana’ y 
‘gastos semanales’)'''
print("Si reduces tu trabajo a 25 horas semanales y tus gastos a 3/4 de lo que gastabas antes")
horas_semana = 25
gastos_semanales = gastos_semanales * 3/4
salario_semanal = dinero_hora * horas_semana
ganancias_anuales = salario_semanal * 52
gastos_anuales = gastos_semanales * 52
ahorros_anuales = ganancias_anuales - gastos_anuales
print("Tu salario anual es:", ganancias_anuales, "euros")
print("Tus gastos anuales son:", gastos_anuales, "euros")
print("Por lo tanto has ahorrado en el año:", ahorros_anuales, "euros")
if ahorros_anuales >= 0:
    print("Tienes suficiente dinero para tus gastos")
else:
    print("No tienes suficiente dinero para tus gastos")

