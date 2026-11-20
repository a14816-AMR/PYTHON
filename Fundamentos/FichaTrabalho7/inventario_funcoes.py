from time import sleep
from os import system, path
from datetime import datetime
import json

ficheiro_log = "inventario.log"
ficheiro_json = "inventario.json"


def visualizar_log():

    """
    Permite visualizar o conteúdo do ficheiro de log, caso exista. Caso não exista, é apresentada uma mensagem de erro.
    """

    if not path.exists(ficheiro_log):
        print("Ficheiro inexistente ou outra localização!")
    else:
        with open(ficheiro_log,"r") as f:
            conteudo = f.readlines()
            for linha in conteudo:
                print(linha.strip())


def guardar_json(inventario):
    with open (ficheiro_json,"w") as f:
        json.dump(inventario,f, indent=4)
        print("Alteracao guardada com sucesso!")


def carregar_json():
    if not path.exists(ficheiro_json):
        print("Ficheiro inexistente ou outra localização!")
        sleep(2)
        system("cls")
        return []
    else:
        with open (ficheiro_json,"r") as f:
            inventario = json.load(f)
            print("Inventário carregado com sucesso!")
            sleep(2)
            system("cls")

def registar_log(mensagem):
    data = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    return f"[{data}] - {mensagem}\n"

def meu_decorador(funcao):
    def wrapper(*args, **kwargs):
        funcao(*args, **kwargs)
        sleep(3)
        system("cls")
    return wrapper

@meu_decorador
def view(inventario):
    if len(inventario) == 0:
        print("Não há livros no inventário atual!")
    else:
        for livro in inventario:
            print(f"{livro["titulo"]} (Id {livro["id"]})")
            print(f"Autor: {livro["autor"]}; Stock: {livro["qtde"]}; Preço atual: {livro["preco"]}")
            print("-"*40)

def novo_id(inventario):
    if len(inventario) == 0:
        return 1
    return inventario[len(inventario)-1]["id"] + 1

@meu_decorador
def add(inventario: list):
    print("DADOS DO LIVRO\n")
    titulo = input("Título: ")
    autor = input("Autor: ")
    stock = int(input("Qtde atual: "))
    preco = float(input("Preço de venda: "))

    livro = {"id": novo_id(inventario), "titulo": titulo, "autor": autor, "qtde": stock, "preco": preco}
    inventario.append(livro)
    with open(ficheiro_log,"a") as f:
        mensagem = f"Livro adicionado com sucesso: {titulo} ({livro["id"]})"
        f.write(registar_log(mensagem))
    guardar_json(inventario)

@meu_decorador
def update_stock(inventario):
    found = False
    id_search = int(input("Digite o id do livro para atualização do stock: "))
    for livro in inventario:
        if livro["id"] == id_search:
            stock_anterior = livro["qtde"]
            new_stock = int(input("Stock atual: "))
            livro["qtde"] = new_stock
            found = True
            with open(ficheiro_log,"a") as f:
                mensagem = f"Stock atualizado: {livro["titulo"]} ({livro["id"]}); Qtde anterior: {stock_anterior}; Qtde atual: {new_stock}   "
                f.write(registar_log(mensagem))
                guardar_json(inventario)
            break
    if not found:
        print("Não existe nenhum livro em stock com o id indicado")

@meu_decorador
def remove(inventario: list):
    found = False
    id_search = int(input("Digite o id do livro para remoção do inventário: "))
    for livro in inventario:
        if livro["id"] == id_search:
            inventario.remove(livro)
            found = True
            with open(ficheiro_log,"a") as f:
                mensagem = f"Livro removido: {livro["titulo"]} ({livro["id"]})"
                f.write(registar_log(mensagem))
            guardar_json(inventario)
            break
    if not found:
        print("Não existe nenhum livro em stock com o id indicado")

@meu_decorador
def search_by_author_or_title(inventario: list):
    found = False
    search = input("Digite o nome do livro ou do autor: ")
    for livro in inventario:
        autor: str = livro["autor"]
        titulo: str = livro["titulo"]
        if autor.find(search) >= 0 or titulo.find(search) >= 0:
            print(f"- {titulo} ({autor})")
            found = True
    if not found:
        print("Não existe nenhum livro em stock com o id indicado") 

@meu_decorador
def report(inventario):
    valor_inventario = 0
    for livro in inventario:
        valor_inventario += livro["qtde"] * livro["preco"]
    print(f"Valor atual do inventário: {round(valor_inventario,2)} euros")

def menu():
    print("GESTOR INVENTÁRIO\n")
    print("1- Visualizar inventário")
    print("2- Novo livro")
    print("3- Atualizar stock")
    print("4- Remover livro")
    print("5- Pesquisar livros por autor ou título")
    print("6- Valor atual em stock")
    print("7- Consultar histórico de operações")
    print("8- Carregar inventário")
    print("9- Sair")
    op = int(input("\nEscolha uma opção: "))
    return op