import tkinter as tk

def calcular(operacao):
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())

        if operacao == "+":
            resultado = n1 + n2
        elif operacao == "-":
            resultado = n1 - n2
        elif operacao == "*":
            resultado = n1 * n2
        elif operacao == "/":
            if n2 == 0:
                label_resultado.config(text="Não é possível dividir por zero!")
                return
            resultado = n1 / n2

        label_resultado.config(text=f"Resultado: {resultado}")

    except ValueError:
        label_resultado.config(text="Digite valores numéricos válidos!")

janela = tk.Tk()
janela.title("Calculadora simples")
janela.geometry("350x250")

tk.Label(janela, text="Primeiro valor:").pack()
entrada1 = tk.Entry(janela)
entrada1.pack()

tk.Label(janela, text="Segundo valor:").pack()
entrada2 = tk.Entry(janela)
entrada2.pack()

tk.Button(janela, text="+", command=lambda: calcular("+")).pack(side="left", padx=15)
tk.Button(janela, text="-", command=lambda: calcular("-")).pack(side="left")
tk.Button(janela, text="*", command=lambda: calcular("*")).pack(side="left")
tk.Button(janela, text="/", command=lambda: calcular("/")).pack(side="left")

label_resultado = tk.Label(janela, text="Resultado:")
label_resultado.pack(pady=40)

janela.mainloop()