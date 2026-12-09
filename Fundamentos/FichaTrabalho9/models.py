from sqlalchemy import create_engine, Column, Integer,String, Float, Boolean, Date, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///nome_base_dados")
Base = declarative_base()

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


    