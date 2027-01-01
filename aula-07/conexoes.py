# Aula 7 · As conexões com os dois bancos, num lugar só
# Você não precisa entender este arquivo. Os outros scripts e o notebook usam as funções daqui.

import os
import sys

from bson import json_util
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import DBAPIError

BANCO_DO_APLICATIVO = "cinema_app"


def parar(*linhas):
    print("PAREI AQUI:", linhas[0])
    for linha in linhas[1:]:
        print(linha)
    sys.exit(1)


def ler_env():
    """Confere o .env. O nome do banco é fixo para nunca mexer nos filmes da Aula 6."""
    load_dotenv(".env")
    porta = os.getenv("PG_PORTA") or ""
    if not os.getenv("PG_SENHA") or not porta.isdigit() or not os.getenv("MONGO_ENDERECO"):
        parar("falta o .env, ou falta alguma coisa dentro dele.", "Rode:  uv run python checar_ambiente.py")
    if os.getenv("MONGO_BANCO") != BANCO_DO_APLICATIVO:
        parar(
            f"no .env, a linha do banco do MongoDB precisa ser assim:  MONGO_BANCO={BANCO_DO_APLICATIVO}",
            "Você deve ter copiado o .env de outra aula. Nada foi mudado nos seus bancos.",
        )


def mongo_ligado():
    try:
        MongoClient(os.getenv("MONGO_ENDERECO"), serverSelectionTimeoutMS=3000).admin.command("ping")
        return True
    except (PyMongoError, ValueError):
        return False


def abrir_mongo():
    """Devolve a coleção filmes do banco do aplicativo."""
    ler_env()
    if not mongo_ligado():
        parar("o MongoDB não respondeu. Ele deve estar desligado.", "Rode:  uv run python checar_ambiente.py")
    cliente = MongoClient(os.getenv("MONGO_ENDERECO"), serverSelectionTimeoutMS=5000)
    return cliente[BANCO_DO_APLICATIVO]["filmes"]


def abrir_postgres():
    """Devolve a conexão com o Postgres (o mesmo create_engine da Aula 5)."""
    ler_env()
    endereco = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("PG_USUARIO"),
        password=os.getenv("PG_SENHA"),
        host=os.getenv("PG_HOST"),
        port=int(os.getenv("PG_PORTA")),
        database=os.getenv("PG_BANCO"),
    )
    # Se outro programa estiver segurando a tabela, espera 10 segundos e desiste
    engine = create_engine(endereco, connect_args={"options": "-c lock_timeout=10000", "connect_timeout": 5})
    try:
        with engine.connect() as conexao:
            conexao.execute(text("SELECT 1"))
    except (DBAPIError, UnicodeDecodeError):   # o Postgres em português pode causar o segundo
        parar("não consegui entrar no Postgres.", "Rode:  uv run python checar_ambiente.py")
    return engine


def ler_json(arquivo):
    """Lê um arquivo de documentos. O json_util entende as datas do MongoDB, e o json comum não."""
    with open(arquivo, encoding="utf-8") as aberto:
        return json_util.loads(aberto.read())


def gravar_json(documentos, arquivo):
    with open(arquivo, "w", encoding="utf-8") as aberto:
        aberto.write(json_util.dumps(documentos, ensure_ascii=False, indent=2))
