
import tkinter as tk
import secrets
import string

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Generador seguro de contraseñas")
ventana.geometry("450x400")
ventana.configure(bg="#1e293b")

# Título de la aplicación
titulo = tk.Label(
    ventana,
    text="Generador seguro de contraseñas",
    font=("Arial", 16, "bold"),
    bg="#1e293b",
    fg="white"
)

titulo.pack(pady=20)

# Longitud de la contraseña
tk.Label(
    ventana,
    text="Longitud de la contraseña:",
    bg="#1e293b",
    fg="white",
    font=("Arial", 12)
).pack(pady=5)

longitud = tk.IntVar(value=16)

tk.Spinbox(
    ventana,
    from_=12,
    to=64,
    textvariable=longitud,
    width=10,
    font=("Arial", 12)
).pack(pady=5)

# Opciones de caracteres
mayusculas = tk.BooleanVar(value=True)
minusculas = tk.BooleanVar(value=True)
numeros = tk.BooleanVar(value=True)
especiales = tk.BooleanVar(value=True)

opciones = [
    ("Letras mayúsculas", mayusculas),
    ("Letras minúsculas", minusculas),
    ("Números", numeros),
    ("Caracteres especiales", especiales)
]

for texto, variable in opciones:
    tk.Checkbutton(
        ventana,
        text=texto,
        variable=variable,
        bg="#1e293b",
        fg="white",
        selectcolor="#334155",
        activebackground="#1e293b",
        activeforeground="white",
        font=("Arial", 11)
    ).pack(anchor="w", padx=50)

# Función para generar contraseñas
def generar_contrasena():
    caracteres = ""

    if mayusculas.get():
        caracteres += string.ascii_uppercase

    if minusculas.get():
        caracteres += string.ascii_lowercase

    if numeros.get():
        caracteres += string.digits

    if especiales.get():
        caracteres += string.punctuation

    if not caracteres:
        resultado.set("Selecciona alguna opción")
        return

    try:
        cantidad = longitud.get()

        if cantidad < 12 or cantidad > 64:
            resultado.set("Longitud entre 12 y 64")
            return

    except tk.TclError:
        resultado.set("Ingresa un número válido")
        return

    contrasena = ""

  
    grupos = []

    if mayusculas.get():
        grupos.append(string.ascii_uppercase)

    if minusculas.get():
        grupos.append(string.ascii_lowercase)

    if numeros.get():
        grupos.append(string.digits)

    if especiales.get():
        grupos.append(string.punctuation)

    while True:
        contrasena = ""

        for i in range(cantidad):
            contrasena += secrets.choice(caracteres)

        if all(any(c in grupo for c in contrasena)
               for grupo in grupos):
            break

    resultado.set(contrasena)



# Botón para generar contraseña
tk.Button(
    ventana,
    text="Generar contraseña",
    command=generar_contrasena,
    bg="#2563eb",
    fg="white",
    font=("Arial", 12, "bold"),
    width=25
).pack(pady=15)

# Mostrar la contraseña generada
resultado = tk.StringVar()

tk.Entry(
    ventana,
    textvariable=resultado,
    font=("Arial", 13),
    width=35,
    justify="center",
    state="readonly"
).pack(pady=5)

# Función para copiar la contraseña
def copiar_contrasena():
    contrasena = resultado.get()

    if contrasena and len(contrasena) == longitud_segura():
        ventana.clipboard_clear()
        ventana.clipboard_append(contrasena)
        estado.set("¡Contraseña copiada correctamente!")
    else:
        estado.set("Primero genera una contraseña válida")


def longitud_segura():
    try:
        return longitud.get()
    except tk.TclError:
        return 0


# Botón para copiar contraseña
tk.Button(
    ventana,
    text="Copiar contraseña",
    command=copiar_contrasena,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11, "bold"),
    width=25
).pack(pady=10)

# Mensaje de confirmación
estado = tk.StringVar()

tk.Label(
    ventana,
    textvariable=estado,
    bg="#1e293b",
    fg="#4ade80",
    font=("Arial", 10)
).pack(pady=5)

# Ampliar el tamaño de la ventana
ventana.geometry("450x500")

# Mantener la ventana abierta
ventana.mainloop()
