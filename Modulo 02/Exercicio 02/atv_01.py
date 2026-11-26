import tkinter as tk

janela = tk.Tk()

janela.title("Minha Aplicação")
janela.geometry("300x200")
janela.resizable(False, False)

rotulo = tk.Label(
    janela,
    text="Olá, mundo!",
    font=("Arial", 14)
)

rotulo.pack(expand=True)

janela.mainloop()