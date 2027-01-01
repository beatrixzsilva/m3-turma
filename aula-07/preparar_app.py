# Aula 7 · O ponto de partida, e também o botão de recomeçar
# Para rodar, no terminal:  uv run python preparar_app.py
#
# No MongoDB: põe os 40 filmes no banco cinema_app, o banco do aplicativo.
# No Postgres: apaga as tabelas catalogo_filmes e catalogo_elenco, se existirem.
# Os filmes da Aula 6 ficam em outro banco e em outras tabelas: este script não mexe neles.
# Os dados são sintéticos, gerados para a aula: filmes e pessoas não existem.

from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

from conexoes import abrir_mongo, abrir_postgres, ler_env, ler_json, mongo_ligado, parar

ler_env()
filmes = ler_json("dados/retrato_1_inicio.json")

# ---------- O banco do aplicativo ----------
if mongo_ligado():
    colecao = abrir_mongo()
    colecao.delete_many({})        # apaga o que tinha: {} quer dizer "todos"
    colecao.insert_many(filmes)
    print(f"MongoDB:  {colecao.count_documents({})} filmes no banco do aplicativo")
else:
    print("MongoDB:  não respondeu. Dá para seguir com a reserva: veja \"Sem o MongoDB\" no LEIA-ME")

# ---------- O banco do time de dados ----------
engine = abrir_postgres()
try:
    with engine.begin() as conexao:
        conexao.execute(text("DROP TABLE IF EXISTS catalogo_filmes, catalogo_elenco"))
except DBAPIError:
    parar("outro programa está usando as tabelas do catálogo.", "Feche a tabela no DBeaver e rode de novo.")
print("Postgres: sem as tabelas do catálogo, pronto para a primeira carga")
