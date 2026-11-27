def view (inventario):
    for livro in inventario:
        print(f"Livro{["titulo"]} (Id {livro["id"]})")
        print(f"Autor: {livro["autor"]}; Stock: {livro["qtde"]}; Preco: {livro["preco"]} euros")
        print("-"*50)

def last_id(inventario):
    lista_ids= []
    for livro in inventario:
        lista_ids.append(livro["id"])
    return max(lista_ids)

def add(inventario):
    print(".......Novo livro .......\n")
    id = last_id(inventario)+1
    titulo = input("Livro: ")
    autor = input("Autor: ")
    qtde = input("Stock: ")
    preco = input("Preco de venda: ")
    livro = {"id": id, "titulo": titulo, "autor": autor, "qtde": qtde, "preco": preco}
    inventario.append(livro)

def atualizar_stock(id_pesquisa, inventario):
    encontrado = False
    for livro in inventario:
        if livro["id"] == id_pesquisa:
            livro["qtde"] = input("Stock atualizado: ")
            encontrado = True
    if not encontrado:
        print("Nenhum Livro com esse ID.")
