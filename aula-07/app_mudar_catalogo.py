# Aula 7 · O aplicativo em uso: 3 filmes mudam e 2 são criados
# Para rodar, no terminal:  uv run python app_mudar_catalogo.py
#
# Este script faz o papel do time do aplicativo. Ele só mexe no MongoDB.
# Rodar duas vezes dá o mesmo resultado.

from datetime import datetime

from conexoes import abrir_mongo, ler_json, parar

colecao = abrir_mongo()
if colecao.count_documents({}) == 0:
    parar("o banco do aplicativo está vazio.", "Rode antes:  uv run python preparar_app.py")

print("O aplicativo mudou o catálogo:")
for filme in ler_json("dados/retrato_2_mudou.json"):
    if filme["atualizado_em"] >= datetime(2027, 1, 25):
        # troca o documento inteiro; se o filme não existir, cria (é o upsert)
        resposta = colecao.replace_one({"id_filme": filme["id_filme"]}, filme, upsert=True)
        if resposta.matched_count == 0:
            print(f"   novo:   {filme['id_filme']}  {filme['titulo']}")
        else:
            print(f"   mudou:  {filme['id_filme']}  {filme['titulo']}")
print(f"MongoDB: {colecao.count_documents({})} filmes")
