# Analisis de ventas 

'''Supongamos que eres el propietario de una tienda en línea y tienes una lista de ventas de los 
últimos 30 días. Quieres analizar las ventas por día de la semana para identificar los días de mayor 
venta.  
Pista 1: Puedes crear dos listas, una con las ventas por cada día del mes como por ejemplo… 
ventas = [120, 80, 140, 200, 75, 100, 180, 220, 160, 110, 90, 120, 170, 190, 250, 300, 95, 110, 
140, 180, 200, 160, 120, 80, 170, 150, 210, 190, 230, 250] 
Y otra lista con los días de la semana: 
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", „Domingo“] 
Después puedes crear una nueva lista con una entrada por cada día de la semana y usar un bucle 
para añadir a esta lista la suma de las ventas correspondientes a cada uno de los días de la 
semana.  
Pista 2: Puede que necesites una variable que lleve la cuenta del día de la semana actual y se 
reinicie a cero cuando llegue al séptimo día. '''

# Crear lista d ventas 
ventas = [120, 80, 140, 200, 75, 100, 180, 220, 160, 110, 90, 120, 170, 190, 250, 300, 95, 110, 
140, 180, 200, 160, 120, 80, 170, 150, 210, 190, 230, 250] 
# Crear lista de dias semana
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]  
# Crear lista vacia por cada dia de semana 
total_ventas = [0,0,0,0,0,0,0]
# definimos e inicializamos dia de venta a 0 , para ir sumando cada venta
dia_venta = 0
# Hacer un bucle donde recorra las ventas y las adjudique a los dias de semana 
for venta in ventas:
    total_ventas[dia_venta] = total_ventas[dia_venta] + venta
    dia_venta = dia_venta + 1
    if dia_venta == 7:
        dia_venta = 0
# Imprimir por pantalla los dias de la semana asociados a la venta de la misma 
print("\nLas ventas por cada dia de la semana son: ")
print("--------------------------------------------")
for i in range(len(dias_semana)):
    print(f"{dias_semana[i]} : {total_ventas[i]}")
listaVentasSemana = [[dias_semana],[total_ventas]]
# Imprimir las ventas en una estructura más clara
print("\nResumen de ventas:")
print("--------------------")
for i in range(7):
    print(f"Los {dias_semana[i]} se hicierón {total_ventas[i]} ventas.")
# Encontrar el día con más ventas
max_ventas = max(total_ventas)  # Encuentra el valor máximo de ventas
dia_max_ventas = total_ventas.index(max_ventas)  # Encuentra el índice de ese valor

# Imprimir el día con más ventas
print(f"\nEl día con más ventas fue {dias_semana[dia_max_ventas]} con {max_ventas} ventas.")    