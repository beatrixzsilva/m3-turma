# Exercícios · Parte 4 · Formatos

As vendas da rede são inventadas. Se você ainda não gerou os arquivos, rode `uv run python gerar_vendas_rede.py`.

## Básico (feito junto na aula)
Rode:
```
uv run python comparar_formatos.py
```
Cole no chat os tamanhos, os tempos e as duas proporções.

**Deu certo se** apareceu "Os dois formatos deram o mesmo total nas 40 lojas". Os tempos variam de computador para computador. O que importa é a proporção.

## Intermediário
A consulta da aula usa poucas colunas. E se ela trouxer **todas**? Compare e explique a diferença em uma frase.

No fim do `comparar_formatos.py`, crie uma segunda consulta:
```python
CONSULTA_TUDO = "CREATE TEMP TABLE tudo AS SELECT * FROM 'ARQUIVO'"
```
Ela copia todas as colunas para a memória. Meça com a função `consultar`, nos dois formatos, do mesmo jeito que a outra.

**Deu certo se** você tem quatro tempos: CSV e Parquet, com poucas colunas e com todas. Em qual formato trazer tudo pesou mais, em proporção?

## Desafio
Repita a comparação com **3 vezes mais linhas** e registre os tempos no log.

> **Antes de começar:** os arquivos novos ocupam cerca de **100 MB** no disco, e gerar pode demorar um pouco. No fim deste enunciado está como apagar.

1. No `gerar_vendas_rede.py`, mude `LINHAS` para `1_500_000` e `NOME` para `"vendas_rede_3x"`. Rode. O nome novo protege os arquivos da aula.
2. No `comparar_formatos.py`, mude `NOME` para `"vendas_rede_3x"`.
3. Prepare o log como na Parte 3 e registre os tempos com `log.info(...)`.
4. No fim, volte as duas configurações para o que eram.

**Deu certo se** o `logs/coleta.log` tem os tempos com 1.500.000 linhas. O tempo do CSV também ficou 3 vezes maior?

**Para apagar os arquivos do desafio** (no Windows e no Mac):
```
rm dados/vendas_rede_3x.csv
rm dados/vendas_rede_3x.parquet
```
