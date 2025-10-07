import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import messagebox
import os

# Leer el archivo CSV
try:
    df = pd.read_csv("netflixData.csv", encoding="utf-8", sep=",")
except FileNotFoundError:
    print("Error: El archivo 'netflixData.csv' no se encontró.")
    exit()

# Verificar columnas requeridas
required_cols = ["Title", "Director", "Cast"]
missing = [col for col in required_cols if col not in df.columns]
if missing:
    print(f"Columnas faltantes en el CSV: {missing}")
    exit()

# Limpiar espacios en columnas
for col in required_cols:
    df[col] = df[col].astype(str).str.strip()

# Eliminar filas con datos faltantes
df = df.dropna(subset=required_cols)

# Combinar columnas en una nueva columna 'features'
df["features"] = df["Director"] + " " + df["Cast"]

# Vectorización TF-IDF
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["features"])

# Cálculo de similaridades
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Mapeo de títulos a índices
df["Title"] = df["Title"].str.strip()
indices = pd.Series(df.index, index=df['Title'].str.lower()).drop_duplicates()

# Función para obtener recomendaciones
def get_recommendations(title, num=5):
    title = title.lower().strip()
    if title not in indices:
        return ["Título no encontrado."]
    
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:num+1]
    
    rec_indices = [i[0] for i in sim_scores]
    return df['Title'].iloc[rec_indices].tolist()

# ---------------- GUI ----------------

def buscar():
    entrada = entrada_titulo.get()
    recomendaciones = get_recommendations(entrada, num=5)

    if recomendaciones == ["Título no encontrado."]:
        messagebox.showerror("Error", f"El título '{entrada}' no se encontró.")
        resultado_texto.set("")
    else:
        texto = f"Recomendaciones para '{entrada}':\n" + "\n".join(recomendaciones)
        resultado_texto.set(texto)

# Crear ventana
ventana = tk.Tk()
ventana.title("Recomendador de Netflix")
ventana.geometry("450x350")

tk.Label(ventana, text="🎬 Ingresa una película o serie:", font=("Arial", 12)).pack(pady=10)
entrada_titulo = tk.Entry(ventana, width=40, font=("Arial", 11))
entrada_titulo.pack()

tk.Button(ventana, text="Recomendar", command=buscar, font=("Arial", 11)).pack(pady=10)

resultado_texto = tk.StringVar()
tk.Label(ventana, textvariable=resultado_texto, wraplength=400, justify="left", font=("Arial", 10)).pack(pady=10)

ventana.mainloop()
