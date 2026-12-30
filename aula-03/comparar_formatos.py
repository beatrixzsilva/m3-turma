# Aula 3 · O mesmo dado em CSV e em Parquet: tamanho e tempo
# Para rodar, no terminal:  uv run python comparar_formatos.py

import os
import sys
import time

import duckdb

# ---------- CONFIGURAÇÃO ----------
NOME = "vendas_rede"

ARQUIVO_CSV = f"dados/{NOME}.csv"
ARQUIVO_PARQUET = f"dados/{NOME}.parquet"

# A pergunta é a mesma para os dois arquivos: quanto cada loja vendeu no ano?
# ARQUIVO é trocado pelo nome do arquivo na hora de consultar
CONSULTA = """
    SELECT loja, round(sum(valor), 2) AS total
    FROM 'ARQUIVO'
    GROUP BY loja
    ORDER BY loja
"""

if not os.path.exists(ARQUIVO_CSV) or not os.path.exists(ARQUIVO_PARQUET):
    print("PAREI AQUI: não achei os arquivos de vendas.")
    print("Rode antes:  uv run python gerar_vendas_rede.py")
    sys.exit(1)


def consultar(consulta, arquivo):
    # Faz a mesma consulta 5 vezes e fica com o menor tempo.
    # Assim, outro programa aberto no computador atrapalha menos a medida.
    menor_tempo = None
    for vez in range(5):
        banco = duckdb.connect()
        inicio = time.perf_counter()
        resultado = banco.execute(consulta.replace("ARQUIVO", arquivo)).fetchall()
        tempo = time.perf_counter() - inicio
        banco.close()
        if menor_tempo is None or tempo < menor_tempo:
            menor_tempo = tempo
    return menor_tempo, resultado


# ---------- Tamanho ----------
tamanho_csv = os.path.getsize(ARQUIVO_CSV) / 1_000_000
tamanho_parquet = os.path.getsize(ARQUIVO_PARQUET) / 1_000_000

print("TAMANHO")
print(f"  CSV:     {tamanho_csv:.1f} MB")
print(f"  Parquet: {tamanho_parquet:.1f} MB")
print(f"  O CSV ocupa {tamanho_csv / tamanho_parquet:.1f} vezes o espaço do Parquet")

# ---------- Tempo ----------
tempo_csv, totais_csv = consultar(CONSULTA, ARQUIVO_CSV)
tempo_parquet, totais_parquet = consultar(CONSULTA, ARQUIVO_PARQUET)

print("TEMPO da consulta: total de vendas por loja")
print(f"  CSV:     {tempo_csv * 1000:.0f} milésimos de segundo")
print(f"  Parquet: {tempo_parquet * 1000:.0f} milésimos de segundo")
print(f"  O CSV demora {tempo_csv / tempo_parquet:.1f} vezes o tempo do Parquet")

# ---------- A resposta é a mesma? ----------
if totais_csv == totais_parquet:
    print(f"Os dois formatos deram o mesmo total nas {len(totais_csv)} lojas.")
else:
    print("ATENÇÃO: os totais não bateram. Rode o gerar_vendas_rede.py de novo.")

print("Os tempos variam de computador para computador. O que importa é a proporção.")
