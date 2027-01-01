# Aula 4 · Confere a PRÁTICA 1
# Para rodar, no terminal da DIREITA:  uv run python conferir_pratica_1.py
# Você não precisa entender este código. Leia só o que ele mostra.

import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
ENDERECO = os.getenv("ENDERECO_API")
if not ENDERECO:
    print("PAREI AQUI: falta o .env, ou o ENDERECO_API dentro dele. Refaça o passo 5 do LEIA-ME.")
    sys.exit(1)

# O crachá: se o TOKEN_CLIENTE estiver preenchido no .env, ele vai no cabeçalho do pedido
token = os.getenv("TOKEN_CLIENTE")
cabecalhos = {}
if token:
    cabecalhos["Authorization"] = f"Bearer {token}"


def servidor_fora():
    print(f"PAREI AQUI: o servidor não respondeu em {ENDERECO}. Ele está rodando no terminal da esquerda?")
    print("Se está, olhe a última linha de lá: pode ser erro de digitação no api_loja.py.")
    sys.exit(1)


def pedir(caminho, filtros):
    try:
        return requests.get(ENDERECO + caminho, params=filtros, headers=cabecalhos, timeout=5)
    except requests.RequestException:
        servidor_fora()


def ainda_nao(texto):
    print("AINDA NÃO:", texto)
    sys.exit(1)


resposta = pedir("/categorias/bebidas", {"preco_max": 10})
if resposta.status_code == 404:
    ainda_nao("A rota ainda não existe (404). Confira a LACUNA 1 e salve o arquivo.")
if resposta.status_code == 422:
    ainda_nao("A rota existe, mas o nome entre as chaves precisa ser categoria. Confira a LACUNA 1.")
if resposta.status_code == 500:
    ainda_nao("O servidor quebrou (500). Falta o tipo do preco_max: ele precisa ser float. Confira a LACUNA 2.")
if resposta.status_code != 200:
    ainda_nao(f"Voltou o status {resposta.status_code}, e o esperado era 200. Olhe o terminal da esquerda.")

try:
    itens = resposta.json()["itens"]
except (ValueError, KeyError, TypeError):
    ainda_nao("A resposta veio diferente do esperado. Desfaça as mudanças fora das duas lacunas.")

for produto in itens:
    if produto["preco"] > 10:
        ainda_nao("A rota funciona, mas o preco_max ainda não filtra. Confira a LACUNA 2 e salve o arquivo.")

# Compara com a rota pronta /produtos, que faz o mesmo filtro
certo = pedir("/produtos", {"categoria": "bebidas", "preco_max": 10})
if certo.status_code != 200 or certo.json()["total"] != len(itens):
    ainda_nao(f"Vieram {len(itens)} produtos, e o número não bate com o de /produtos. Desfaça as mudanças fora das duas lacunas.")

print(f"PRÁTICA 1 CONCLUÍDA: {len(itens)} produtos de bebidas até R$ 10,00")
