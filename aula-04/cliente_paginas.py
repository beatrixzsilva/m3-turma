# Aula 4 · Pedir a lista inteira, uma página de cada vez
# Para rodar, no terminal da DIREITA:  uv run python cliente_paginas.py
# Na aula, a professora mostra. Em casa, você roda (exercicios/4-api.md).

import logging
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

# ---------- Ler o .env e preparar o log ----------
load_dotenv()
ENDERECO = os.getenv("ENDERECO_API")
if not ENDERECO:
    print("PAREI AQUI: falta o .env, ou o ENDERECO_API dentro dele. Refaça o passo 5 do LEIA-ME.")
    sys.exit(1)

tamanho = os.getenv("TAMANHO_PAGINA") or ""
if not tamanho.isdigit() or int(tamanho) == 0:
    print("PAREI AQUI: o TAMANHO_PAGINA do .env precisa ser um número inteiro, como 20.")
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
log = logging.getLogger("cliente_paginas")

# O crachá: se o TOKEN_CLIENTE estiver preenchido no .env, ele vai no cabeçalho do pedido
token = os.getenv("TOKEN_CLIENTE")
cabecalhos = {}
if token:
    cabecalhos["Authorization"] = f"Bearer {token}"

PAUSA = 0.3   # segundos entre um pedido e outro: boas maneiras com quem atende


def servidor_fora():
    print(f"PAREI AQUI: o servidor não respondeu em {ENDERECO}. Ele está rodando no terminal da esquerda?")
    print("Se está, olhe a última linha de lá: pode ser erro de digitação no api_loja.py.")
    sys.exit(1)


# ---------- Pedir página por página ----------
todos = []
pedidos = 0
pagina = 1
while pagina is not None:   # a API manda "proxima": null na última página, e null vira None
    filtros = {"pagina": pagina, "tamanho": tamanho}
    try:
        resposta = requests.get(f"{ENDERECO}/produtos", params=filtros, headers=cabecalhos, timeout=5)
    except requests.RequestException:
        servidor_fora()
    if resposta.status_code != 200:
        log.error(f"A página {pagina} voltou com status {resposta.status_code}. Parei aqui")
        sys.exit(1)

    dados = resposta.json()
    todos.extend(dados["itens"])   # junta os produtos desta página aos anteriores
    pedidos = pedidos + 1
    log.info(f"Página {pagina} de {dados['total_paginas']}: {len(dados['itens'])} produtos. Próxima: {dados['proxima']}")

    pagina = dados["proxima"]
    time.sleep(PAUSA)

log.info(f"TERMINOU: {pedidos} pedidos, {len(todos)} produtos")
