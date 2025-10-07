# Restaurante

'''Ensalada mixta   ————————   12 EU
Sopa de pescado    ———————   10 EU
 Dorada al horno  ————————   18 EU
 Arroz al curry  —————————   14 EU
 Lasaña de carne     ———————   15 EU
 Brownie de chocolate    —————    8 EU
 Helado    ———————————    6 EU
 Refrescos    ——————————    5,5 EU
 Café    ————————————    3,5 EU
 Escribe un script que lea la cantidad de cada alimento consumido y que calcule e imprima el total 
de la cuenta.'''
print("¿Cuantas ensaladas mixtas has consumido?")
ensalada = int(input())
print("¿Cuantas sopas de pescado has consumido?")
sopa = int(input())
print("¿Cuantas doradas al horno has consumido?")
dorada = int(input())
print("¿Cuantos arroces al curry has consumido?")
arroz = int(input())
print("¿Cuantas lasañas de carne has consumido?")
lasaña = int(input())
print("¿Cuantos brownies de chocolate has consumido?")
brownie = int(input())
print("¿Cuantos helados has consumido?")
helado = int(input())
print("¿Cuantos refrescos has consumido?")
refresco = int(input())
print("¿Cuantos cafés has consumido?")
cafe = int(input())
precioEnsalada = 12
precioSopa = 10
precioDorada = 18
precioArroz = 14
precioLasaña = 15
precioBrownie = 8
precioHelado = 6
precioRefresco = 5.5
precioCafe = 3.5
total = (ensalada * precioEnsalada) + (sopa * precioSopa) + (dorada * precioDorada) + (arroz * precioArroz) + (lasaña * precioLasaña) + (brownie * precioBrownie) + (helado * precioHelado) + (refresco * precioRefresco) + (cafe * precioCafe)
print("El total de la cuenta es de " + str(total) + " euros.")