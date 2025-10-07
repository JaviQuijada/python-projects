from datetime import datetime

# Funcion principal
def analizar_ventas(ventas):
    # 1. filtrar venta de ultimo trimestre
    ventas_filtradas = [venta for venta in ventas if datetime.strptime(venta["fecha_venta"], "%Y-%m-%d").month >= 10]

    # 2. Seleccionamos solo las ventas mayores a $500
    ventas_filtradas = [venta for venta in ventas_filtradas if venta["monto"] > 500]

    # 3.Agrupar ventas por ubicacion del comprador 
    venntas_agrupadas = {}

    for venta in ventas_filtradas:
        ubicacion = venta["ubicacion"]
        if ubicacion not in venntas_agrupadas:
            venntas_agrupadas[ubicacion] = []
        venntas_agrupadas[ubicacion].append(venta)    
    print(venntas_agrupadas)  

    # 4 Calcular el promedio de monto de ventas para cada ubicacion

    promedio_ventas = {}
    for ubicacion in venntas_agrupadas:
        ventas_por_ubicacion = venntas_agrupadas[ubicacion]
        promedio_ventas[ubicacion] = sum(venta["monto"] for venta in ventas_por_ubicacion)/len(ventas_por_ubicacion)
    print(promedio_ventas) 

    # 5. Ordenar de forma descendente las ubicaciones por promedio de ventas 
    ubicaciones_ordenadas = sorted(promedio_ventas, key= lambda ubicacion: promedio_ventas[ubicacion], reverse=True)   

    # Mostrar ubicacion y promedios
    for ubicacion in ubicaciones_ordenadas:
        print(f"{ubicacion}: {promedio_ventas[ubicacion]}")  


ventas = [
    {"nombre_producto": "iPhone 13", "fecha_venta": "2023-10-01", "monto": 1000, "ubicacion": "Ecuador"},
    {"nombre_producto": "MacBook Pro", "fecha_venta": "2023-11-01", "monto": 2000, "ubicacion": "Argentina"},
    {"nombre_producto": "Samsung Galaxy S22", "fecha_venta": "2023-12-01", "monto": 500, "ubicacion": "Bolivia"},
    {"nombre_producto": "Samsung Galaxy S12", "fecha_venta": "2024-01-12", "monto": 300, "ubicacion": "Chile"},
]

analizar_ventas(ventas)