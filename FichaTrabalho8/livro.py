class Livro:
    def __init__(self,title,author,year,state ="disponivel"):
        self.titulo = title
        self.autor = author
        self.ano_publicacao = year
        self.estado = state

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.ano_publicacao}) [{self.estado}]"

    def emprestar(self):
        if self.estado == "disponivel":
            self.estado = "emprestado"
            return True
        return False

    def devolver(self):
        self.estado = "disponivel"