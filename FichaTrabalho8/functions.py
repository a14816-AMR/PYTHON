from livro import Livro

def carregar_livros (nome_ficheiro):
    lista_livros = []
    with open(nome_ficheiro, "r") as f:
        conteudo = f.readlines()
        for linha in conteudo:
            livro = linha.split(";")
            if livro[3].strip() == 1:
                estado = "disponivel"
            else:
                estado = "emprestado"
            novo_livro = Livro (livro[0], livro[1], int(livro[2]), estado)
            lista_livros.append (novo_livro)
    return lista_livros

def contar_disponiveis(lista:list[Livro]):
    disponiveis = 0

    for livro in lista:
        if livro.estado == "disponivel":
            disponiveis += 1

    return disponiveis


def novo_livro ():
    print ("--------- NOVO LIVRO ---------")
    titulo = input("Titulo do livro: ")
    autor = input("Autor do livro: ")
    ano = int(input("Ano do livro: "))
    livro = Livro (titulo, autor, ano)
    return livro


def livro_mais_antigo (lista: list[Livro]):
    anos = [livro.ano for livro in lista]
    ano_antigo = min(anos)
    for livro in lista:
        if livro.ano == ano_antigo:
            return livro


def guardar_livros (nome_ficheiro, lista: list[Livro]):
    with open (nome_ficheiro, "w") as f:
        for livro in lista: 
            if livro.estado == "disponivel":
                estado = 1
            else:
                estado = 0
            f.writeline(f"{livro.titulo};{livro.autor};{livro.ano_publicacao};{estado}") 
    print("Dados guardados com sucesso")

def procurar_autor (lista:list[Livro], autor_a_pesquisar):
    for livro in lista:
        if livro.autor == autor_a_pesquisar:
            print(livro)