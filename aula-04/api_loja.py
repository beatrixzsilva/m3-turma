# Aula 4 · A API da loja: este é o SERVIDOR
# Fica rodando no terminal da ESQUERDA. O comando para subir está no LEIA-ME.
# Os produtos são inventados.

import json
import math
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as ErroHTTP

# ---------- 1. Abrir a cozinha ----------
load_dotenv(override=True)   # lê o .env de novo sempre que o servidor reinicia
EXIGIR_TOKEN = (os.getenv("EXIGIR_TOKEN") or "nao").strip().lower()
TOKEN_SERVIDOR = (os.getenv("TOKEN_SERVIDOR") or "").strip()

app = FastAPI(title="API da Loja", description="Produtos inventados da rede de 40 lojas.")

# Os produtos ficam na memória: quando o servidor reinicia, tudo volta ao que está no arquivo
produtos = json.loads(Path("dados/produtos.json").read_text(encoding="utf-8"))
proximo_id = 1001   # os produtos criados na aula começam daqui

print(f"API DA LOJA: {len(produtos)} produtos carregados. Exige token: {EXIGIR_TOKEN}")


# ---------- 2. O formulário do produto ----------
# Esta classe diz quais campos um produto novo precisa ter e o tipo de cada um.
# Se um campo faltar ou vier com o tipo errado, o FastAPI recusa o pedido com 422.
class Produto(BaseModel):
    nome: str
    categoria: str
    marca: str
    preco: float = Field(gt=0, strict=True)   # número maior que zero, com ponto e sem aspas
    unidade: str = "un"                       # se não vier, vale "un"


# ---------- 3. O crachá ----------
# Só vale quando EXIGIR_TOKEN=sim no .env. Protege criar, trocar e apagar.
cracha = HTTPBearer(auto_error=False, description="Escreva o TOKEN_SERVIDOR que está no seu .env")


def conferir_token(recebido=Depends(cracha)):
    # O token chega no cabeçalho do pedido, assim:  Authorization: Bearer o-token
    if EXIGIR_TOKEN != "sim":
        return
    if recebido is None:
        raise HTTPException(status_code=401, detail="Faltou o token. Este pedido só entra com o crachá")
    if TOKEN_SERVIDOR == "" or recebido.credentials != TOKEN_SERVIDOR:
        raise HTTPException(status_code=401, detail="Token errado. Ele precisa ser igual ao TOKEN_SERVIDOR do .env")


# ---------- 4. As rotas ----------
# O @app.get diz: quando chegar um GET neste endereço, rode a função de baixo.
@app.get("/")
def inicio():
    return {"mensagem": "A API da loja está no ar. Abra /produtos ou /docs"}


# Os parâmetros que não estão no endereço vêm da query: /produtos?categoria=bebidas&preco_max=10
@app.get("/produtos")
def listar_produtos(
    pagina: int = Query(1, ge=1),     # começa em 1; ge=1 recusa zero e negativo
    tamanho: int = Query(20, ge=1),   # quantos produtos por página
    categoria: str | None = None,     # None quer dizer: se não vier, não filtra
    preco_max: float | None = None,
):
    escolhidos = []
    for produto in produtos:
        if categoria is not None and produto["categoria"] != categoria:
            continue   # não é desta categoria: pula para o próximo
        if preco_max is not None and produto["preco"] > preco_max:
            continue
        escolhidos.append(produto)

    # Corta só o pedaço da página pedida
    comeco = (pagina - 1) * tamanho
    total_paginas = math.ceil(len(escolhidos) / tamanho)   # arredonda para cima
    proxima = None
    if pagina < total_paginas:
        proxima = pagina + 1
    return {
        "pagina": pagina,
        "tamanho": tamanho,
        "total": len(escolhidos),
        "total_paginas": total_paginas,
        "proxima": proxima,
        "itens": escolhidos[comeco:comeco + tamanho],
    }


# O que está entre chaves vem da rota: em /produtos/7, o id vale 7
@app.get("/produtos/{id}")
def buscar_produto(id: int):
    for produto in produtos:
        if produto["id"] == id:
            return produto
    raise HTTPException(status_code=404, detail=f"Não existe produto com o id {id}")


# O produto chega no corpo do pedido (body), já conferido pelo formulário
@app.post("/produtos", status_code=201, dependencies=[Depends(conferir_token)])
def criar_produto(produto: Produto):
    global proximo_id   # avisa que vamos mudar a variável lá de cima
    novo = {"id": proximo_id, **produto.model_dump()}   # junta o id com os campos recebidos
    proximo_id = proximo_id + 1
    produtos.append(novo)
    return novo


@app.put("/produtos/{id}", dependencies=[Depends(conferir_token)])
def trocar_produto(id: int, produto: Produto):
    for posicao in range(len(produtos)):
        if produtos[posicao]["id"] == id:
            produtos[posicao] = {"id": id, **produto.model_dump()}
            return produtos[posicao]
    raise HTTPException(status_code=404, detail=f"Não existe produto com o id {id}")


@app.delete("/produtos/{id}", dependencies=[Depends(conferir_token)])
def apagar_produto(id: int):
    for produto in produtos:
        if produto["id"] == id:
            produtos.remove(produto)
            return {"mensagem": f"Produto {id} apagado"}
    raise HTTPException(status_code=404, detail=f"Não existe produto com o id {id}")


# =====================================================================
# PRÁTICA 1 · Um endereço novo: /categorias/bebidas?preco_max=10
# São duas lacunas, uma linha cada. Salve o arquivo e rode o conferir_pratica_1.py

preco_max = None   # enquanto a LACUNA 2 estiver vazia, vale este None (sem filtro). Não mexa aqui


# LACUNA 1: na linha de baixo, troque /lacuna-1 pelo endereço  /categorias/{categoria}
# Exemplo do mesmo formato:  @app.get("/produtos/{id}")
@app.get("/lacuna-1")
def listar_categoria(
    categoria: str,
    # LACUNA 2: na linha vazia de baixo, escreva o parâmetro preco_max, igual ao da função listar_produtos

):
    escolhidos = []
    for produto in produtos:
        if produto["categoria"] == categoria:
            if preco_max is None or produto["preco"] <= preco_max:
                escolhidos.append(produto)
    return {"categoria": categoria, "total": len(escolhidos), "itens": escolhidos}


# FIM DA PRÁTICA 1
# =====================================================================


# ---------- 5. Erros em português ----------
# Este bloco vem pronto e não precisa ser entendido: o FastAPI explica os erros em inglês,
# e aqui eles são traduzidos.
@app.exception_handler(ErroHTTP)
def traduzir_erro(pedido, erro):
    textos = {"Not Found": "Este endereço não existe na API",
              "Method Not Allowed": "Este endereço existe, mas não aceita este método"}
    return JSONResponse({"erro": textos.get(erro.detail, erro.detail)}, status_code=erro.status_code)


@app.exception_handler(RequestValidationError)
def traduzir_422(pedido, erro):
    problemas = []
    for item in erro.errors():
        campo = item["loc"][-1]
        tipo = item["type"]
        limites = item.get("ctx", {})
        if tipo == "json_invalid":
            problemas.append("O corpo do pedido não é um JSON válido: confira vírgulas, aspas e chaves")
        elif tipo == "missing":
            problemas.append(f"Falta o campo {campo}")
        elif tipo.startswith("float"):
            problemas.append(f"O campo {campo} precisa ser um número com ponto e sem aspas, como 8.99")
        elif tipo.startswith("int"):
            problemas.append(f"O campo {campo} precisa ser um número inteiro, como 7")
        elif tipo.startswith("string"):
            problemas.append(f"O campo {campo} precisa ser um texto entre aspas")
        elif tipo == "greater_than":
            problemas.append(f"O campo {campo} precisa ser maior que {limites['gt']:g}")
        elif tipo == "greater_than_equal":
            problemas.append(f"O campo {campo} precisa ser no mínimo {limites['ge']}")
        elif tipo == "less_than_equal":
            problemas.append(f"O campo {campo} precisa ser no máximo {limites['le']}")
        else:
            problemas.append(f"O campo {campo} não segue o formulário")
    return JSONResponse({"erro": "; ".join(problemas)}, status_code=422)
