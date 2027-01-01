# Aula 4 · Confere se o seu computador está pronto para a aula
# Para rodar, no terminal:  uv run python checar_ambiente.py
#
# Você não precisa entender este código. Leia só o que ele mostra no terminal.

import json
import socket
import sys
from pathlib import Path

problemas = []   # cada problema diz qual passo do LEIA-ME refazer


def certo(texto):
    print("[ok]    ", texto)


def errado(texto, o_que_fazer):
    print("[FALTA] ", texto)
    problemas.append(o_que_fazer)


# Sem a pasta certa, nada mais funciona: para logo aqui
if not Path("api_loja.py").exists():
    print("[FALTA]  O terminal não está na pasta aula-04.")
    print("O que fazer: passos 2 e 3 do LEIA-ME (abrir a pasta aula-04 no VS Code e abrir o terminal).")
    sys.exit(1)
certo("Terminal na pasta aula-04")

# Versão do Python
versao = f"{sys.version_info.major}.{sys.version_info.minor}"
if versao == "3.13":
    certo("Python 3.13")
else:
    errado(f"Python {versao}, e a aula usa o 3.13", "passo 4 (uv sync) e rode com: uv run python checar_ambiente.py")

# Pacotes
faltando = []
try:
    import fastapi
except ImportError:
    faltando.append("fastapi")
try:
    import uvicorn
except ImportError:
    faltando.append("uvicorn")
try:
    import watchfiles
except ImportError:
    faltando.append("watchfiles")
try:
    import requests
except ImportError:
    faltando.append("requests")
try:
    from dotenv import dotenv_values
except ImportError:
    faltando.append("python-dotenv")
if faltando:
    errado("Pacotes que não achei: " + ", ".join(faltando), "passo 4 (uv sync)")
else:
    certo("Pacotes instalados")

# .env (nunca mostra o que está dentro)
endereco = "http://127.0.0.1:8000"
if not Path(".env").exists():
    errado("Não achei o arquivo .env", "passo 5 (copiar o .env.exemplo)")
elif "python-dotenv" not in faltando:
    valores = dotenv_values(".env")
    nomes = ["ENDERECO_API", "EXIGIR_TOKEN", "TOKEN_SERVIDOR", "NIVEL_LOG", "TAMANHO_PAGINA"]
    vazios = []
    for nome in nomes:
        if not valores.get(nome):
            vazios.append(nome)
    if vazios:
        errado("No .env falta: " + ", ".join(vazios), "passo 5 (copiar o .env.exemplo)")
    else:
        certo("Arquivo .env encontrado")
        endereco = valores["ENDERECO_API"].rstrip("/")

# Produtos
try:
    quantos = len(json.loads(Path("dados/produtos.json").read_text(encoding="utf-8")))
    if quantos == 200:
        certo("200 produtos em dados/produtos.json")
    else:
        errado(f"dados/produtos.json tem {quantos} produtos, e deveria ter 200", "passo 1 (baixe a pasta de novo)")
except (OSError, ValueError):
    errado("Não consegui ler dados/produtos.json", "passo 1 (baixe a pasta de novo)")

# Pasta dos logs
try:
    Path("logs").mkdir(exist_ok=True)
    teste = Path("logs") / "teste_de_escrita.tmp"
    teste.write_text("teste", encoding="utf-8")
    teste.unlink()
    certo("Consigo salvar na pasta logs")
except OSError:
    errado("Não consigo salvar na pasta logs", "passo 1 (baixe a pasta de novo, em Documentos)")

# Porta: só um aviso, porque dá para usar outra
porta = endereco.split(":")[-1]
if not porta.isdigit():
    errado("O ENDERECO_API do .env não termina com o número da porta", "passo 5 (copiar o .env.exemplo)")
else:
    livre = True
    with socket.socket() as tomada:
        tomada.settimeout(1)
        if tomada.connect_ex(("127.0.0.1", int(porta))) == 0:
            livre = False   # alguém atendeu nessa porta
    if livre:
        try:
            with socket.socket() as tomada:
                tomada.bind(("127.0.0.1", int(porta)))
        except OSError:
            livre = False   # ninguém atendeu, mas o computador não deixa usar
    nossa = False
    if not livre and "requests" not in faltando:
        try:
            nossa = "API da loja" in requests.get(endereco, timeout=2).text
        except requests.RequestException:
            nossa = False
    if livre:
        certo(f"Porta {porta} livre")
    elif nossa:
        certo(f"A API da loja já está no ar na porta {porta}. Não suba outra ao mesmo tempo")
    else:
        print(f"[aviso]  A porta {porta} está ocupada por outro programa. Veja \"Porta ocupada\" no LEIA-ME.")

print()
if problemas:
    print("Ainda não. Refaça no LEIA-ME:")
    for problema in problemas:
        print("  -", problema)
    print("Depois rode de novo:  uv run python checar_ambiente.py")
    sys.exit(1)
print("Tudo pronto para a Aula 4")
