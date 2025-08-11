import tkinter as tk
from tkinter import messagebox
def calcularIMC():
    peso = float(txtPeso.get())
    altura = float(txtAltura.get())
    imc = peso / (altura * altura)
    messagebox.showinfo(
        title="Informacion",
        message=f"Su IMC es de: {imc}.",
    )

if imc < 18.5:
    lblEstado.config(text="Estado: Peso bajo.")
elif imc > 18.5 and imc < 24.9:
    lblEstado.config(text="Estado: Peso normal.")
elif imc > 25 and imc < 29.9:
    lblEstado.config(text="Estado: Sobrepeso")
elif imc > 30 and imc < 34.9:
    lblEstado.config(text="Estado: Obesidad tipo 1")
elif imc > 35 and imc < 39.9:
    lblEstado.config(text="Estado: Obesidad tipo 2")
elif imc >= 40:
    lblEstado.config(text="Estado: Obesidad tipo 3")

frmCalcular = tk.Tk()
frmCalcular.title = "Sistema para calcular el IMC"


#definir la cuadricula
#Columnas: 3, Filas: 5
#frmCalcular.rowconfigure(0, weight = 2) define cual peso de filas quiere que ocupe
frmCalcular.rowconfigure(0, weight = 1)
frmCalcular.rowconfigure(1, weight = 1)
frmCalcular.rowconfigure(2, weight = 1)
frmCalcular.rowconfigure(3, weight = 1)
frmCalcular.rowconfigure(4, weight = 1)
#Las columnas no pueden dar mas de 12 por que puede dar errores
frmCalcular.columnconfigure(0, weight = 3)
frmCalcular.columnconfigure(1, weight = 3)
frmCalcular.columnconfigure(2, weight = 3)


lblTitulo = tk.Label(
    frmCalcular, text = "Calculo de indice de masa corporal",
    font = ("Arial", 26, "bold")
)


lblTitulo.grid(row = 0, column = 0, columnspan = 3)

lblPeso = tk.Label(frmCalcular, text = "Peso:")
lblPeso.grid(row = 1, column = 0)

txtPeso = tk.Entry(frmCalcular)
txtPeso.grid(row = 1, column = 1, columnspan=2)

lblAltura = tk.Label(frmCalcular, text = "Altura:")
lblAltura.grid(row=2, column=0)
txtAltura = tk.Entry(frmCalcular)
txtAltura.grid(row=2, column=1, columnspan=2)

btnEjecutar = tk.Button(
    frmCalcular,
    text = "Calcular IMC",
    command=calcularIMC,
    )
btnEjecutar.grid(row=3, column=2)

lblEstado = tk.Label(frmCalcular, text = "Estado:")
lblEstado.grid(
    row=4,
    column=0,
    columnspan=3,
    padx=7,
    pady=7,
    sticky="W"
)


frmCalcular . mainloop


#En el archivo main siempre se hace la interfaz grafica.
#peso = float(input("Digite su peso en kg: "))
#
#altura = float(input("Digite su altura en metros: "))
#Formula para calcular el IMC
imc = peso/ (altura * altura)
#muestra el IMC
