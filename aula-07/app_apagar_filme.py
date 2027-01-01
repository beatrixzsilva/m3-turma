# Aula 7 · O aplicativo em uso: alguém apaga um filme
# Para rodar, no terminal:  uv run python app_apagar_filme.py
#
# Este script faz o papel do time do aplicativo. Ele só mexe no MongoDB.

from conexoes import abrir_mongo

colecao = abrir_mongo()
resposta = colecao.delete_one({"id_filme": "F15"})
if resposta.deleted_count == 1:
    print("O aplicativo apagou 1 filme")
else:
    print("O filme já tinha sido apagado: nada mudou")
print(f"MongoDB: {colecao.count_documents({})} filmes")
