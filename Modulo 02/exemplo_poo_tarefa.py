class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.status = "Pendente"

    def resumo(self):
        print(f"Descrição: {self.descricao}\nStatus: {self.status}")

    def concluir(self):
        if self.status == "Concluido":
            return f"{self.descricao} já está concluida!"            
  
tarefa_01 = Tarefa("Aprender Python")
tarefa_02 = Tarefa("Estudar Lógica de Programação")
tarefa_03 = Tarefa("Jogar God Of War e The Last Of Us")
