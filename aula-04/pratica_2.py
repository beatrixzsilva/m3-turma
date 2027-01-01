# Aula 4 · PRÁTICA 2: criar um produto (POST) e trocar o preço dele (PUT)
# Para rodar, no terminal da DIREITA:  uv run python pratica_2.py
#
# Preencha as 5 lacunas. Cada uma é uma linha. Invente o produto que quiser.

import os
import sys

import requests
from dotenv import load_dotenv

# ---------- O produto novo ----------
# Exemplo do mesmo formato, já pronto:
unidade = "un"

# LACUNA 1: escreva o nome do produto entre as aspas
nome = ""
# LACUNA 2: escreva a categoria entre as aspas: hortifruti, padaria, bebidas, limpeza, mercearia ou frios
categoria = ""
# LACUNA 3: troque None pelo preço, um número com ponto e sem aspas, como 8.99
preco = None
# LACUNA 4: escreva a marca entre as aspas (pode inventar)
marca = ""

# LACUNA 5: troque None pelo preço novo, um número com ponto e sem aspas, como 7.99
preco_novo = None

# ---------- Conferir se falta alguma lacuna ----------
faltas = []
if nome == "":
    faltas.append("Falta o nome na LACUNA 1: escreva um texto entre as aspas")
if categoria == "":
    faltas.append("Falta a categoria na LACUNA 2: escreva, por exemplo, bebidas entre as aspas")
if preco is None:
    faltas.append("Falta o preço na LACUNA 3: escreva um número com ponto, como 8.99")
if marca == "":
    faltas.append("Falta a marca na LACUNA 4: escreva um texto entre as aspas")
if preco_novo is None:
    faltas.append("Falta o preço novo na LACUNA 5: escreva um número com ponto, como 7.99")
if len(faltas) > 0:
    print("AINDA NÃO:")
    for falta in faltas:
        print("  -", falta)
    sys.exit(1)

# ---------- Ler o .env ----------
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


def conferir(resposta, esperado, lacuna):
    # Mostra o status e, se não for o esperado, diz em português o que houve
    print(f"  Status: {resposta.status_code}")
    if resposta.status_code == esperado:
        return
    if resposta.status_code == 422:
        print("AINDA NÃO: o servidor recusou o formulário (422).")
        print("  O que ele disse:", resposta.json()["erro"])
        print(f"  Confira {lacuna}.")
    elif resposta.status_code == 401:
        print("PEDIDO BARRADO (401): a API está pedindo o token.")
        if token:
            print("  O TOKEN_CLIENTE do seu .env não é igual ao TOKEN_SERVIDOR. Corrija, salve e rode de novo.")
        else:
            print("  Preencha o TOKEN_CLIENTE no .env com o mesmo valor do TOKEN_SERVIDOR, salve e rode de novo.")
    elif resposta.status_code == 404:
        print("AINDA NÃO: o servidor não achou o produto (404). Ele pode ter reiniciado no meio. Rode de novo.")
    else:
        print("AINDA NÃO: não era o status esperado. Olhe a última linha do terminal da esquerda.")
    sys.exit(1)


# ---------- POST: criar o produto ----------
# A comanda: este dicionário vai no corpo do pedido (body), em formato JSON
novo_produto = {
    "nome": nome,
    "categoria": categoria,
    "marca": marca,
    "preco": preco,
    "unidade": unidade,
}
print("Enviando o produto novo (POST)")
try:
    resposta = requests.post(f"{ENDERECO}/produtos", json=novo_produto, headers=cabecalhos, timeout=5)
except requests.RequestException:
    servidor_fora()
conferir(resposta, 201, "a LACUNA 3 (o preço)")
criado = resposta.json()
print(f"  Criado com o id {criado['id']}: {criado['nome']}, R$ {criado['preco']}")

# ---------- PUT: trocar o preço ----------
# O PUT manda o produto inteiro de novo, com o preço trocado
novo_produto["preco"] = preco_novo
print("Trocando o preço (PUT)")
try:
    resposta = requests.put(f"{ENDERECO}/produtos/{criado['id']}", json=novo_produto, headers=cabecalhos, timeout=5)
except requests.RequestException:
    servidor_fora()
conferir(resposta, 200, "a LACUNA 5 (o preço novo)")
print(f"  Preço agora: R$ {resposta.json()['preco']}")

print("PRÁTICA 2 CONCLUÍDA: produto criado (201) e preço trocado (200)")
