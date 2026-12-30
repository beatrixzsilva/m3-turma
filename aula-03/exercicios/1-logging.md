# Exercícios · Parte 3 · Logging

## Básico (feito junto na aula)
Troque os `print` do `atualizar_precos.py` por log.

**1.** No começo do arquivo, junto dos outros `import`, acrescente:
```python
import logging
```

**2.** Logo antes de "Começar", cole a preparação do log:
```python
# ---------- 2. Preparar o log ----------
Path("logs").mkdir(exist_ok=True)   # cria a pasta logs, se ainda não existir

logging.basicConfig(
    level=nivel,   # vem do .env: INFO mostra INFO, WARNING e ERROR
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    handlers=[
        logging.StreamHandler(),                                    # mostra no terminal
        logging.FileHandler("logs/coleta.log", encoding="utf-8"),   # e guarda no arquivo
    ],
)
log = logging.getLogger("atualizar_precos")   # o nome diz de onde veio a linha
```

**3.** Troque os `print`, daí para baixo:

| Antes | Depois |
|---|---|
| `print("Começou a atualização dos preços")` | `log.info("Começou a atualização dos preços")` |
| `print("Senha carregada: sim")` | `log.info("Senha carregada: sim")` |
| `print("Preços salvos em", ARQUIVO_SAIDA)` | `log.info(f"Preços salvos em {ARQUIVO_SAIDA}")` |
| `print("Terminou:", len(linhas), "veículos atualizados")` | `log.info(f"Terminou: {len(linhas)} veículos atualizados")` |

Os `print` do bloco "Ler o .env" ficam como estão: eles rodam antes de o log existir.

**4.** O `print("deu erro")` não ajuda ninguém às 2h05. Troque por:
```python
    log.error(
        f"etapa de leitura: não achei a coluna 'preco' em {ARQUIVO_PRECOS}. "
        f"Colunas que chegaram: {', '.join(colunas)}"
    )
```
Essas linhas ficam dentro do `if`, com 4 espaços no começo.

**5.** Rode com o arquivo bom. Depois troque o `ARQUIVO_PRECOS` pelo arquivo da segunda e rode de novo.

**Deu certo se** o arquivo bom terminou com "20 veículos atualizados" e o da segunda mostrou uma linha **ERROR**. As duas rodadas ficam guardadas em `logs/coleta.log`.

Cole a linha ERROR no chat. Depois, volte o `ARQUIVO_PRECOS` para `"dados/fipe_precos.csv"`.

## Intermediário
Registre no log **quantas linhas foram lidas** e **quanto tempo a leitura levou**.

- O `time.perf_counter()` funciona como um cronômetro: guarde o valor antes e depois da leitura e subtraia. Precisa de `import time`.
- Para mostrar só 4 casas depois do ponto: `f"{segundos:.4f}"`.

**Deu certo se** apareceu uma linha INFO dizendo 20 linhas e o tempo, em segundos.

## Desafio
Crie um segundo arquivo, `logs/alertas.log`, que receba **só** WARNING e ERROR.

- Pista 1: cada item da lista `handlers` é um destino do log.
- Pista 2: um destino pode ter o próprio nível, com `.setLevel(logging.WARNING)`.

**Deu certo se**, depois de rodar com o arquivo bom e com o da segunda, o `coleta.log` tem tudo e o `alertas.log` tem só a linha ERROR.
