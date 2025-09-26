# app/routes/http.py

from fastapi import APIRouter
from ..manager import ConnectionManager
#from ..database import get_history
from ..database import salvar_mensagem


router = APIRouter()
manager = ConnectionManager()

@router.get("/")
async def root():
    return {"message": "Bem-vindo! Conecte-se em /ws/{sala_id}?nickname=SeuNome"}

@router.get("/salas")
async def list_salas():
    return {sala_id: list(nicks.values()) for sala_id, nicks in manager.salas.items()}

@router.get("/historico/{sala_id}")
async def history(sala_id: str):
    return {"message": "Aqui teremos o histórico"}

@router.delete("/usuarios/{sala_id}/{nickname}")
async def desconectar(sala_id: str, nickname: str):
    desconectado = await manager.desconectar_usuario(sala_id, nickname)
    if desconectado:
        return {"message": "Desconectado"}
    else:
        return {"message": "Não foi possível desconectar " + nickname + " da sala " + sala_id}