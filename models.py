from sqlalchemy import create_engine, Column, String, Integer, Date
from sqlalchemy.orm import declarative_base

db= create_engine("sqlite:///banco.db")


Base = declarative_base ()


class Cliente (Base):
    __tablename__= "clientes"

    id = Column ("id", Integer, primary_key=True, nullable=False, autoincrement=True)
    nome = Column ("nome", String)
    email = Column ("email", String, nullable=False)
    telefone= Column ("telefone", String)
    data_cadastro = Column("data_cadastro", Date )

    def __init__ (self, nome, email, telefone, data_cadastro):
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.data_cadastro = data_cadastro
