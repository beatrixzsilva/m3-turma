# Aula 7 · Confere se o seu computador está pronto para a aula
# Para rodar, no terminal:  uv run python checar_ambiente.py
#
# Você não precisa entender este código. Leia só o que ele mostra no terminal.
# Ele nunca mostra a sua senha.

import json
import os
import shutil
import socket
import sys
from pathlib import Path

problemas = []         # cada problema diz qual passo do LEIA-ME refazer
problemas_mongo = []   # separados: sem o MongoDB, dá para usar a reserva


def certo(texto):
    print("[ok]    ", texto)


def errado(texto, o_que_fazer, lista=problemas):
    print("[FALTA] ", texto)
    lista.append(o_que_fazer)


def porta_responde(servidor, numero):
    try:
        with socket.create_connection((servidor, numero), timeout=2):
            return True
    except OSError:
        return False


def consegue_entrar(valores, banco):
    """Tenta entrar no Postgres e devolve sim ou não. Não mostra a mensagem original, que vem em inglês."""
    try:
        conexao = psycopg2.connect(
            host=valores["PG_HOST"], port=valores["PG_PORTA"], user=valores["PG_USUARIO"],
            password=valores["PG_SENHA"], dbname=banco, connect_timeout=5,
        )
        conexao.close()
        return True
    except (psycopg2.Error, UnicodeDecodeError):   # com o Postgres em português, pode vir o segundo
        return False


def mongo_instalado():
    """Procura o programa do MongoDB nos lugares de sempre."""
    if shutil.which("mongod"):
        return True
    pasta = Path(os.getenv("ProgramFiles", "C:/Program Files")) / "MongoDB" / "Server"
    return len(list(pasta.glob("*/bin/mongod.exe"))) > 0


# Sem a pasta certa, nada mais funciona: para logo aqui
if not Path("pipeline_catalogo.py").exists():
    print("[FALTA]  O terminal não está na pasta aula-07.")
    print("O que fazer: passos 2 e 3 do LEIA-ME (abrir a pasta aula-07 no VS Code e abrir o terminal).")
    sys.exit(1)
certo("Terminal na pasta aula-07")

# Versão do Python
versao = f"{sys.version_info.major}.{sys.version_info.minor}"
if versao == "3.13":
    certo("Python 3.13")
else:
    errado(f"Python {versao}, e a aula usa o 3.13", "passo 4 (uv sync) e rode com: uv run python checar_ambiente.py")

# Pacotes
faltando = []
try:
    import ipykernel
except ImportError:
    faltando.append("ipykernel")
try:
    import pandas
except ImportError:
    faltando.append("pandas")
try:
    import sqlalchemy
except ImportError:
    faltando.append("sqlalchemy")
try:
    import psycopg2
except ImportError:
    faltando.append("psycopg2")
try:
    from dotenv import dotenv_values
except ImportError:
    faltando.append("python-dotenv")
try:
    from pymongo import MongoClient
    from pymongo.errors import PyMongoError
except ImportError:
    faltando.append("pymongo")
if faltando:
    errado("Pacotes que não achei: " + ", ".join(faltando), "passo 4 (uv sync)")
else:
    certo("Pacotes instalados")

# Arquivos de dados: quantos filmes cada retrato tem
esperado = {
    "dados/retrato_1_inicio.json": 40,
    "dados/retrato_2_mudou.json": 42,
    "dados/retrato_3_apagou.json": 41,
}
arquivos_ruins = []
for nome, filmes in esperado.items():
    try:
        if len(json.loads(Path(nome).read_text(encoding="utf-8"))) != filmes:
            arquivos_ruins.append(nome)
    except (OSError, ValueError):
        arquivos_ruins.append(nome)
for nome in ["conexoes.py", "preparar_app.py", "app_mudar_catalogo.py", "app_apagar_filme.py", "consultas_mongo.ipynb"]:
    if not Path(nome).exists():
        arquivos_ruins.append(nome)
if arquivos_ruins:
    errado("Arquivos que faltam ou mudaram: " + ", ".join(arquivos_ruins), "passo 1 (baixe a pasta de novo)")
else:
    certo("Arquivos da aula")

# .env (nunca mostra o que está dentro)
valores = {}
env_certo = False
if not Path(".env").exists():
    errado("Não achei o arquivo .env", "passo 5 (copiar o .env.exemplo)")
elif "python-dotenv" not in faltando:
    valores = dotenv_values(".env")
    vazios = []
    for nome in ["PG_HOST", "PG_PORTA", "PG_USUARIO", "PG_BANCO", "MONGO_ENDERECO", "MONGO_BANCO", "NIVEL_LOG"]:
        if not valores.get(nome):
            vazios.append(nome)
    if vazios:
        errado("No .env falta: " + ", ".join(vazios), "passo 5 (o .env de outra aula não serve: copie o desta pasta)")
    elif valores["MONGO_BANCO"] != "cinema_app":
        errado("No .env, a linha do banco precisa ser MONGO_BANCO=cinema_app", "passo 5 (o .env de outra aula não serve: copie o desta pasta)")
    elif not valores["PG_PORTA"].isdigit() or int(valores["PG_PORTA"]) > 65535:
        errado("No .env, a PG_PORTA precisa ser só o número (o normal é 5432)", "passo 5 (copiar o .env.exemplo)")
    elif valores["NIVEL_LOG"] not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
        errado("No .env, o NIVEL_LOG precisa ser DEBUG, INFO, WARNING ou ERROR", "passo 5 (copiar o .env.exemplo)")
    elif not valores.get("PG_SENHA"):
        errado("No .env, a PG_SENHA está vazia", "passo 6 (preencher a senha do Postgres e salvar o arquivo)")
    else:
        certo("Arquivo .env preenchido")
        env_certo = True

# Postgres: só dá para testar com o .env e os pacotes prontos
if env_certo and "psycopg2" not in faltando:
    servidor = valores["PG_HOST"]
    porta = int(valores["PG_PORTA"])
    if not porta_responde(servidor, porta):
        outra = None
        for numero in [5432, 5433, 5434]:
            if outra is None and numero != porta and porta_responde(servidor, numero):
                outra = numero
        if outra:
            errado(
                f"Ninguém responde na porta {porta}, mas a porta {outra} responde",
                f"\"Porta diferente\" no LEIA-ME (experimente PG_PORTA={outra} no .env)",
            )
        else:
            errado(f"O Postgres não respondeu na porta {porta}: ele deve estar desligado", "passo 7 (ligar o Postgres)")
    elif consegue_entrar(valores, valores["PG_BANCO"]):
        certo("Conexão com o Postgres")
    elif consegue_entrar(valores, "postgres") or consegue_entrar(valores, "template1"):
        errado(
            f"Entrei no Postgres, mas o banco \"{valores['PG_BANCO']}\" não existe",
            "passo 5 (no .env, use PG_BANCO=postgres)",
        )
    else:
        errado(
            "O Postgres está ligado, mas não aceitou o usuário ou a senha",
            "passo 6 (conferir PG_USUARIO e PG_SENHA)",
        )
else:
    print("[aviso]  Ainda não testei o Postgres: resolva antes o que falta acima.")

# MongoDB: não depende da senha do Postgres
if valores.get("MONGO_ENDERECO") and "pymongo" not in faltando:
    try:
        cliente = MongoClient(valores["MONGO_ENDERECO"], serverSelectionTimeoutMS=3000)
        cliente.admin.command("ping")   # um "alô" para o servidor
        certo("Conexão com o MongoDB")
    except (PyMongoError, ValueError):
        if not mongo_instalado():
            errado("Não achei o MongoDB neste computador", "\"Instalar o MongoDB e o Compass\" no LEIA-ME", problemas_mongo)
        elif "localhost:27017" not in valores["MONGO_ENDERECO"]:
            errado(
                "O MongoDB não respondeu no endereço que está no .env",
                "passo 5 (no .env, use MONGO_ENDERECO=mongodb://localhost:27017)",
                problemas_mongo,
            )
        else:
            errado("O MongoDB está instalado, mas não respondeu", "\"Ligar o MongoDB\" no LEIA-ME", problemas_mongo)
else:
    print("[aviso]  Ainda não testei o MongoDB: resolva antes o que falta acima.")

print()
if problemas or problemas_mongo:
    print("Ainda não. Refaça no LEIA-ME:")
    for problema in problemas + problemas_mongo:
        print("  -", problema)
    print("Depois rode de novo:  uv run python checar_ambiente.py")
    if not problemas:
        print()
        print("Só falta o MongoDB. Se não der para resolver antes da aula, use a reserva:")
        print("veja \"Sem o MongoDB\" no LEIA-ME. O pipeline funciona neste computador.")
    sys.exit(1)
print("Tudo pronto para a Aula 7")
print("Falta só o passo 9 do LEIA-ME: escolher o .venv no notebook.")
