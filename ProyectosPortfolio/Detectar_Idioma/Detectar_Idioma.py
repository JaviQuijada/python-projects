from tkinter import Tk, Label, Entry, Button, StringVar
from langdetect import detect
import langdetect.lang_detect_exception

# Diccionario opcional para traducir códigos de idioma a nombres legibles
LANGUAGES = {
    'en': 'Inglés',
    'es': 'Español',
    'fr': 'Francés',
    'de': 'Alemán',
    'it': 'Italiano',
    'pt': 'Portugués',
    'nl': 'Neerlandés',
    'ru': 'Ruso',
    'ja': 'Japonés',
    'zh-cn': 'Chino (Simplificado)',
    'ar': 'Árabe',
    # Puedes añadir más si lo deseas
}

def detectar_idioma():
    texto = entrada_texto.get()
    try:
        idioma_codigo = detect(texto)
        idioma_nombre = LANGUAGES.get(idioma_codigo, idioma_codigo)
        resultado.set(f"Idioma detectado: {idioma_nombre} ({idioma_codigo})")
    except langdetect.lang_detect_exception.LangDetectException:
        resultado.set("No se pudo detectar el idioma. Por favor, ingresa más texto.")

# Crear ventana
ventana = Tk()
ventana.title("Detector de Idioma")
ventana.geometry("400x200")

# Widgets
Label(ventana, text="Ingresa el texto:").pack(pady=10)
entrada_texto = Entry(ventana, width=50)
entrada_texto.pack()

Button(ventana, text="Detectar Idioma", command=detectar_idioma).pack(pady=10)

resultado = StringVar()
Label(ventana, textvariable=resultado, font=("Arial", 12)).pack(pady=10)

# Iniciar la app
ventana.mainloop()
