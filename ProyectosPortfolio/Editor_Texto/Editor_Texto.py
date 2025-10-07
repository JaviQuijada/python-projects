import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import scrolledtext

# Clase para las funcionalidades del editor 
class EditorTexto:
    # Ventana principal
    def __init__(self, root):
        self.root = root
        self.root.title("Editor de Texto")
        self.root.geometry("800x600")

        # Crear la barra de menú
        self.menu = tk.Menu(self.root)
        self.root.config(menu=self.menu)

        # Menú Archivo
        archivo_menu = tk.Menu(self.menu, tearoff=0)
        archivo_menu.add_command(label="Nuevo", command=self.nuevo_archivo)
        archivo_menu.add_command(label="Abrir", command=self.abrir_archivo)
        archivo_menu.add_command(label="Guardar", command=self.guardar_archivo)
        archivo_menu.add_separator()
        archivo_menu.add_command(label="Salir", command=self.root.quit)
        self.menu.add_cascade(label="Archivo", menu=archivo_menu)

        # Área de texto con scroll
        self.text_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, font=("Arial", 24))
        self.text_area.pack(fill=tk.BOTH, expand=1)

    # Funcion para nuevo archivo(limpiar texto anterior)
    def nuevo_archivo(self):
        self.text_area.delete(1.0, tk.END)

    # Funcion para abrir un archivo (.txt)
    def abrir_archivo(self):
        ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt")])
        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, contenido)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo abrir el archivo: {e}")

    # Funcion para guardar contenido
    def guardar_archivo(self):
        ruta_guardar = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Archivos de texto", "*.txt")])
        if ruta_guardar:
            try:
                with open(ruta_guardar, "w", encoding="utf-8") as archivo:
                    contenido = self.text_area.get(1.0, tk.END)
                    archivo.write(contenido)
                    messagebox.showinfo("Guardado", "Archivo guardado correctamente")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo: {e}")

# Crear la ventana principal
if __name__ == "__main__":
    ventana = tk.Tk()
    app = EditorTexto(ventana)
    ventana.mainloop()
