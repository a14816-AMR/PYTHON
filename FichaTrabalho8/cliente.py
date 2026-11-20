class cliente: 
    #Atributos da classe
    total_clientes = 0
    def __init__(self, nome, peso, altura):
        #Atributos da instância
        self.nome = nome
        self.peso = peso
        self.altura = altura
        cliente.total_clientes += 1

    #METÓDOS ESPECIAIS - DUNDER METHODS
    def __str__(self):
        return f"O/A Cliente {self.nome} tem {self.peso}kg e altura de {self.altura}cm"

    def __eq__(self, cl):
        return self.nome == cl.nome 

c1 = cliente("João", 80, 1.75)
c2 = cliente("Maria", 60, 1.65)
c3 = cliente("Maria", 90, 1.80)

if c1 == c2:
    print("ok")
if c2 == c3:
    print("segundo ok")

print(f"Total de clientes: {cliente.total_clientes}")


