from functions import *

nome_ficheiro = "livros.txt"
inventario = carregar_livros(nome_ficheiro)
for livro in inventario:
    print(livro)