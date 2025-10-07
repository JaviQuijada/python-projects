# Números Primos 2

'''Dado una lista de números enteros, escribe un script en Python que devuelva una nueva lista con 
los números primos de la lista original. Además, el script debe devolver el número total de 
números primos encontrados y la suma de los números primos encontrados '''

# Hacer una lista con los números enteros.
numeros = [23,7,3,12,65,89,10]

# Crear una lista que contenga los números primos encontrados.
numeros_primos = []

# Recorrer con un bucle la lista de números para diferenciar lo que son primos
# y agregarlos a la lista de números primos.
for num in numeros:
     primo = True

     for i in range(2,num):
        if num % i == 0:
         primo = False
     if primo == True:
       numeros_primos.append(num)            
        
print("Los números primos son: ", numeros_primos)            

# Calcular el total de números primos encontrados.
Cantidad = 0
Cantidad = len(numeros_primos)  
print("La cantidad de números prios son ", Cantidad)

# Sumar los todos los números primos.
suma = 0
suma = sum(numeros_primos)
print("LA suma de los números primos es: ", suma )