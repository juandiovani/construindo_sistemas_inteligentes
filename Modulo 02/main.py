import tkinter as tk


def cumprimentar():
    nome = entrada.get()

    if nome.strip() == "":
        resultado.config(text="Informe seu nome!")
    else:
        resultado.config(text=f"Olá, {nome}!")


janela = tk.Tk()

janela.title("Sistema de boas-vindas")
janela.geometry("400x250")
janela.resizable(False, False)

rotulo = tk.Label(janela, text="Digite seu nome:")
rotulo.pack(pady=10)

entrada = tk.Entry(janela, width=30)
entrada.pack(pady=5)

botao = tk.Button(
    janela,
    text="Confirmar",
    command=cumprimentar
)

botao.pack(pady=10)

resultado = tk.Label(janela, text="", font=("Arial", 14))
resultado.pack(pady=10)

janela.mainloop()