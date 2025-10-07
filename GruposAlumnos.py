# Grupos de alumnos

''' En uno de los cursos se ha dividido a una clase en dos grupos A y B. Para mezclar a los alumnos 
lo mejor posible se ha asignado a todas las chicas con nombres empezando por la letra E hasta la 
M en el grupo A y el resto en el B. A los chicos con nombres empezando por la letra A hasta la H y 
R hasta la Z se les ha asignado al grupo A también, el resto están en el B. 
Crea un script que pregunte al usuario si es chica o chico y el nombre. El script debe mostrar por 
pantalla el grupo que le corresponde a ese alumno.'''
print ("¿Eres chico o chica?")
sexo = input("Introduce tu sexo (chico/chica): ")
nombre = input("Introduce tu nombre: ")
if sexo == "chica" and nombre[0].upper() >= "E" and nombre[0].upper() <= "M":
    print ("Perteneces al grupo A")
elif sexo == "chico" and ((nombre[0].upper() >= "A" and nombre[0].upper() <= "H") or (nombre[0].upper() >= "R" and nombre[0].upper() <= "Z")):
    print ("Perteneces al grupo A")
else:
    print ("Perteneces al grupo B")
