from sqlalchemy import create_engine, event, Column, Integer,String, Float, Boolean, Date, DateTime, ForeignKey
from sqlalchemy.orm import Session, sessionmaker, declarative_base, sessionmaker
import json

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()


@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


class Cliente (Base):
    __tablename__ = "clientes"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(75), nullable=False)
    email = Column ("email", String (100), unique=True)
    telemovel = Column ("telemovel", String (15))

    def __init__(self, nome, email, telemovel):
        self.nome = nome
        self.email = email
        self.telemovel = telemovel


class Produto (Base):
    __tablename__ = "produtos"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    produto = Column("produto", String(75), nullable=False)
    descricao = Column ("descricao", String(150), nullable=False)
    preco = Column ("preco", Float (precision = 2))
    stock = Column ("stock", Integer, default=100 )


    def __init__ (self, produto, descricao, preco, stock=100):
        self.produto = produto
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__ (self):
        return f"{self.produto} (stock({self.stock}))"



class Encomenda (Base):
    __tablename__ = "encomendas"
    Cliente = Column("cliente",ForeignKey("clientes.id"))
    id = Column ("id", Integer, primary_key=True, autoincrement=True)
    data = Column("data", Date)
    estado = Column ("estado", String(15), default="pendente")

    def __init__ (self, cliente, data, estado = "pendente"):
        self.Cliente = cliente
        self.data = data 
        self.estado = estado 
    
    def __str__ (self):
        return f"Encomenda do cliente no. {self.Cliente} encontra-se no estado {self.estado}"


    def json(self):
        return {
            "dataEncomenda": self.data.strftime("%Y-%m-%d") if self.data else None,
            "estado": self.estado
        }
    
    @classmethod
    def estadoEmExecucao(cls):
        Session = sessionmaker()
        with Session(bind=db) as session:
            sql = session.query(cls).filter(cls.estado == "Em execução")
            listaEncomendas = [encomenda.json() for encomenda in listaEncomendas]
            with open("enc.json", "w", indent=4) as f:
                json.dump(listaEncomendas, f, indent=4)

class LinhaEncomenda(Base):
    # id, quantidade, preco_unitario, encomenda_id, produto_id
    __tablename__ = "linhaEncomenda"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    quantidade = Column("quantidade",Integer)
    preco_unitario = Column("preco_unitario",Float,nullable=False)
    encomenda_id = Column("encomenda_id",ForeignKey("encomendas.id"))
    produto_id = Column("produto_id",ForeignKey("produtos.id"))


    def __init__(self,quantidade,preco_unitario,encomenda_id,produto_id):
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario
        self.encomenda_id = encomenda_id
        self.produto_id = produto_id


    def __str__(self):
        return f"Encomenda no. {self.encomenda_id} - Produto no. {self.produto_id} ( {self.quantidade} Unidades )"