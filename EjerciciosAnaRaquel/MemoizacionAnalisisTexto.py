import functools

@functools.lru_cache(maxsize=None)
def calcular_frecuencia_palabras(texto):
    # Procesamiento de texto
    texto=texto.lower()
    texto=re.sub(r'[^a-z\s]', '', texto) # Eliminar puntuacion o caracteres no desados 
    palabras=texto.split()

    # Excluir palabras comunes
    palabras_comunes = set(["el", "la", "los", "las", "de", "en", "y", "a", "con", "es", "un", "una", "para"])
    palabras=[palabra for palabra in palabras if palabra not in palabras_comunes]

    # Conteo con frecuencia
    #frecuencia={}
    #for palabra in palabras:
     #   frecuencia[palabra]=frecuencia.get(palabra,0)+1
    #return frecuencia    

# Ejemplo de uso 
texto_1 = "Este es un ejemplo de analisis de texto. Este texto tiene varias palabras repetidas."
texto_2 = "Otro ejemplo de Analisis de texto con palabras repetidas. Ejemplo y texto se repiten."
calcular_frecuencia_palabras(texto_1)