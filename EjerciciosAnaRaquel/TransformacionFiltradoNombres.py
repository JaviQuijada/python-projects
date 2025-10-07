lista_nombres = ["Pérez,Juan", "López,Mária", "García,José", "Martín,Ana", "Lea,Kho"]

# Función para filtrar nombres
def filtrar_nombres(lista_nombres_transformados):
    def nombre_valido(nombre):
        vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
        return sum(1 for letra in nombre if letra in vocales) >= 2 and len(nombre) > 10

    return [nombre for nombre in lista_nombres_transformados if nombre_valido(nombre)]

# Transformar nombres al formato: "Nombre Apellido"
lista_nombres_transformados = [
    (lambda n: n.split(",")[1] + " " + n.split(",")[0])(nombre)
    for nombre in lista_nombres
]

# Aplicar filtro
lista_nombres_filtrados = filtrar_nombres(lista_nombres_transformados)

print(lista_nombres_filtrados)
