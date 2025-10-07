# Importar librerias.
from newspaper import Article
from gtts import gTTS
import os
import platform

def url_audio(url):
    # Descargar y parsear articulo.
    articulo = Article(url, language='es')
    articulo.download()
    articulo.parse()

    texto = articulo.text

    if not texto.strip():
        print("No se pudo extraer el texto del articulo")
        return
    
    # Convertir texto a voz
    tts = gTTS(text=texto, lang='es')
    archivo_audio = "articulo.mp3"
    tts.save(archivo_audio)

# Reproducir audio (incluir diferentes sistemas operativos)
# Reproducir audio (adaptado para WSL también)
    so = platform.system()
    if "microsoft" in platform.uname().release.lower():  # Detecta si estás en WSL
        os.system(f"powershell.exe Start-Process {archivo_audio}")
    elif so == "Windows":
        os.system(f"start {archivo_audio}")
    elif so == "Linux":
        os.system(f"xdg-open {archivo_audio}")
    elif so == "Darwin":  # macOS
        os.system(f"open {archivo_audio}")
    else:
        print("Sistema operativo no soportado para reproducir audio.")
        print(f"El archivo se guardó como {archivo_audio}")



# Pedir al usuario una URL de algun articulo y llamar a funcion
if __name__ == "__main__":
    url = input("Introduce la URL del artículo: ")
    url_audio(url)



