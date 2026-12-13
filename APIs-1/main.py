# pip install fastapi uvicorn pydantic
# pip freeze > requirements.txt
# uvicorn main:app --reload
from fastapi import FastAPI, HTTPException
from typing import List
from fastapi.middleware.cors import CORSMiddleware
from models import Tarefa

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens (em desenvolvimento)
    allow_methods=["*"],  # Permite todos os métodos
    allow_headers=["*"],  # Permite todos os headers
)

# Banco de dados em memória
tarefas: List[Tarefa] = [
    Tarefa(id=1, descricao="Estudar FastAPI", prioridade=1, concluida=False),
    Tarefa(id=2, descricao="Ler documentação", prioridade=2, concluida=True)
]

# Rotas
@app.get("/tarefas/", response_model=List[Tarefa])
def listar_tarefas():
    return tarefas

@app.get("/tarefas/{id}", response_model=Tarefa)
def listar_tarefa(id: int):
    for tarefa in tarefas:
        if tarefa.id == id:
            return tarefa
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.post("/tarefas/", response_model=Tarefa)
def criar_tarefa(tarefa: Tarefa):
    if any(t.id == tarefa.id for t in tarefas):
        raise HTTPException(status_code=400, detail="Já existe uma tarefa com este ID")
    tarefas.append(tarefa)
    return tarefa