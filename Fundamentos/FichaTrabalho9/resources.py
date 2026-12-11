from sqlalchemy.orm import sessionmaker
from models import *


Session = sessionmaker()
def registarCliente (c: Cliente):
    session  = Session(bind=db)
    cliente = session.query(Cliente).filter(Cliente.email == c.email).first() ## LInHa  ou none

    if cliente: 
        raise ValueError ("Já existe um cliente com este email")

    session.add(c)
    session.commit()
    print (f"Cliente {c.nome} registado com sucesso")
    session.close()

def registarProduto (p: Produto):
    with Session(bind=db) as session:
        session.add(p)
        session.commit()
        print (f"Produto {p.id} registado com sucesso")


def registarLinhaEncomenda (l: LinhaEncomenda):
    with Session(bind=db) as session:
        encomenda = session.query(Encomenda).filter(Encomenda.id == l.encomenda_id).first()
        if not encomenda:
            raise ValueError("Encomenda não encontrada com o id fornecido")
        produto = session.query(Produto).filter(Produto.id == l.produto_id).first()
        if not produto:
            raise ValueError("Produto não encontrado com o id fornecido")
        if l.preco_unitario < produto.preco:
            raise ValueError("O preço de venda não pode ser inferior ao preço de compra do produto")
        session.add(l)
        session.commit()
        print (f"Linha {l.id} registada com sucesso")


# def registarEncomenda (e: Encomenda):
#     with Session(bind=db) as session:
#         encomenda = session.query(Encomenda).filter(Encomenda.id == e.id).first()
#         if not encomenda:
#             raise ValueError("Encomenda não encontrada com o id fornecido")
#         produto = session.query(Produto).filter(Produto.id == e.produto_id).first()
#         if not produto:
#             raise ValueError("Produto não encontrado com o id fornecido")
#         precoCompra = produto.preco
#         if e.precoUnit < precoCompra:
#             raise ValueError("O preço de venda não pode ser inferior ao preço de compra do produto")
#         session.add(e)
#         session.commit()
#         print (f"Linha {e.id} registada com sucesso")