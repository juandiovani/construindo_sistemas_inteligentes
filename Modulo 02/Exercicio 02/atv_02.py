import tkinter as tk

contador = 0

def contar():
    global contador
    contador += 1
    rotulo.config(text=f"Cliques: {contador}")

janela = tk.Tk()
janela.title("Contador de cliques")
janela.geometry("300x200")

rotulo = tk.Label(janela, text="Cliques: 0", font=("Arial", 14))
rotulo.pack(pady=20)

botao = tk.Button(janela, text="Clique aqui", command=contar)
botao.pack()

janela.mainloop()