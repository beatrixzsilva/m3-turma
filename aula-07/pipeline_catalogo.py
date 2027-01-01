# Aula 7 · O catálogo: do MongoDB do aplicativo para o Postgres do time de dados
# Para rodar, no terminal:  uv run python pipeline_catalogo.py
#
# Antes da primeira vez, rode:  uv run python preparar_app.py
# Os dados são sintéticos, gerados para a aula.

import logging
import os
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd
from sqlalchemy import inspect, text
from sqlalchemy.exc import SQLAlchemyError

from conexoes import abrir_mongo, abrir_postgres, gravar_json, ler_json

# ---------- CONFIGURAÇÃO ----------
FONTE = "mongo"      # "mongo" ou "reserva" (para quem está sem o MongoDB)
RETRATO = "dados/retrato_1_inicio.json"   # só vale na reserva: o LEIA-ME diz quando trocar

# ---------- O Postgres e o log (como nas Aulas 5 e 6) ----------
if FONTE not in ["mongo", "reserva"]:
    print('PAREI AQUI: a FONTE, no topo do arquivo, precisa ser "mongo" ou "reserva"')
    sys.exit(1)
engine = abrir_postgres()

Path("logs").mkdir(exist_ok=True)
Path("bruto").mkdir(exist_ok=True)
logging.basicConfig(
    level=os.getenv("NIVEL_LOG") or "INFO",
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.StreamHandler(),                                      # mostra no terminal
        logging.FileHandler("logs/pipeline.log", encoding="utf-8"),   # e guarda no arquivo
    ],
)
log = logging.getLogger("pipeline_catalogo")


# ---------- 1. DESCOBRIR A MARCA: até onde a última carga chegou? ----------
def descobrir_marca():
    if not inspect(engine).has_table("catalogo_filmes"):
        log.info("1. marca: a tabela ainda não existe, então vem tudo")
        return None
    with engine.connect() as conexao:
        marca = conexao.execute(text("SELECT MAX(atualizado_em) FROM catalogo_filmes")).scalar()
    log.info(f"1. marca: a última data gravada é {marca}")
    return marca


# ---------- 2. EXTRAIR: o que mudou depois da marca? ----------
def extrair(marca):
    if FONTE == "reserva":
        filmes = []
        for filme in ler_json(RETRATO):
            if marca is None or filme["atualizado_em"] > marca:
                filmes.append(filme)
    else:
        filtro = {}                                        # sem marca: todos
        if marca is not None:
            filtro = {"atualizado_em": {"$gt": marca}}     # com marca: só o que mudou depois dela
        filmes = list(colecao.find(filtro))
    log.info(f"2. extrair: {len(filmes)} filmes para copiar")
    return filmes


# ---------- 3. GUARDAR O BRUTO: como chegou, sem mexer ----------
def guardar_bruto(filmes):
    arquivo = "bruto/catalogo_" + datetime.now().strftime("%Y-%m-%d_%Hh%Mm%Ss") + ".json"
    gravar_json(filmes, arquivo)
    log.info(f"3. bruto: {arquivo}")


# ---------- 4. ACHATAR: de documento para linhas ----------
def achatar(filmes):
    linhas_filmes = []
    linhas_elenco = []
    for filme in filmes:
        linhas_filmes.append({
            "id_filme": filme["id_filme"],
            "titulo": filme["titulo"],
            "ano": filme["ano"],
            "generos": ", ".join(filme["generos"]),          # a lista vira um texto só
            "duracao_min": filme["duracao_min"],
            "classificacao": filme.get("classificacao"),     # se o campo não existir, fica vazio
            "atualizado_em": filme["atualizado_em"],
        })
        for pessoa in filme["elenco"]:
            linhas_elenco.append({
                "id_filme": filme["id_filme"],               # a ligação com a tabela de filmes
                "id_ator": pessoa["id_ator"],
                "nome": pessoa["nome"],
                "personagem": pessoa["personagem"],
            })
    tabela_filmes = pd.DataFrame(linhas_filmes)
    tabela_elenco = pd.DataFrame(linhas_elenco)
    log.info(f"4. achatar: {len(tabela_filmes)} linhas de filmes e {len(tabela_elenco)} de elenco")
    return tabela_filmes, tabela_elenco


# ---------- 5. CONFERIR: pode carregar? ----------
def conferir(tabela_filmes, tabela_elenco):
    problemas = []
    if tabela_filmes["id_filme"].duplicated().any():
        problemas.append("há filme repetido")
    if tabela_filmes["titulo"].isna().any():
        problemas.append("há filme sem título")
    if not pd.api.types.is_datetime64_any_dtype(tabela_filmes["atualizado_em"]):
        problemas.append("há atualizado_em que não é data (pode estar como texto)")
    if tabela_filmes["atualizado_em"].isna().any():
        problemas.append("há filme sem atualizado_em")
    sem_elenco = tabela_filmes[~tabela_filmes["id_filme"].isin(tabela_elenco["id_filme"])]
    if len(sem_elenco) > 0:
        problemas.append("há filme sem ninguém no elenco: " + ", ".join(sem_elenco["id_filme"]))

    # Classificação vazia pode acontecer: só avisa, não para
    sem_classificacao = tabela_filmes[tabela_filmes["classificacao"].isna()]
    if len(sem_classificacao) > 0:
        log.warning("5. conferir: filme sem classificação: " + ", ".join(sem_classificacao["id_filme"]))
    return problemas


# ---------- 6. CARREGAR: apagar e inserir de novo, só os filmes que chegaram ----------
def carregar(tabela_filmes, tabela_elenco):
    tem_tabelas = inspect(engine).has_table("catalogo_filmes")
    # Tudo o que está dentro do "with" é uma transação: ou acontece tudo, ou nada muda
    with engine.begin() as conexao:
        if tem_tabelas:
            for id_filme in tabela_filmes["id_filme"]:
                conexao.execute(text("DELETE FROM catalogo_filmes WHERE id_filme = :id"), {"id": id_filme})
                conexao.execute(text("DELETE FROM catalogo_elenco WHERE id_filme = :id"), {"id": id_filme})
        tabela_filmes.to_sql("catalogo_filmes", conexao, if_exists="append", index=False)
        tabela_elenco.to_sql("catalogo_elenco", conexao, if_exists="append", index=False)
    log.info("6. carregar: gravado nas duas tabelas")


# ---------- 7. RECONCILIAR: os dois lados batem? ----------
def reconciliar():
    # O lado do aplicativo. Aqui vêm todos os filmes, mas só os dois campos da conta
    if FONTE == "reserva":
        no_aplicativo = ler_json(RETRATO)
    else:
        no_aplicativo = list(colecao.find({}, {"elenco": 1, "atualizado_em": 1}))
    elenco_app = 0
    ultima_app = None
    for filme in no_aplicativo:
        elenco_app = elenco_app + len(filme["elenco"])
        if ultima_app is None or filme["atualizado_em"] > ultima_app:
            ultima_app = filme["atualizado_em"]

    # O lado do Postgres
    with engine.connect() as conexao:
        filmes_pg = conexao.execute(text("SELECT COUNT(*) FROM catalogo_filmes")).scalar()
        elenco_pg = conexao.execute(text("SELECT COUNT(*) FROM catalogo_elenco")).scalar()
        ultima_pg = conexao.execute(text("SELECT MAX(atualizado_em) FROM catalogo_filmes")).scalar()

    log.info("7. reconciliar: aplicativo x Postgres")
    log.info(f"      filmes:      {len(no_aplicativo)} x {filmes_pg}")
    log.info(f"      elenco:      {elenco_app} x {elenco_pg}")
    log.info(f"      última data: {ultima_app} x {ultima_pg}")
    if len(no_aplicativo) == filmes_pg and elenco_app == elenco_pg and ultima_app == ultima_pg:
        log.info("Os dois lados batem")
    else:
        log.warning("Os dois lados NÃO batem: é preciso investigar")


# ---------- O pipeline: as etapas, em sequência ----------
log.info(f"Começou o pipeline do catálogo (fonte: {FONTE})")
if FONTE == "mongo":
    colecao = abrir_mongo()
    if colecao.count_documents({}) == 0:
        log.error("O banco do aplicativo está vazio. Rode antes: uv run python preparar_app.py")
        sys.exit(1)

try:
    marca = descobrir_marca()
    filmes = extrair(marca)

    if len(filmes) == 0:
        log.info("Nada mudou desde a última carga: nada para gravar")
    else:
        guardar_bruto(filmes)
        tabela_filmes, tabela_elenco = achatar(filmes)
        problemas = conferir(tabela_filmes, tabela_elenco)
        if len(problemas) > 0:
            log.error("5. conferir: PAREI. Nada foi gravado no Postgres")
            for problema in problemas:
                log.error(f"      - {problema}")
            sys.exit(1)
        log.info("5. conferir: tudo certo, pode carregar")
        carregar(tabela_filmes, tabela_elenco)

    reconciliar()
except FileNotFoundError:
    log.error("Não achei o arquivo do RETRATO. Confira essa linha, no topo do arquivo")
    sys.exit(1)
except (SQLAlchemyError, pd.errors.DatabaseError, UnicodeDecodeError):
    log.error("Não consegui gravar ou ler no Postgres. O que já estava lá não mudou")
    log.error("Feche as tabelas no DBeaver e rode de novo. Se repetir, rode o preparar_app.py")
    sys.exit(1)

log.info("Terminou o pipeline")
