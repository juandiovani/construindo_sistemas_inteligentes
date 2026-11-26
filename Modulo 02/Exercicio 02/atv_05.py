import tkinter as tk

class Personagem:
    def __init__(self, nome, classe, nivel, vida):
        self.nome = nome
        self.classe = classe
        self.nivel = nivel
        self.vida = vida

    def apresentar(self):
        return f"{self.nome} | {self.classe} | Nível: {self.nivel} | Vida: {self.vida}"


personagens = []

def cadastrar():
    nome = entrada_nome.get()
    classe = entrada_classe.get()
    nivel = entrada_nivel.get()
    vida = entrada_vida.get()

    if not nome.strip() or not classe.strip() or not nivel.strip() or not vida.strip():
        resultado.config(text="Preencha todos os campos!")
        return

    try:
        personagem = Personagem(nome, classe, int(nivel), int(vida))
    except ValueError:
        resultado.config(text="Nível e vida devem ser números!")
        return

    personagens.append(personagem)

    lista.delete(0, tk.END)

    for p in personagens:
        lista.insert(tk.END, p.apresentar())

    resultado.config(text="Personagem cadastrado com sucesso!")

janela = tk.Tk()
janela.title("Cadastro de personagens")
janela.geometry("500x400")

tk.Label(janela, text="Nome:").pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

tk.Label(janela, text="Classe:").pack()
entrada_classe = tk.Entry(janela)
entrada_classe.pack()

tk.Label(janela, text="Nível:").pack()
entrada_nivel = tk.Entry(janela)
entrada_nivel.pack()

tk.Label(janela, text="Pontos de vida:").pack()
entrada_vida = tk.Entry(janela)
entrada_vida.pack()

tk.Button(
    janela,
    text="Cadastrar personagem",
    command=cadastrar
).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

lista = tk.Listbox(janela, width=60)
lista.pack(pady=10)

janela.mainloop()                