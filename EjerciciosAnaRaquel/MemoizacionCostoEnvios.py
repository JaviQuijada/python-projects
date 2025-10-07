import functools
import time

@functools.lru_cache(maxsize=None)
def calcular_costo_envio(destino,distancia,peso):
    costo_base=5
    costo_distancia=distancia *0.1
    cosato_peso=peso*0.2
    costo_total = costo_base+costo_distancia+cosato_peso
    return costo_total


#Ejemplo de uso
# //////////Sin memoizacion 
inicio = time.time()
destino_1 = "Ciudad A"
distancia_1 = 150
peso_1 = 2.5

costo_sin_memo_1 = calcular_costo_envio(destino_1,distancia_1,peso_1)

destino_2 = "Ciudad B"
distancia_2 = 100
peso_2 = 4.5
costo_sin_memo_2 = calcular_costo_envio(destino_2,distancia_2,peso_2)
final = time.time()


# //////////Con memoizacion 
inicio2 = time.time()
destino_1 = "Ciudad A"
distancia_1 = 150
peso_1 = 2.5

costo_con_memo_1 = calcular_costo_envio(destino_1,distancia_1,peso_1)

destino_2 = "Ciudad B"
distancia_2 = 100
peso_2 = 4.5
costo_con_memo_2 = calcular_costo_envio(destino_2,distancia_2,peso_2)
final2 = time.time()

print("Costo sin memo para Ciudad A es de : ", costo_sin_memo_1)
print("Costo sin memo para Ciudad B es de : ", costo_sin_memo_2)
print("Costo con memo para Ciudad A es de : ", costo_con_memo_1)
print("Costo con memo para Ciudad B es de : ", costo_con_memo_2)

print("Tiempo sin memoizacion es de : ", (final-inicio))
print("Tiempo con memoizacion es de : ", (final2-inicio2))