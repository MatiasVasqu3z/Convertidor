import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Conversor")

frm = ttk.Frame(root, padding=10)
frm.grid()


TIPOS = {
    "Temperatura": ["Celcius", "Farenheit", "Kelvin"],
    "Masa": ["Kilogramos", "Gramos"]
}

TODAS = ["Seleccione"] + TIPOS["Temperatura"] + TIPOS["Masa"]

select1 = tk.StringVar(value="Seleccione")
select2 = tk.StringVar(value="Seleccione")
valor = tk.StringVar()
resultado = tk.StringVar()


def filtrar(event=None):
    unidad = select1.get()

    for opciones in TIPOS.values():
        if unidad in opciones:
            combo2["values"] = opciones
            select2.set(opciones[0])
            return

    combo2["values"] = ["Seleccione"]
    select2.set("Seleccione")


def convertir():
    try:
        v = float(valor.get())
        o1 = select1.get()
        o2 = select2.get()

        if o1 in TIPOS["Temperatura"]:
            resultado.set(temperature(o1, o2, v))
        elif o1 in TIPOS["Masa"]:
            resultado.set(mass(o1, o2, v))

    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido")

def temperature(o1, o2, v):
    if o1 == o2:
        return v

    if o1 == "Celcius":
        return v * 9/5 + 32 if o2 == "Farenheit" else v + 273.15
    if o1 == "Farenheit":
        return (v - 32) * 5/9 if o2 == "Celcius" else (v - 32) * 5/9 + 273.15
    if o1 == "Kelvin":
        return v - 273.15 if o2 == "Celcius" else (v - 273.15) * 9/5 + 32

def mass(o1, o2, v):
    if o1 == o2:
        return v
    return v * 1000 if o1 == "Kilogramos" else v / 1000


ttk.Entry(frm, textvariable=valor, width=12).grid(row=0, column=0, padx=5)
ttk.Label(frm, text="→").grid(row=0, column=1)

combo1 = ttk.Combobox(frm, values=TODAS, textvariable=select1, state="readonly", width=15)
combo2 = ttk.Combobox(frm, values=["Seleccione"], textvariable=select2, state="readonly", width=15)

combo1.grid(row=1, column=0, padx=5, pady=5)
combo2.grid(row=1, column=1, padx=5, pady=5)

combo1.bind("<<ComboboxSelected>>", filtrar)

ttk.Button(frm, text="Convertir", command=convertir).grid(row=1, column=2, padx=5)

ttk.Label(frm, textvariable=resultado, font=("Arial", 12, "bold")).grid(
    row=2, column=0, columnspan=3, pady=5
)

root.mainloop()
