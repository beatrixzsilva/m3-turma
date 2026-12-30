# Aula 3 · Buscar no IBGE os nomes mais comuns
# Para rodar, no terminal:  uv run python coletar_nomes.py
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
ENDERECO = "https://servicodados.ibge.gov.br/api/v2/censos/nomes"
CONSULTA = "maria"    # vai na ROTA: um nome, como maria ou jose, ou a palavra ranking
LOCALIDADE = "26"     # vai na QUERY: 26 é Pernambuco, 35 é São Paulo, BR é o Brasil todo

ARQUIVO_SAIDA = f"dados/nomes_{CONSULTA}_{LOCALIDADE}.json"
ARQUIVO_RESERVA = f"dados/reserva/nomes_{CONSULTA}_{LOCALIDADE}.json"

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
log = logging.getLogger("coletar_nomes")

# ---------- 1. Montar a rota ----------
# COMPLETE 1: troque None por  f"{ENDERECO}/{CONSULTA}"
url = None

if url is None:
    log.warning("Falta completar o passo 1: a URL, com o nome na rota")
    sys.exit(1)
log.info(f"Passo 1 certo. URL: {url}")

# ---------- 2. Montar a query ----------
# COMPLETE 2: troque None por  {"localidade": LOCALIDADE}
filtros = None

if filtros is None:
    log.warning("Falta completar o passo 2: os filtros da query")
    sys.exit(1)
log.info(f"Passo 2 certo. Filtros: {filtros}")

# ---------- 3. Pedir ao IBGE ----------
# O try tenta buscar. Se o IBGE ou a internet falhar, o except usa a cópia salva em dados/reserva.
# Este bloco vem pronto: só falta a linha do pedido.
try:
    # COMPLETE 3: troque None por  requests.get(url, params=filtros, timeout=10)
    resposta = None

    if resposta is None:
        log.warning("Falta completar o passo 3: o requests.get")
        sys.exit(1)

    log.info(f"Status {resposta.status_code} para {resposta.url}")
    if resposta.status_code == 404:
        log.error("404: esse endereço não existe. Confira a rota no passo 1")
        sys.exit(1)

    resposta.raise_for_status()   # outro status de erro, como o 500, vai para o except
    itens = resposta.json()       # o texto JSON vira uma lista do Python
except requests.RequestException:
    if not Path(ARQUIVO_RESERVA).exists():
        log.error("O IBGE não respondeu, e não há cópia salva desta consulta. Use maria, jose ou ranking, com 26 ou BR")
        sys.exit(1)
    sobre = json.loads(Path("dados/reserva/coleta.json").read_text(encoding="utf-8"))
    itens = json.loads(Path(ARQUIVO_RESERVA).read_text(encoding="utf-8"))
    log.warning(f"O IBGE não respondeu. Usando os dados salvos em {sobre['coletado_em']}")

# ---------- Mostrar o que veio ----------
# A resposta é uma lista com um item. Dentro dele, "res" guarda as linhas do resultado
linhas = []
for item in itens:
    log.info(f"Localidade que veio na resposta: {item['localidade']}")
    linhas = item["res"]
log.info(f"{len(linhas)} linhas na resposta")

for linha in linhas[:10]:
    if CONSULTA == "ranking":
        print(linha["ranking"], "-", linha["nome"], "-", linha["frequencia"], "pessoas")
    else:
        print(linha["periodo"], "-", linha["frequencia"], "pessoas")

# ---------- 4. Salvar do jeito que veio ----------
texto = json.dumps(itens, ensure_ascii=False, indent=2)   # ensure_ascii=False mantém os acentos
# COMPLETE 4: troque None por  Path(ARQUIVO_SAIDA).write_text(texto, encoding="utf-8")
salvou = None

if salvou is None:
    log.warning("Falta completar o passo 4: salvar o arquivo")
    sys.exit(1)
log.info(f"COLETA CONCLUÍDA. Arquivo salvo: {ARQUIVO_SAIDA}")
