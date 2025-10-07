import tkinter as tk
from tkinter import messagebox
import datetime
import time
import threading
import random
import webbrowser

# Función para cargar URLs de YouTube desde el archivo
def cargar_urls(archivo):
    try:
        with open(archivo, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        messagebox.showerror("Error", f"No se encontró el archivo: {archivo}")
        return []

# Función para comprobar la hora y activar la alarma
def esperar_alarma(hora_objetivo, urls):
    while True:
        ahora = datetime.datetime.now().strftime("%H:%M")
        if ahora == hora_objetivo:
            reproducir_video_aleatorio(urls)
            break
        time.sleep(10)  # comprobación cada 10 segundos

# Función para reproducir un video aleatorio de YouTube
import subprocess

def reproducir_video_aleatorio(urls):
    if urls:
        url = random.choice(urls)
        try:
            subprocess.run(['powershell.exe', 'Start-Process', url])
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el navegador: {e}")
    else:
        messagebox.showinfo("Sin videos", "No hay URLs disponibles para reproducir.")


# Función que se ejecuta al presionar el botón
def establecer_alarma():
    hora = entrada_hora.get()
    try:
        datetime.datetime.strptime(hora, "%H:%M")
    except ValueError:
        messagebox.showerror("Formato inválido", "La hora debe tener formato HH:MM (24 horas).")
        return

    urls = cargar_urls("videos.txt")
    if not urls:
        return  # Si no hay URLs, no continuar

    hilo = threading.Thread(target=esperar_alarma, args=(hora, urls))
    hilo.daemon = True
    hilo.start()
    messagebox.showinfo("Alarma establecida", f"La alarma sonará a las {hora}")

# --------------------------
# Interfaz Gráfica con Tkinter
# --------------------------

ventana = tk.Tk()
ventana.title("Reloj Despertador YouTube")
ventana.geometry("300x220")
ventana.resizable(False, False)

titulo = tk.Label(ventana, text="⏰ Alarma YouTube", font=("Helvetica", 16))
titulo.pack(pady=10)

entrada_hora = tk.Entry(ventana, font=("Helvetica", 14), justify="center")
entrada_hora.insert(0, "07:00")  # hora por defecto
entrada_hora.pack(pady=10)

btn = tk.Button(ventana, text="Establecer Alarma", command=establecer_alarma, bg="green", fg="white", font=("Helvetica", 12))
btn.pack(pady=10)

reloj_actual = tk.Label(ventana, font=("Helvetica", 12))
reloj_actual.pack(pady=5)

def actualizar_hora():
    ahora = datetime.datetime.now().strftime("%H:%M:%S")
    reloj_actual.config(text=f"Hora actual: {ahora}")
    ventana.after(1000, actualizar_hora)

actualizar_hora()

ventana.mainloop()
