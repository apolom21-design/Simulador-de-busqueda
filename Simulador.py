import tkinter as tk

# --- Datos ---
Recomendaciones_busquedas = [
    "python",
    "postres dulces",
    "Proyectos financieros",
    "Machine Learning",
    "Semana de la moda",
    "Tendencias Mundiales",
    "pan dulce",
    "Van gogh",
    "Automatización",
    "IA",
    "Derechos humanos",
    "Identidad de género",
    "Finanzas personales",
    "Invasión a Venezuela",
    "¿Qué son los tralaleritos?",
    "Brainrots",
    "Orcalero Orcala",
    "Tik tok China",
    "Viruela",
    "Tifus",
    "Fiebre amarilla",
    "Github",
    "Saxofon",
    "zoo",
]


# --- Funciones ---
def obtener_sugerencias(busqueda):
    return [item for item in Recomendaciones_busquedas if busqueda.lower() in item.lower()]


def actualizar_sugerencias(event=None):
    busqueda = entrada.get().strip()

    lista_sugerencias.delete(0, tk.END)  # limpiar sugerencias previas

    if not busqueda:
        resultado.set("")
        return

    if busqueda.lower() == "no se que buscar":
        resultado.set("Ten un bonito día 🌞")
        return
    
    if busqueda.lower() == "que dicen los tralaleritos":
        resultado.set("Los tralaleritos dicen que siiiiiii")
        return
    
    if busqueda.lower() == "Lucho":
        resultado.set("eres mi razón de vivir, nunca lo olvides, tqm abuelo")
        return

    sugerencias = obtener_sugerencias(busqueda)
    if sugerencias:
        for s in sugerencias:
            lista_sugerencias.insert(tk.END, s)
        resultado.set("Resultados sugeridos:")
    else:
        resultado.set("⚠️ No se encontraron sugerencias.")


# --- Interfaz ---
ventana = tk.Tk()
ventana.title("🎀Buscador :3🎀")
ventana.geometry("700x500")
ventana.config(bg="#EECBF2")

# Barra superior tipo navegador
frame_superior = tk.Frame(ventana, bg="#E2ABED", height=50)
frame_superior.pack(fill="x")

etiqueta = tk.Label(frame_superior, text="🎀 Buscar:", bg="#E2ABED", font=("Arial", 12))
etiqueta.pack(side="left", padx=10, pady=10)

entrada = tk.Entry(frame_superior, width=60, bg="#EECBF2", font=("Arial", 12))
entrada.pack(side="left", padx=5, pady=10)
entrada.bind("<KeyRelease>", actualizar_sugerencias)  # autocompletado en tiempo real

# Resultados
resultado = tk.StringVar()
label_resultado = tk.Label(ventana, textvariable=resultado, bg="#EECBF2", font=("Arial", 12, "bold"))
label_resultado.pack(pady=10)

# Lista de sugerencias
lista_sugerencias = tk.Listbox(ventana, width=80, height=15, bg="#E2ABED",font=("Arial", 11))
lista_sugerencias.pack(pady=5)

ventana.mainloop()