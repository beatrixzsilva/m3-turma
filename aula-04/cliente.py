# Aula 4 · O CLIENTE: pede a lista de produtos à API da loja
# Para rodar, no terminal da DIREITA:  uv run python cliente.py

import logging
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

# ---------- Ler o .env e preparar o log (igual à Aula 3) ----------
load_dotenv()
ENDERECO = os.getenv("ENDERECO_API")
if not ENDERECO:
    print("PAREI AQUI: falta o .env, ou o ENDERECO_API dentro dele. Refaça o passo 5 do LEIA-ME.")
    sys.exit(1)

nivel = os.getenv("NIVEL_LOG")
if nivel not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
    print("PAREI AQUI: o NIVEL_LOG do .env não está certo. Refaça o passo 5 do LEIA-ME.")
    sys.exit(1)
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    level=nivel,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("logs/coleta.log", encoding="utf-8"),
    ],
)
logging.getLogger("urllib3").setLevel(logging.WARNING)   # cala os detalhes internos, em inglês
log = logging.getLogger("cliente")


def servidor_fora():
    print(f"PAREI AQUI: o servidor não respondeu em {ENDERECO}. Ele está rodando no terminal da esquerda?")
    print("Se está, olhe a última linha de lá: pode ser erro de digitação no api_loja.py.")
    sys.exit(1)


# ---------- Pedir ----------
log.info(f"Pedindo GET {ENDERECO}/produtos")
try:
    resposta = requests.get(f"{ENDERECO}/produtos", timeout=5)
except requests.RequestException:
    servidor_fora()

log.info(f"Status: {resposta.status_code}")
if resposta.status_code != 200:
    log.error("O pedido não deu certo. Confira o ENDERECO_API no .env e o terminal da esquerda")
    sys.exit(1)

# ---------- Ler a resposta ----------
dados = resposta.json()   # o JSON vira um dicionário do Python
for produto in dados["itens"][:5]:
    print(produto["id"], "-", produto["nome"], "-", produto["marca"], "- R$", produto["preco"])
log.info(f"Vieram {len(dados['itens'])} produtos nesta resposta")
log.info(f"Total de produtos na loja: {dados['total']}")
print(f"PARA O CHAT: {resposta.status_code} · {dados['total']}")
