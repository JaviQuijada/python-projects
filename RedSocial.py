# RED SOCIAL: 
'''
Una red social tiene una base de datos de usuarios y sus correspondientes amistades. 
Crea un programa que tome una base de datos de una red social como una lista de 
tuplas, donde cada tupla contiene el nombre del usuario y una lista de sus amigos. Los 
nombres repetidos en la lista de amigos corresponden a usuarios con varias cuentas 
diferentes. Deberas eliminar las cuentas duplicadas y después  devolver una tupla de 
tuplas que contiene el número real de amigos por usuario y el usuario con más amigos.
'''
# Crear lista de tuplas como red social 
red_social = [("Juan", ["Maria", "Pedro", "Luis"]),
              ("Maria", ["Juan","Pedro","Juan"]), 
              ("Pedro", ["Juan", "Maria"]),
              ("Luis", ["Juan"])] 

# Convertir la lista de amigos interna en set 
nueva_lista = [(usuario, set(amigos)) for usuario, amigos in red_social]

# Calcular la cantidad de amigos por usuario
cantidad_amigos = []
for usuario, amigos in red_social:
    cantidad_amigos.append((usuario, len(amigos)))
cantidad_amigos = tuple(cantidad_amigos)

print("La cantidad de amigos por usuarioi es:")
print(cantidad_amigos)

# Calcular el amigo con mas usuarios
usuarios = [tupla[0] for tupla in cantidad_amigos]
num_amigos = [tupla[1]for tupla in cantidad_amigos]

    #Calcular el indice de mas amigos en num_amigos
indice_max_amigos = num_amigos.index(max(num_amigos)) 
usuario_mas_amigos = usuarios[indice_max_amigos]  
print("\n EL usuario con mas amigos es: ", usuario_mas_amigos)  