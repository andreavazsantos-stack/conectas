from fastapi import FastAPI
import requests
from pydantic import BaseModel  
import armazenamento
import gastos as regras

app = FastAPI(title="Controle de Gastos")

@app.get("/gastos")
def listar():
    return armazenamento.carregar()

@app.get("/gastos/total")
def total():
    return {"total": regras.calcular_total(armazenamento.carregar())}

class Gasto(BaseModel):
    descricao: str
    valor: float    
    categoria: str

@app.post("/gastos")
def cadastrar(gasto: Gasto):
    lista = armazenamento.carregar()
    lista.append(gasto.model_dump())
    armazenamento.salvar(lista)
    return gasto