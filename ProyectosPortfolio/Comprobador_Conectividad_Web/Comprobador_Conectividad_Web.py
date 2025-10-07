import urllib.request
import urllib.error
import tkinter as tk
from tkinter import messagebox

def comprobar_conectividad():
    url = entrada_url.get()

    # Asegurar que la URL comience con http:// o https://
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    try:
        respuesta = urllib.request.urlopen(url)
        codigo_estado = respuesta.getcode()

        if codigo_estado == 200:
            messagebox.showinfo("Estado del Sitio", f"✅ El sitio '{url}' está disponible (Código: 200).")
        else:
            messagebox.showwarning("Estado del Sitio", f"⚠️ El sitio respondió con el código {codigo_estado}.")
    except urllib.error.HTTPError as e:
        messagebox.showerror("Error HTTP", f"❌ Error HTTP {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        messagebox.showerror("Error de URL", f"❌ No se pudo acceder al sitio:\n{e.reason}")
    except Exception as e:
        messagebox.showerror("Error", f"❌ Ocurrió un error:\n{str(e)}")

# Crear ventana
ventana = tk.Tk()
ventana.title("Comprobador de Conectividad Web")
ventana.geometry("400x150")

# Etiqueta
etiqueta = tk.Label(ventana, text="Introduce una URL:")
etiqueta.pack(pady=10)

# Entrada de texto
entrada_url = tk.Entry(ventana, width=50)
entrada_url.pack()

# Botón
boton = tk.Button(ventana, text="Comprobar", command=comprobar_conectividad)
boton.pack(pady=10)

# Iniciar la aplicación
ventana.mainloop()
