# Aula 4 · APIs e coleta de dados: agora vocês atendem

**Faça os passos 1 a 6 em casa, antes da aula.** Eles levam alguns minutos e precisam de internet.
O trabalho é no seu computador, com o VS Code e o uv. Não usamos o Colab.

Nesta aula você sobe uma API no próprio computador. Os produtos são **inventados**.

**Nesta página:** [Preparação](#preparação-passo-a-passo) · [Terminal dividido](#terminal-dividido) · [Subir e parar o servidor](#subir-e-parar-o-servidor) · [Porta ocupada](#porta-ocupada) · [Aviso do firewall](#aviso-do-firewall-do-windows) · [A página /docs](#a-página-docs-passo-a-passo) · [Mensagens em inglês](#se-aparecer-uma-mensagem-em-inglês) · [Arquivos](#o-que-tem-nesta-pasta)

## Preparação (passo a passo)

**1. Baixe os arquivos da turma.** Escolha um jeito:
- **Com o Git**, no terminal, dentro da pasta onde você guarda o curso:
  ```
  git clone https://github.com/beatrixzsilva/m3-turma.git
  ```
  Já tem a pasta `m3-turma`? Entre nela e rode `git pull`.
- **Sem o Git:** baixe o ZIP em https://github.com/beatrixzsilva/m3-turma/archive/refs/heads/main.zip. No Windows, clique com o botão direito no arquivo e escolha **Extrair tudo**. Não trabalhe dentro do ZIP.

**2. Abra a pasta `aula-04` no VS Code.** Use **Arquivo > Abrir Pasta** (*File > Open Folder*) e escolha a pasta `aula-04`, e não a pasta de fora. Se o VS Code perguntar se você confia nos autores, clique em **Sim** (*Yes*).

**3. Abra o terminal do VS Code.** Use **Terminal > Novo Terminal** (*Terminal > New Terminal*). A linha que aparece deve terminar com `aula-04`.

**4. Instale o que a aula usa:**
```
uv sync
```
O uv escreve em inglês. Deu certo se ele terminou sem a palavra `error`.

**5. Crie o seu arquivo `.env`:**
```
cp .env.exemplo .env
```
O comando é o mesmo no Windows (PowerShell) e no Mac. Se der certo, não aparece nada no terminal.

**6. Confira se está tudo certo:**
```
uv run python checar_ambiente.py
```
Deu certo se a última linha for **Tudo pronto para a Aula 4**. Se não for, a mensagem diz qual passo refazer.

**O terminal não reconhece o `uv`?** Feche o VS Code, abra de novo e repita o passo 4.

**Deu erro?** Mande um print da tela no fórum do Moodle. **Nunca cole nem fotografe o que está dentro do `.env`.**

## Terminal dividido
Na aula, dois programas rodam ao mesmo tempo: o **servidor** (que atende) à esquerda e o **cliente** (que pede) à direita.

1. Abra o terminal: **Terminal > Novo Terminal** (*Terminal > New Terminal*).
2. Clique dentro do terminal.
3. Divida: **Terminal > Dividir o Terminal** (*Terminal > Split Terminal*). O atalho é **Ctrl + Shift + 5** no Windows e **Cmd + \** no Mac.
4. Aparecem dois terminais, lado a lado. Os dois devem mostrar a pasta `aula-04`.
5. Clique no da **esquerda** e suba o servidor (seção abaixo).
6. Clique no da **direita** e rode os outros scripts.

Está apertado? Arraste para cima a borda do painel do terminal.

**Fechou o terminal da esquerda sem querer?** O servidor para junto. Abra outro terminal e suba de novo: os produtos voltam ao original.

## Subir e parar o servidor
**Para subir**, no terminal da **esquerda**, copie a linha inteira:
```
uv run uvicorn api_loja:app --reload "--reload-exclude=*.py" --reload-include=api_loja.py --reload-include=.env
```
Deu certo se apareceram estas duas linhas:
- `Uvicorn running on http://127.0.0.1:8000`: o servidor está no ar neste endereço;
- `API DA LOJA: 200 produtos carregados`.

O terminal da esquerda fica ocupado, e é assim mesmo: ele está atendendo. Abra no navegador http://127.0.0.1:8000/produtos

**Para que serve cada parte:** `api_loja` é o arquivo, `app` é a API dentro dele, e `--reload` reinicia o servidor quando você salva o `api_loja.py` ou o `.env`. O resto da linha diz para olhar só esses dois arquivos.

**Para parar:** clique no terminal da esquerda e aperte **Ctrl + C** (no Mac também é Ctrl).

**Para subir de novo:** aperte a **seta para cima**, que traz o último comando, e depois Enter.

**Toda vez que o servidor reinicia, os produtos voltam ao original.** Eles ficam só na memória.

**Mudou o `.env` e nada mudou?** Pare com Ctrl + C e suba de novo.

O endereço `127.0.0.1` é o seu próprio computador: ninguém de fora acessa a sua API.

## Porta ocupada
A porta é o número do balcão em que o servidor atende. Se outro programa já usa a 8000, o servidor não sobe e aparece uma destas mensagens, que querem dizer a mesma coisa:
- `[WinError 10013] Foi feita uma tentativa de acesso a um soquete de uma maneira que é proibida pelas permissões de acesso`
- `[winerror 10048] normalmente é permitida apenas uma utilização de cada endereço de soquete`
- no Mac: `Address already in use`

**O que fazer:**
1. Veja se o servidor já não está rodando em outro terminal. Se estiver, use aquele.
2. Se não estiver, suba na porta 8001. É a mesma linha, com `--port 8001` no fim:
   ```
   uv run uvicorn api_loja:app --reload "--reload-exclude=*.py" --reload-include=api_loja.py --reload-include=.env --port 8001
   ```
3. No `.env`, troque a linha do endereço por `ENDERECO_API=http://127.0.0.1:8001` e salve.
4. No navegador, use 8001 no lugar de 8000.

**Cuidado com dois servidores ao mesmo tempo.** No Windows, se você subir o servidor da aula duas vezes, **não aparece erro**, e os pedidos podem ir para qualquer um dos dois. Se os produtos parecerem trocados, procure outro terminal com o servidor rodando e pare um deles com Ctrl + C.

## Aviso do firewall do Windows
O servidor da aula só atende o seu próprio computador. Por isso, normalmente **não aparece aviso nenhum**.

Se aparecer uma janela do Windows perguntando se o Python pode usar a rede, clique em **Cancelar**. **Não libere redes públicas.** A aula funciona do mesmo jeito.

## A página /docs, passo a passo
O FastAPI monta sozinho uma página com o cardápio da API: http://127.0.0.1:8000/docs. Ela precisa de internet para abrir e está em inglês. Aqui está a tradução.

| Na tela | Em português |
|---|---|
| Try it out | Experimentar |
| Execute | Executar |
| Clear | Limpar |
| Parameters | Parâmetros |
| Request body | Corpo do pedido |
| Responses | Respostas |
| Server response | Resposta do servidor |
| Code | Status |
| Authorize | Autorizar (mostrar o crachá) |
| Schemas | Formulários |

### Fazer um pedido
**1.** Com o servidor no ar, abra http://127.0.0.1:8000/docs. Cada linha é um item do cardápio. Clique em **GET /produtos/{id}**.

![Passo 1: a lista de rotas](imagens/docs-1-abrir.png)

**2.** Clique em **Try it out** (Experimentar).

![Passo 2: o botão Try it out](imagens/docs-2-experimentar.png)

**3.** Escreva `7` no campo `id`. **4.** Clique em **Execute** (Executar).

![Passos 3 e 4: preencher e executar](imagens/docs-3-executar.png)

**5.** Desça até **Server response**. O número embaixo de **Code** é o status: `200`. Ao lado está o produto. A lista **Responses**, mais abaixo, é só o que a API *poderia* responder.

![Passo 5: ler o status](imagens/docs-4-status.png)

### Enviar um produto (POST)
**6.** Abra **POST /produtos**, clique em **Try it out** e troque o texto de **Request body** pelo seu produto. **7.** Clique em **Execute** e leia o status.

![Passos 6 e 7: o corpo do pedido](imagens/docs-5-corpo.png)

### Mostrar o token
Só quando `EXIGIR_TOKEN=sim`. Os itens com cadeado pedem o token.

**8.** No alto da página, clique em **Authorize** (Autorizar).

![Passo 8: o botão Authorize](imagens/docs-6-autorizar.png)

**9.** Em **Value**, cole o valor do `TOKEN_SERVIDOR` do seu `.env`. **10.** Clique em **Authorize** e depois em **Close** (Fechar). Não tire print com o seu token na tela.

![Passos 9 e 10: preencher o token](imagens/docs-7-token.png)

## Se aparecer uma mensagem em inglês

**No terminal da esquerda (servidor):**

| Aparece | O que quer dizer |
|---|---|
| `Uvicorn running on ... (Press CTRL+C to quit)` | no ar neste endereço (aperte Ctrl + C para parar) |
| `Application startup complete` | terminou de subir |
| `WatchFiles detected changes in ... Reloading...` | você salvou um arquivo, e o servidor está reiniciando |
| `"GET /produtos HTTP/1.1" 200 OK` | chegou um pedido GET, e o servidor respondeu 200 |
| `404 Not Found` | não achou o endereço ou o produto. Se a linha fala de `/favicon.ico`, ignore: é o navegador pedindo um ícone |
| `401 Unauthorized` | faltou o token, ou ele está errado |
| `422 Unprocessable Content` | o pedido não seguiu o formulário |
| `Shutting down` | está parando |

**Quando algo dá errado:**

| Aparece | O que fazer |
|---|---|
| `SyntaxError` ou `IndentationError` | erro de digitação no `api_loja.py`. A linha logo acima mostra onde. Corrija e salve: o servidor volta sozinho |
| `NameError` | um nome que o Python não conhece: confira se digitou certo |
| `Could not import module "api_loja"` | o terminal está fora da pasta `aula-04`: refaça os passos 2 e 3 |
| `ModuleNotFoundError` | falta um pacote: refaça o passo 4 |
| `running scripts is disabled` ou `a execução de scripts foi desabilitada` | pode ignorar: o `uv run` funciona assim mesmo |

## O que tem nesta pasta

| Arquivo ou pasta | Para que serve |
|---|---|
| `api_loja.py` | o servidor. A Prática 1 fica quase no fim dele |
| `conferir_pratica_1.py` | confere a Prática 1 |
| `cliente.py` | o cliente: pede a lista de produtos |
| `pratica_2.py` | a Prática 2: criar um produto e trocar o preço |
| `cliente_paginas.py` | pede a lista inteira, página por página |
| `checar_ambiente.py` | confere o seu computador (passo 6) |
| `exercicios/` | os enunciados |
| `dados/produtos.json` | os 200 produtos inventados |
| `imagens/` | as figuras deste arquivo |
| `logs/` | aparece quando você roda: guarda o que aconteceu |
| `.env.exemplo` | modelo do `.env`, com um token de treino |
| `.gitignore` | a lista do que não vai para o GitHub, como o `.env` |
| `pyproject.toml`, `uv.lock` e `.python-version` | a lista de pacotes e a versão do Python que o uv usa |
