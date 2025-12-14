from fastapi import APIRouter
from models import Cliente, db
from sqlalchemy.orm import sessionmaker
from datetime import date
from fastapi import HTTPException
from pydantic import BaseModel


client_router = APIRouter (prefix="/client", tags=["Clientes"])



@client_router.get ("/")
async def status():
    return {"mensagem": "O servidor esta ativo"}


class ClienteCreate(BaseModel):
    nome: str
    email: str
    telefone: str
    data_cadastro: date

@client_router.post("/clientes")
async def novo_cliente(cliente: ClienteCreate):
    Session = sessionmaker(bind=db)
    session = Session()

    # Verifica se já existe um cliente com o mesmo email
    cliente_existente = session.query(Cliente).filter(Cliente.email == cliente.email).first()
    if cliente_existente:
        session.close()
        return {"mensagem": "Já existe um cliente com esse email"}

    novo_cliente = Cliente(
        nome=cliente.nome,
        email=cliente.email,
        telefone=cliente.telefone,
        data_cadastro=cliente.data_cadastro
    )

    session.add(novo_cliente)
    session.commit()
    session.close()

    return {"mensagem": "Cliente cadastrado com sucesso"}



@client_router.get("/clientes")
async def listar_clientes():
    Session = sessionmaker(bind=db)
    session = Session()

    clientes = session.query(Cliente).all()

    resultado = []
    for c in clientes:
        resultado.append({
            "id": c.id,
            "nome": c.nome,
            "email": c.email,
            "telefone": c.telefone,
            "data_cadastro": c.data_cadastro
        })

    session.close()
    return resultado

@client_router.get("/clientes/mais-antigo")
async def cliente_mais_antigo():
    Session = sessionmaker(bind=db)
    session = Session()

    cliente = (
        session.query(Cliente)
        .order_by(Cliente.data_cadastro.asc())
        .first()
    )

    if not cliente:
        session.close()
        raise HTTPException(status_code=404, detail="Nenhum cliente cadastrado")

    resultado = {
        "id": cliente.id,
        "nome": cliente.nome,
        "email": cliente.email,
        "telefone": cliente.telefone,
        "data_cadastro": cliente.data_cadastro
    }

    session.close()
    return resultado

@client_router.get("/clientes/{id}")
async def buscar_cliente_por_id(id: int):
    Session = sessionmaker(bind=db)
    session = Session()

    cliente = session.query(Cliente).filter(Cliente.id == id).first()

    if not cliente:
        session.close()
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    resultado = {
        "id": cliente.id,
        "nome": cliente.nome,
        "email": cliente.email,
        "telefone": cliente.telefone,
        "data_cadastro": cliente.data_cadastro
    }

    session.close()
    return resultado


@client_router.patch("/clientes/{id}")
async def atualizar_campo_cliente(
    id: int,
    campo: str,
    valor: str
):
    Session = sessionmaker(bind=db)
    session = Session()

    cliente = session.query(Cliente).filter(Cliente.id == id).first()

    if not cliente:
        session.close()
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    
    campos_permitidos = ["nome", "email", "telefone"]

    if campo not in campos_permitidos:
        session.close()
        raise HTTPException(status_code=400, detail="Campo inválido")

    setattr(cliente, campo, valor)

    session.commit()
    session.close()

    return {"mensagem": f"Campo '{campo}' atualizado com sucesso"}

@client_router.delete("/clientes/{id}")
async def remover_cliente(id: int):
    Session = sessionmaker(bind=db)
    session = Session()

    cliente = session.query(Cliente).filter(Cliente.id == id).first()

    if not cliente:
        session.close()
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    session.delete(cliente)
    session.commit()
    session.close()

    return {"mensagem": "Cliente removido com sucesso"}