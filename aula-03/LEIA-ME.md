# Aula 3 · Do notebook ao script que roda sem você

**Faça os passos 1 a 7 em casa, antes da aula. O passo 6 é opcional.** Eles levam alguns minutos e precisam de internet.
Nesta aula o trabalho é no seu computador, com o VS Code e o uv. Não usamos o Colab.

## Preparação (passo a passo)

**1. Baixe os arquivos da turma.** Escolha um jeito:
- **Com o Git**, no terminal, dentro da pasta onde você guarda o curso:
  ```
  git clone https://github.com/beatrixzsilva/m3-turma.git
  ```
  Já tem a pasta `m3-turma`? Entre nela e rode `git pull`.
- **Sem o Git:** baixe o ZIP em https://github.com/beatrixzsilva/m3-turma/archive/refs/heads/main.zip. No Windows, clique com o botão direito no arquivo e escolha **Extrair tudo**. Não trabalhe dentro do ZIP.

**2. Abra a pasta `aula-03` no VS Code.** Use **Arquivo > Abrir Pasta** (em inglês, *File > Open Folder*) e escolha a pasta `aula-03`, e não a pasta de fora. Se o VS Code perguntar se você confia nos autores, clique em **Sim** (*Yes*).

**3. Abra o terminal do VS Code.** Use **Terminal > Novo Terminal** (*Terminal > New Terminal*). A linha que aparece deve terminar com `aula-03`.

**4. Instale o que a aula usa:**
```
uv sync
```
O uv escreve em inglês. Deu certo se ele terminou sem a palavra `error`. Se faltar o Python 3.13, ele baixa sozinho.

**5. Crie o seu arquivo `.env`:**
```
cp .env.exemplo .env
```
O comando é o mesmo no Windows (PowerShell) e no Mac. Se der certo, não aparece nada no terminal. A senha que está nele é de treino.

**6. (Opcional) Gere as vendas da rede.** Só para quem quiser repetir em casa a demonstração da Parte 4:
```
uv run python gerar_vendas_rede.py
```
São vendas inventadas. Elas ocupam cerca de 35 MB no seu computador. Deu certo se apareceu "Pronto".

**7. Confira se está tudo certo:**
```
uv run python checar_ambiente.py
```
Deu certo se a última linha for **Tudo pronto para a Aula 3**. Se não for, a mensagem diz qual passo refazer.

**8. O terminal não reconhece o `uv`?** Feche o VS Code, abra de novo e repita o passo 4.

**9. Deu erro?** Mande um print da tela no fórum do Moodle ou no plantão. **Nunca cole nem fotografe o que está dentro do `.env`.**

## Se aparecer uma mensagem em inglês

| No terminal aparece | O que quer dizer | O que fazer |
|---|---|---|
| `can't open file` ou `No such file or directory` | não achou o arquivo | o terminal está fora da pasta `aula-03`: refaça os passos 2 e 3 |
| `ModuleNotFoundError` | falta um pacote | use `uv run python ...`, e não só `python ...`; se continuar, refaça o passo 4 |
| `running scripts is disabled` ou `a execução de scripts foi desabilitada` | o Windows bloqueou um atalho do VS Code | pode ignorar: o `uv run` funciona assim mesmo |
| `SyntaxError` ou `IndentationError` | erro de digitação ou de espaço no começo da linha | confira a linha que o número indica |
| `NameError` | um nome que o Python não conhece | confira se digitou certo e se o `import` está no começo |
| `not a git repository` | a pasta não veio pelo Git | normal para quem baixou o ZIP: acompanhe o `git status` pela tela da professora |

## O que tem nesta pasta

| Arquivo ou pasta | Para que serve |
|---|---|
| `atualizar_precos.py` | Partes 1, 2 e 3: o script que a gente roda e melhora |
| `gerar_vendas_rede.py` | Parte 4, a professora mostra; opcional para repetir em casa (passo 6) |
| `comparar_formatos.py` | Parte 4, a professora mostra; opcional para repetir em casa |
| `coletar_nomes.py` | API: para completar na aula |
| `checar_ambiente.py` | confere o seu computador (passo 7) |
| `exercicios/` | os enunciados, em três níveis |
| `dados/` | os arquivos que os scripts leem e salvam |
| `dados/exemplos/` | o log da rede, inventado, para ler na aula |
| `dados/reserva/` | respostas do IBGE coletadas em 30/12/2026, para quando o IBGE não responder |
| `logs/` | aparece quando você roda: guarda o que aconteceu |
| `.env.exemplo` | modelo do `.env`, sem senha de verdade |
| `.gitignore` | a lista do que não vai para o GitHub, como o `.env` |
| `pyproject.toml`, `uv.lock` e `.python-version` | a lista de pacotes e a versão do Python que o uv usa |

Os preços são da Tabela FIPE, do mesmo arquivo da Aula 1. No `fipe_precos_segunda.csv`, o nome da coluna de preço foi trocado de propósito.

Os nomes da parte de API são do IBGE (Censo 2010).
