# Becaas para estudiantes (Bonus)

'''El gobierno quiere otorgar becas de excelencia a los estudiantes con un mínimo de un 8 de media. 
Además para acceder a la beca el estudiante debe tener entre 17 y 21 años. Crea un script que 
pida el nombre, la edad y la nota media del estudiante e indique si puede optar a la beca o no.
 *Los ejercicios bonus no se resolverán directamente en clase si no que están pensados para que 
los alumnos los discutan por el chat de Discord y compartan sus soluciones. Las soluciones 
compartidas de los alumnos se subirán en un archivo a la academia.'''
print("Becas para estudiantes")
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
nota_media = float(input("Ingrese su nota media: "))
if edad >= 17 and edad <= 21 and nota_media >= 8:
    print("Felicidades", nombre, "puedes optar a la beca")
else:
    print("Lo siento", nombre, "no puedes optar a la beca")
    