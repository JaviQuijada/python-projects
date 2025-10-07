# Hamburguesa en restaurante online

''' En una hamburguesería han abierto la posibilidad de hacer pedidos online. Ofrecen básicamente 
dos productos de fama mundial: su hamburguesa clásica y la hamburguesa vegana. 
Los ingredientes extra de la hamburguesa clásica son:- Queso Idiazabal- Bacon- Huevo
 Los ingredientes extra de la hamburguesa vegana son:- Tofu- Cebolla caramelizada
 Crea un script que le pregunte al usuario que tipo de hamburguesa quiere. En función de la 
respuesta debe enseñarle los ingredientes extra disponibles y permitirle escoger uno de ellos. 
Finalmente debe imprimir por pantalla que tipo de hamburguesa se ha elegido y cuales son sus 
ingredientes. '''
# Pedimos el tipo de hamburguesa
print("Hamburguesa Online")
print("Introduce el tipo de hamburguesa que quieres: Clasica o Vegana")
tipo = input()
tipo = tipo.title()
# Segun el tipo de hamburguesa mostramos los ingredientes
if tipo == "Clasica":
    print("Los ingredientes extra de la hamburguesa clasica son:")
    print("- Queso Idiazabal")
    print("- Bacon")
    print("- Huevo")
    print("Introduce el ingrediente extra que quieres")
    ingrediente = input()
    ingrediente = ingrediente.lower()
    if ingrediente == "queso idiazabal" or ingrediente == "bacon" or ingrediente == "huevo":
     print("Tu hamburguesa es clasica con ", ingrediente.title())    
    else:
        print("Tu ingrediente no esta en la lista")
elif tipo =="Vegana":
    print("Los ingredientes extra de la hamburguesa vegana son:")
    print("- Tofu")
    print("- Cebolla Caramelizada")
    print("Introduce el ingrediente extra que quieres")
    ingrediente = input()
    ingrediente = ingrediente.lower()
    if ingrediente == "tofu" or ingrediente == "cebolla caramelizada":
     print("Tu hamburguesa es vegana con ", ingrediente.title())
    else:
     print("Tu ingrediente no esta en la lista")

else:
    print("Tipo de hamburguesa no disponible")

