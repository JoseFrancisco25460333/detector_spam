import tkinter as tk
from tkinter import messagebox

def mostrar_mensaje():
    messagebox.showinfo("DMC","Aviso de gei")

ventana = tk.Tk()
ventana.title("Ventana simple")

label = tk.Label(ventana, text="Hola crack")
label.pack(pady=10)

label = tk.Label(ventana, text="¿Eres gei?")
label.pack(pady=10)

boton = tk.Button(ventana, text = "Haz click aquí", command=mostrar_mensaje)
boton.pack(pady=10)



ventana.mainloop()