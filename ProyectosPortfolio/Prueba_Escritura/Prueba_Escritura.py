import tkinter as tk
import time
import random

# Lista de frases para practicar
frases = [
    "El perro corre por el parque.",
    "Hoy es un buen día para aprender Python.",
    "La programación es divertida y desafiante.",
    "Siempre es útil practicar la escritura.",
    "Me gusta resolver problemas lógicos."
]

class PruebaEscritura:
    def __init__(self, root):
        self.root = root
        self.root.title("Prueba de Escritura Veloz")

        self.frase_objetivo = tk.StringVar()
        self.tiempo_inicio = 0

        #Definir una fuente genral grande
        fuente_grande = ("Helvetica", 24)
        fuente_titulo = ("Helvetica", 32)

        #---------------ELEMENTOS DE LA INTERFAZ--------------

        # Etiqueta de instrucciones de usuario
        self.label_instrucciones = tk.Label(root, text="Presiona 'Iniciar' para comenzar la prueba.", font=fuente_titulo)
        self.label_instrucciones.pack(pady=20)

        # Etiqueta donde se mostrara la frase a escribir
        self.label_frase = tk.Label(root, text="", font=fuente_grande, wraplength=800)
        self.label_frase.pack(pady=20)

        # Campo de entrada donde el usuario escribira la frase 
        self.entry_texto = tk.Entry(root, width=60, font=fuente_grande)
        self.entry_texto.pack(pady=20)

        # Boton para iniciar prueba
        self.boton_iniciar = tk.Button(root, text="Iniciar",font=fuente_grande, width=20, height=2, command=self.iniciar_prueba)
        self.boton_iniciar.pack(pady=10)

        # Boton para finalizar y enviar frase
        self.boton_enviar = tk.Button(root, text="Enviar",font=fuente_grande, width=20, height=2, command=self.verificar_texto)
        self.boton_enviar.pack(pady=10)

        # Muestra resultado
        self.resultado = tk.Label(root, text="", font=fuente_grande)
        self.resultado.pack(pady=20)


# --------FUNCIONES PRINCIPALES---------       

    # Funcion de ejecucion de boton 
    def iniciar_prueba(self):
        frase = random.choice(frases)
        self.frase_objetivo.set(frase)
        self.label_frase.config(text=frase)
        self.entry_texto.delete(0, tk.END)
        self.resultado.config(text="")
        self.tiempo_inicio = time.time()

    # Funcion para enviar frase
    def verificar_texto(self):
        texto_usuario = self.entry_texto.get()
        tiempo_final = time.time()
        tiempo_transcurrido = round(tiempo_final - self.tiempo_inicio, 2)

        # Comparacion de texto usuario/original
        if texto_usuario.strip() == self.frase_objetivo.get():
            mensaje = f"¡Correcto! Tiempo: {tiempo_transcurrido} segundos."
        else:
            mensaje = f"Texto incorrecto. Tiempo: {tiempo_transcurrido} segundos."

        self.resultado.config(text=mensaje) # Mostrar resultado

# Crear ventana principal
root = tk.Tk()
root.geometry("800x1000")  # Ancho x Alto de la ventana
app = PruebaEscritura(root)
root.mainloop()
