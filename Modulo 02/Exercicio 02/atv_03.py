import tkinter as tk

def cadastrar():
    nome = entrada_nome.get()
    idade = entrada_idade.get()
    email = entrada_email.get()

    if nome.strip() == "" or idade.strip() == "" or email.strip() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        resultado.config(
            text=f"Nome: {nome}\nIdade: {idade}\nE-mail: {email}"
        )

janela = tk.Tk()
janela.title("Cadastro")
janela.geometry("400x300")

tk.Label(janela, text="Nome:").grid(row=0, column=0, padx=10, pady=10)
entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=0, column=1)

tk.Label(janela, text="Idade:").grid(row=1, column=0, padx=10, pady=10)
entrada_idade = tk.Entry(janela)
entrada_idade.grid(row=1, column=1)

tk.Label(janela, text="E-mail:").grid(row=2, column=0, padx=10, pady=10)
entrada_email = tk.Entry(janela)
entrada_email.grid(row=2, column=1)

tk.Button(janela, text="Cadastrar", command=cadastrar).grid(
    row=3, column=1, pady=10
)

resultado = tk.Label(janela, text="")
resultado.grid(row=4, column=0, columnspan=2)

janela.mainloop()