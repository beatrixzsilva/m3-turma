# Exercícios · Aula 4 · API da loja

Antes de tudo, o servidor precisa estar no ar, no terminal da **esquerda** (o comando está no `LEIA-ME`). Os scripts abaixo rodam no terminal da **direita**.

No chat, cole **só o status e os números**. Nunca o JSON nem o que está no `.env`.

Os exercícios servem para fixar o que você viu. Não valem nota e não precisam ser entregues. Depois da aula, as respostas comentadas ficam no Moodle.

## Prática 1 (feita em aula)
Crie um endereço novo na API: `/categorias/bebidas?preco_max=10`.

1. Abra o `api_loja.py` e procure `PRÁTICA 1`, quase no fim (Ctrl + F abre a busca).
2. Complete a **LACUNA 1**: o caminho da rota.
3. Complete a **LACUNA 2**: o parâmetro `preco_max`. É igual ao da função `listar_produtos`, com a vírgula no fim.
4. **Salve** o arquivo (Ctrl + S). O servidor reinicia sozinho.
5. No terminal da direita:
   ```
   uv run python conferir_pratica_1.py
   ```

**Deu certo se** apareceu `PRÁTICA 1 CONCLUÍDA`, com o número de produtos. Se não, a mensagem diz qual lacuna conferir.

## Prática 2 (feita em aula)
Crie um produto e troque o preço dele.

1. Abra o `pratica_2.py` e preencha as **5 lacunas**. A linha `unidade = "un"` mostra o formato.
2. Salve e rode:
   ```
   uv run python pratica_2.py
   ```

**Deu certo se** a última linha é `PRÁTICA 2 CONCLUÍDA: produto criado (201) e preço trocado (200)`.

**Voltou 422?** O preço não seguiu o formulário: use ponto, e não vírgula, e não ponha aspas.

## O token (feito em aula)
1. No `.env`, troque para `EXIGIR_TOKEN=sim` e salve.
2. Rode o `pratica_2.py`. Volta **401**: o pedido foi barrado.
3. No `.env`, preencha o `TOKEN_CLIENTE` com o mesmo valor do `TOKEN_SERVIDOR` e salve.
4. Rode de novo. Volta **201**.

## Paginação (para casa)
A API entrega os produtos em páginas. Descubra quantas páginas e quantos produtos vêm.

1. Reinicie o servidor (Ctrl + C, seta para cima, Enter), para voltar aos 200 produtos originais.
2. Rode `uv run python cliente_paginas.py` e olhe os dois terminais.
3. No `.env`, troque para `TAMANHO_PAGINA=50`, salve e rode de novo. Depois repita com `7`.

| Tamanho da página | Quantas páginas? | Quantos produtos? |
|---|---|---|
| 20 | | |
| 50 | | |
| 7 | | |

Com 7 por página, quantos produtos vieram na última? Por quê?

## Intermediário (para casa)
Acrescente dois filtros à lista de produtos: `marca` e `preco_min`.

1. No `api_loja.py`, a função `listar_produtos` já filtra por `categoria` e `preco_max`. Faça igual para `marca` (texto) e `preco_min` (número): um parâmetro e um `if` para cada um.
2. Faça uma cópia do `cliente.py` com o nome `cliente_filtros.py`. Peça os produtos com os dois filtros, usando `params=`, como na Aula 3.
3. Registre no log quantos produtos vieram.

**Deu certo se** `marca=Gole Novo` com `preco_min=10` traz **12** produtos.

## Desafio (para casa)
Uma coleta completa, com token, pausa e limite.

1. **No servidor:** tranque também a lista. O `@app.get("/produtos")` precisa da mesma parte que protege o `@app.post`.
2. **No servidor:** recuse `tamanho` maior que 50. Pista: `ge=1` quer dizer "no mínimo 1", e `le=50` quer dizer "no máximo 50".
3. **No cliente:** faça uma cópia do `cliente_paginas.py` com o nome `coletar_todos.py`. No fim, salve tudo em `dados/produtos_todos.json`.
4. No `.env`, use `EXIGIR_TOKEN=sim` e preencha o `TOKEN_CLIENTE`.

**Deu certo se:**
- com o token, o arquivo tem os 200 produtos;
- sem o token, a coleta para e avisa que voltou 401;
- com `TAMANHO_PAGINA=100`, volta 422 e a mensagem diz que o máximo é 50.
