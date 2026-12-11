import os
from resources import *
from models import *

def menuPrincipal ():

    os.system('cls' if os.name == 'nt' else 'clear')
    
    print (" *** GESTÃO DE CLIENTES E PRODUTOS ***")
    print ("    1 - Gestão de Clientes")
    print ("    2 - Gestão de Produtos")
    print ("    3 - Gestão de Encomendas")

    menuSelecionado = int (input("Escolha uma opção: "))

    match menuSelecionado:
        case 1:
            menuClientes ()
        case 2:
            menuProdutos ()
        case 3:
            menuEncomendas ()

def menuClientes ():
    os.system('cls' if os.name == 'nt' else 'clear')
    print ("    GESTÃO DE CLIENTES")
    print ("    1 - Listar Clientes")
    print ("    2 - Adicionar Cliente")
    print ("    3 - Editar Cliente")
    print ("    4 - Eliminar Cliente")
    print ("    5 - Voltar ao menu principal")
    clienteSelecionado = int (input ("    Escolha uma opção: "))
    match clienteSelecionado:
        case 1:
            listarClientes ()
        case 2:
            print ("    Adicionar Cliente")
        case 3:
            print ("    Editar Cliente")
        case 4:
            print ("    Eliminar Cliente")
        case 5:
            print ("    Voltar ao menu principal")
            menuPrincipal ()

def menuProdutos ():
    os.system('cls' if os.name == 'nt' else 'clear')
    print ("    GESTÃO DE PRODUTOS")
    print ("    1 - Listar Produtos")
    print ("    2 - Adicionar Produto")
    print ("    3 - Editar Produto")
    print ("    4 - Eliminar Produto")
    print ("    5 - Voltar ao menu principal")
    produtoSelecionado = int (input ("    Escolha uma opção: "))
    match produtoSelecionado:
        case 1:
            listarProdutos ()
        case 2:
            print ("    Adicionar Produto")
        case 3:
            print ("    Editar Produto")
        case 4:
            print ("    Eliminar Produto")
        case 5:
            print ("    Voltar ao menu principal")
            menuPrincipal ()

def menuEncomendas ():

    os.system('cls' if os.name == 'nt' else 'clear')
    print ("    GESTÃO DE ENCOMENDAS")
    print ("    1 - Listar Encomendas")
    print ("    2 - Adicionar Encomenda")
    print ("    3 - Editar Encomenda")
    print ("    4 - Eliminar Encomenda")
    print ("    5 - Voltar ao menu principal")
    encomendaSelecionada = int (input ("    Escolha uma opção: "))
    match encomendaSelecionada:
        case 1:
            listarEncomendas ()
        case 2:
            print ("    Adicionar Encomenda")
        case 3:
            print ("    Editar Encomenda")
        case 4:
            print ("    Eliminar Encomenda")
        case 5:
            print ("    Voltar ao menu principal")
            menuPrincipal ()


## CRUD DE CLIENTES

def listarClientes ():
    os.system('cls' if os.name == 'nt' else 'clear')
    session = Session(bind=db)
    clientes = session.query(Cliente).all()
    session.close()

    print ("LISTA CLIENTES")
    print ()
    print (f"{'ID':<6} | {'NOME':^22} | {'EMAIL':^30} | {'TELEMOVEL':>15}")
    print ("-" * 82)
    for c in clientes:
        print (f"{c.id:<6} | {c.nome:<22.22} | {c.email or '-':<30.30} | {c.telemovel or '-':>15}")

def listarProdutos ():
    os.system('cls' if os.name == 'nt' else 'clear')
    session = Session(bind=db)
    produtos = session.query(Produto).all()
    session.close()

    print ("LISTA PRODUTOS")
    print ()
    print (f"{'ID':<6} | {'NOME':^22} | {'DESCRICAO':^30} | {'PRECO':>10}")
    print ("-" * 77)
    for p in produtos:
        preco = f"{p.preco:.2f}" if p.preco is not None else "-"
        print (f"{p.id:<6} | {p.produto:<22.22} | {p.descricao:<30.30} | {preco:>10}")


def listarEncomendas ():
    os.system('cls' if os.name == 'nt' else 'clear')
    session = Session(bind=db)
    encomendas = session.query(Encomenda).all()
    session.close()

    print ("LISTA ENCOMENDAS")
    print ()
    print (f"{'ID':<6} | {'CLIENTE':^22} | {'DATA':^15} | {'ESTADO':^15}")
    print ("-" * 70)
    for e in encomendas:
        data_str = e.data.strftime("%Y-%m-%d") if e.data else "-"
        estado_str = e.estado or "-"
        print (f"{e.id:<6} | {e.Cliente:<22} | {data_str:^15} | {estado_str:^15}")