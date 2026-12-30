# Aula 3 · Gerar as vendas de um ano da rede (opcional, para repetir em casa a demonstração da Parte 4)
# Para rodar, no terminal:  uv run python gerar_vendas_rede.py
#
# As vendas são INVENTADAS: a rede de 40 lojas é o exemplo das aulas.
# Você não precisa entender o SQL daqui. Ele só sorteia lojas, produtos e valores.

import os
import sys
import time

import duckdb

# ---------- CONFIGURAÇÃO ----------
LINHAS = 500_000         # o _ só facilita a leitura: é o número 500000
NOME = "vendas_rede"     # nome dos arquivos, sem o final .csv ou .parquet

ARQUIVO_CSV = f"dados/{NOME}.csv"
ARQUIVO_PARQUET = f"dados/{NOME}.parquet"

if not os.path.isdir("dados"):
    print("PAREI AQUI: não achei a pasta dados. Abra a pasta aula-03 no VS Code e rode de novo.")
    sys.exit(1)

print("Gerando as vendas inventadas da rede. Aguarde...")
inicio = time.perf_counter()   # liga o cronômetro

banco = duckdb.connect()
banco.execute("SET threads = 1")         # estas duas linhas fazem o sorteio
banco.execute("SELECT setseed(0.42)")    # sair igual em todos os computadores
banco.execute(f"""
    CREATE TABLE vendas AS
    SELECT
        i AS venda,
        DATE '2026-01-01' + CAST(floor((i - 1) * 365 / {LINHAS}) AS INTEGER) AS data,
        'Loja ' || lpad(CAST(1 + CAST(floor(40 * pow(random(), 1.3)) AS INTEGER) AS VARCHAR), 2, '0') AS loja,
        (['Mercearia', 'Hortifruti', 'Bebidas', 'Limpeza', 'Padaria', 'Carnes'])
            [1 + CAST(floor(random() * 6) AS INTEGER)] AS setor,
        (['Pix', 'Cartão de débito', 'Cartão de crédito', 'Dinheiro'])
            [1 + CAST(floor(random() * 4) AS INTEGER)] AS pagamento,
        1 + CAST(floor(random() * 12) AS INTEGER) AS itens,
        round(5 + 295 * pow(random(), 2), 2) AS valor
    FROM range(1, {LINHAS} + 1) AS numeros(i)
""")

# O mesmo conteúdo, guardado de dois jeitos
try:
    banco.execute(f"COPY vendas TO '{ARQUIVO_CSV}' (HEADER)")
    banco.execute(f"COPY vendas TO '{ARQUIVO_PARQUET}' (FORMAT parquet)")
except duckdb.Error:
    print("PAREI AQUI: não consegui salvar os arquivos na pasta dados.")
    print("Confira se o arquivo de vendas não está aberto no Excel e se há espaço livre no disco.")
    sys.exit(1)

segundos = time.perf_counter() - inicio
print(f"Pronto: {LINHAS} vendas em {segundos:.1f} segundos")
print(f"  {ARQUIVO_CSV}: {os.path.getsize(ARQUIVO_CSV) / 1_000_000:.1f} MB")
print(f"  {ARQUIVO_PARQUET}: {os.path.getsize(ARQUIVO_PARQUET) / 1_000_000:.1f} MB")
