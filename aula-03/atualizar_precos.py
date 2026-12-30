# Aula 3 · Atualizar os preços sem clicar em célula
# Para rodar, no terminal:  uv run python atualizar_precos.py

import csv
import os
import shutil
import sys
from pathlib import Path

from dotenv import load_dotenv

# ---------- CONFIGURAÇÃO: o que você pode mudar ----------
ARQUIVO_PRECOS = "dados/fipe_precos.csv"
# Para simular a segunda do painel vazio, use este nome na linha de cima:
#   "dados/fipe_precos_segunda.csv"
ARQUIVO_SAIDA = "dados/precos_atuais.csv"

# ---------- 1. Ler o .env ----------
# load_dotenv() abre o arquivo .env; os.getenv() pega um valor pelo nome
load_dotenv()
senha = os.getenv("SENHA_BANCO_LOJAS")
nivel = os.getenv("NIVEL_LOG")

if not senha or nivel not in ["DEBUG", "INFO", "WARNING", "ERROR"]:
    print("PAREI AQUI: falta o .env, ou a senha ou o NIVEL_LOG dentro dele não está certo.")
    print("Refaça o passo 5 do LEIA-ME.")
    sys.exit(1)   # encerra o script avisando que deu errado

if not Path(ARQUIVO_PRECOS).exists():
    print(f"PAREI AQUI: não achei o arquivo {ARQUIVO_PRECOS}. Confira o nome na CONFIGURAÇÃO.")
    sys.exit(1)

# ---------- 2. Começar ----------
print("Começou a atualização dos preços")
# Mostra só que a senha existe. O valor dela nunca aparece na tela.
# (É uma senha de treino: este script não acessa banco nenhum.)
print("Senha carregada: sim")

# ---------- 3. Ler o arquivo de preços ----------
with open(ARQUIVO_PRECOS, encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)   # cada linha vira um dicionário
    colunas = leitor.fieldnames        # os nomes que estão na primeira linha
    linhas = list(leitor)

# Sem a coluna do preço não há o que atualizar: melhor parar do que salvar algo errado
if "preco" not in colunas:
    print("deu erro")
    sys.exit(1)

# ---------- 4. Salvar ----------
shutil.copy(ARQUIVO_PRECOS, ARQUIVO_SAIDA)   # só copia: nada é limpo nem mudado aqui
print("Preços salvos em", ARQUIVO_SAIDA)
print("Terminou:", len(linhas), "veículos atualizados")
