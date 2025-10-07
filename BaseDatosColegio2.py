# Crear lista de estudiantes.
estudiantes = ["Javi","Lorena","Nayara"]

# Crear lista de notas introducidas por usuario.
baseDatos = [] # Crear una lista vacia para rellenarla con datos estudintes y notas.
notas = [] # Crear una lista vacia para rellenar con notas introducidas por usuario.
for estudiante in estudiantes:
    print("Introduce las notas de", estudiante)
    print("-----------------------------")
    deberes = float(input("Deberes: "))
    examenes = float(input("Examenes: "))
    proyectos = float(input("Proyectos: "))
    notas = [deberes,examenes,proyectos]
    baseDatos.append([estudiante,notas])  
# Imprimir en pantalla datos recogidos
print("\nLas notas de cada estudiante son:")
print("-----------------------------")    
for estudiante,notas in baseDatos:
    print(f"{estudiante}: {notas}")
# Sacar media de cada estudiante.
print("\nLa nota media de cada estudiante es: ")
print("-----------------------------") 
sumaTotal = 0
for datos in baseDatos:
    nombre = datos[0]
    notas = datos[1]
    notaMedia = sum(notas) / len(notas)
    print(f"La nota media de {nombre} es {notaMedia:.2f}" )
    sumaTotal += notaMedia
# Sacar media de la clase.
mediaClase = sumaTotal / len(estudiantes)
print("\nLa nota media de la clase es: ")
print("-----------------------------") 
print(f"{mediaClase:.2f}")