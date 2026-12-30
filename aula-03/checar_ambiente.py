# Aula 3 · Confere se o seu computador está pronto para a aula
# Para rodar, no terminal:  uv run python checar_ambiente.py
#
# Você não precisa entender este código. Leia só o que ele mostra no terminal.

import os
import sys
from pathlib import Path

problemas = []   # cada problema diz qual passo do LEIA-ME refazer


def certo(texto):
    print("[ok]    ", texto)


def errado(texto, o_que_fazer):
    print("[FALTA] ", texto)
    problemas.append(o_que_fazer)


# Sem a pasta certa, nada mais funciona: para logo aqui
if not Path("atualizar_precos.py").exists():
    print("[FALTA]  O terminal não está na pasta aula-03.")
    print("O que fazer: passos 2 e 3 do LEIA-ME (abrir a pasta aula-03 no VS Code e abrir o terminal).")
    sys.exit(1)
certo("Terminal na pasta aula-03")

# Versão do Python
versao = f"{sys.version_info.major}.{sys.version_info.minor}"
if versao == "3.13":
    certo("Python 3.13")
else:
    errado(f"Python {versao}, e a aula usa o 3.13", "passo 4 (uv sync) e rode com: uv run python checar_ambiente.py")

# Pacotes
faltando = []
try:
    import requests
except ImportError:
    faltando.append("requests")
try:
    from dotenv import dotenv_values
except ImportError:
    faltando.append("python-dotenv")
try:
    import duckdb
except ImportError:
    faltando.append("duckdb")
if faltando:
    errado("Pacotes que não achei: " + ", ".join(faltando), "passo 4 (uv sync)")
else:
    certo("Pacotes instalados")

# .env (nunca mostra o que está dentro)
if not Path(".env").exists():
    errado("Não achei o arquivo .env", "passo 5 (copiar o .env.exemplo)")
elif "python-dotenv" not in faltando:
    valores = dotenv_values(".env")
    if not valores.get("SENHA_BANCO_LOJAS"):
        errado("O .env não tem a SENHA_BANCO_LOJAS", "passo 5 (copiar o .env.exemplo)")
    elif valores.get("NIVEL_LOG") not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
        errado("O NIVEL_LOG do .env não está certo", "passo 5 (copiar o .env.exemplo)")
    else:
        certo("Arquivo .env encontrado")

# Pastas onde os scripts salvam
for pasta in ["dados", "logs"]:
    try:
        Path(pasta).mkdir(exist_ok=True)
        teste = Path(pasta) / "teste_de_escrita.tmp"
        teste.write_text("teste", encoding="utf-8")
        teste.unlink()
        certo(f"Consigo salvar na pasta {pasta}")
    except OSError:
        errado(f"Não consigo salvar na pasta {pasta}", "passo 1 (baixe a pasta de novo, em Documentos)")

# Vendas da rede: só um aviso, porque a Parte 4 é demonstração da professora
if "duckdb" not in faltando:
    quantidades = []
    for arquivo in ["dados/vendas_rede.csv", "dados/vendas_rede.parquet"]:
        try:
            quantidades.append(duckdb.connect().execute(f"SELECT count(*) FROM '{arquivo}'").fetchone()[0])
        except duckdb.Error:
            quantidades.append(0)
    if quantidades[0] > 0 and quantidades[0] == quantidades[1]:
        certo(f"Vendas da rede geradas em CSV e em Parquet ({quantidades[0]} linhas)")
    else:
        print("[aviso]  Vendas da rede não geradas, ou incompletas. Não tem problema: o passo 6 do LEIA-ME é opcional.")

# IBGE: só um aviso, porque a aula tem dados de reserva
if "requests" not in faltando:
    try:
        r = requests.get("https://servicodados.ibge.gov.br/api/v2/censos/nomes/maria", timeout=8)
        r.raise_for_status()
        certo("O IBGE respondeu")
    except requests.RequestException:
        print("[aviso]  O IBGE não respondeu agora. Não tem problema: a aula tem dados de reserva.")

print()
if problemas:
    print("Ainda não. Refaça no LEIA-ME:")
    for problema in problemas:
        print("  -", problema)
    print("Depois rode de novo:  uv run python checar_ambiente.py")
    sys.exit(1)
print("Tudo pronto para a Aula 3")
