 #ANÁLISIS DE VOTACIONES: 
'''
Supongamos que tienes los resultados de una elección con los nombres 
de los candidatos y la cantidad de votos obtenidos por cada uno. 
Implementa un programa en Python que permita registrar los votos, 
mostrar la lista completa de candidatos y sus votos, encontrar al 
candidato ganador (con más votos) y calcular el porcentaje de votos que 
obtuvo cada candidato. 
'''
resultado = {}
# Imprimir por pantallas las opciones al usuario
continuar = True
while continuar:
    print("1. Registrar voto")
    print("2. Mostrar lista de candidatos y votos")
    print("3. Encontrar candidato ganador")
    print("4. Calcular prcentaje de votos")
    print("5. Salir")
    opcion = input("Seleccione una opción ")

    # Registra voto
    if opcion == "1":
        candidato = input("Ingrese nombre de candidato: ")
        if candidato in resultado:
            resultado[candidato] = resultado[candidato] + 1
        else:
            resultado[candidato] = 1
        print("Voto registrado satisfactoriamente")

    # Mostrar lista de candidatos y votos 
    elif opcion == "2":
        print("Lista de candidatos y votos: ")
        for candidato, votos in resultado.items():
            print(f"Candidato: {candidato}, Votos: {votos}")

    # Encontar candidato ganador 
    elif opcion == "3":
        if len(resultado) == 0:
            print("No hay candidatos registrados")
        else:
            ganador = max(resultado, key = resultado.get)   
            print(f"El candidato ganador es: {ganador}")  

    # Calcular el porcentaje de votos
    elif opcion == "4":
        total_votos = sum(resultado.values())
        print("Porcentaje de votos por candidato")
        for candidato, votos in resultado.items():
            porcentaje = (votos/total_votos) * 100
            print(f"Candidato: {candidato}, Prcentaje de votos {porcentaje:.2f} %")        

        # Opcion para poder salir del programa        
    elif opcion == "5":
        print("Cerrando programa")
        continuar = False
        
    # Crear la opcion en la cual pueda identificar si el usuario introduce mal la opción     
    else:
        print("La seleccion es invalida , vuelva a seleccionar una opción")                   