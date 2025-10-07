# Importar libreria 
from itertools import groupby

# Crear funciones para el manejo del programa 
def ordenar_empleados(empleados):
    empleados_ordenados = sorted(empleados, key = lambda emp: (emp["rendimiento"], emp["edad"]), reverse = True)
    return empleados_ordenados

def agrupar_empleados_por_pais(empleados_ordenados):
    # Agrupar empleados por pais 
    empleados_ordenados = sorted(empleados_ordenados, key=lambda emp: emp["pais"])
    empleados_agrupados = {pais: list(grupo_empleados) for pais, grupo_empleados in groupby(empleados_ordenados, key=lambda emp:emp["pais"])}
    return empleados_agrupados

def mostrar_empleados_agrupados(empleados_agrupados):
    for pais, grupo_empleados in empleados_agrupados.items():
        print(f"\nPais: {pais}")
        for empleado in grupo_empleados:
            print(empleado)

empleados = [
    {"nombre": "Juan Pérez", "edad": 30, "pais": "España", "rendimiento": 90},
    {"nombre": "María Garcia", "edad": 28, "pais": "España", "rendimiento": 85},
    {"nombre": "Pedro Rodriguez", "edad": 26, "pais": "Argentina", "rendimiento": 95},
    {"nombre": "Ana Rodriguez", "edad": 32, "pais": "Argentina", "rendimiento": 105},
    {"nombre": "Sofia Gómez", "edad": 29, "pais": "Argentina", "rendimiento": 95},
    {"nombre": "José López", "edad": 32, "pais": "Bolivia", "rendimiento": 80},
    {"nombre": "Ana Sánchez", "edad": 35, "pais": "Bolivia", "rendimiento": 85},
]            

empleados_ordenados = ordenar_empleados(empleados)
empleados_agrupados = agrupar_empleados_por_pais(empleados_ordenados)
mostrar_empleados_agrupados(empleados_agrupados)
