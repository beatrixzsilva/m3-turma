# Aula 3 · Buscar na FIPE as marcas de veículos
# Para rodar, no terminal:  uv run python coletar_marcas.py
#
# Complete os 4 passos marcados com COMPLETE.

import json
import logging
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

# ---------- CONFIGURAÇÃO ----------
TIPO = "motos"   # motos ou carros
ENDERECO = "https://fipe.parallelum.com.br/api/v2"

# A API usa nomes em inglês. Este dicionário traduz do nosso jeito para o dela
TIPOS_NA_FIPE = {"motos": "motorcycles", "carros": "cars"}

if TIPO not in TIPOS_NA_FIPE:
    print(f"PAREI AQUI: o TIPO deve ser motos ou carros, e veio: {TIPO}")
    sys.exit(1)

ARQUIVO_SAIDA = f"dados/marcas_{TIPO}.json"
ARQUIVO_RESERVA = f"dados/reserva/marcas_{TIPO}.json"

# ---------- Preparar o log (igual ao da Parte 3) ----------
load_dotenv()
nivel = os.getenv("NIVEL_LOG")
if nivel not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
    print("PAREI AQUI: falta o .env, ou o NIVEL_LOG dentro dele não está certo.")
    print("Refaça o passo 5 do LEIA-ME.")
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
log = logging.getLogger("coletar_marcas")

# ---------- 1. Montar a URL ----------
# COMPLETE 1: troque as aspas vazias por  f"{ENDERECO}/{TIPOS_NA_FIPE[TIPO]}/brands"
url = ""

if url == "":
    log.warning("Falta completar o passo 1: a URL")
    sys.exit(1)

# ---------- 2. Buscar na FIPE ----------
# O try tenta buscar. Se a FIPE ou a internet falhar, o except usa os dados salvos.
# Este bloco vem pronto: a Aula 4 explica cada parte dele.
log.info(f"Buscando em {url}")
try:
    # COMPLETE 2: troque None por  requests.get(url, timeout=10)
    resposta = None

    if resposta is None:
        log.warning("Falta completar o passo 2: o requests.get")
        sys.exit(1)

    resposta.raise_for_status()   # se a FIPE responder com erro, vai para o except
    itens = resposta.json()       # o texto JSON vira uma lista de dicionários
except requests.RequestException:
    if not Path(ARQUIVO_RESERVA).exists():
        log.error("etapa de coleta: a FIPE não respondeu e não há dados salvos para este pedido")
        sys.exit(1)
    sobre = json.loads(Path("dados/reserva/coleta.json").read_text(encoding="utf-8"))
    itens = json.loads(Path(ARQUIVO_RESERVA).read_text(encoding="utf-8"))
    log.warning(f"A FIPE não respondeu. Usando os dados salvos em {sobre['coletado_em']}")

# ---------- 3. Contar o que aconteceu ----------
# COMPLETE 3: registre no log quantas marcas vieram, com  log.info(f"{len(itens)} marcas de {TIPO}")

# As 5 primeiras, para conferir. "code" é o código e "name" é o nome
for item in itens[:5]:
    print(item["code"], "-", item["name"])

# ---------- 4. Salvar do jeito que veio ----------
texto = json.dumps(itens, ensure_ascii=False, indent=2)   # ensure_ascii=False mantém os acentos
# COMPLETE 4: salve o texto, com  Path(ARQUIVO_SAIDA).write_text(texto, encoding="utf-8")

if Path(ARQUIVO_SAIDA).exists():
    log.info(f"Arquivo salvo: {ARQUIVO_SAIDA}")
else:
    log.warning("Falta completar o passo 4: salvar o arquivo")
