# Aula 7 · Do MongoDB para o Postgres, e o primeiro desenho de arquitetura

**Faça os passos 1 a 9 em casa, antes da aula.** Não há programa novo: são os mesmos **Postgres**, **MongoDB** e **Compass** da Aula 6.

Os filmes, as pessoas e as datas são **dados sintéticos, gerados para a aula**. Nenhum é de filme ou pessoa real.

**Não fez a Aula 6?** Tudo bem: os dados são outros. Você só precisa dos programas instalados. **Fez?** Os filmes da Aula 6 ficam guardados: esta aula usa outro banco no MongoDB e outras tabelas no Postgres.

**Nesta página:** [Preparação](#preparação-passo-a-passo) · [Na aula: o notebook](#na-aula-o-notebook) · [Na aula: o pipeline](#na-aula-o-pipeline) · [Sem o MongoDB](#sem-o-mongodb) · [Instalar o MongoDB e o Compass](#instalar-o-mongodb-e-o-compass) · [Ligar o MongoDB](#ligar-o-mongodb) · [Ligar o Postgres](#ligar-o-postgres) · [Porta diferente](#porta-diferente) · [Mensagens em inglês](#se-aparecer-uma-mensagem-em-inglês) · [Arquivos](#o-que-tem-nesta-pasta)

## Preparação (passo a passo)

**1. Baixe os arquivos da turma.** Escolha um jeito:
- **Com o Git**, no terminal, dentro da pasta onde você guarda o curso:
  ```
  git clone https://github.com/beatrixzsilva/m3-turma.git
  ```
  Já tem a pasta `m3-turma`? Entre nela e rode `git pull`.
- **Sem o Git:** baixe o ZIP em https://github.com/beatrixzsilva/m3-turma/archive/refs/heads/main.zip. No Windows, clique com o botão direito no arquivo e escolha **Extrair tudo**. Não trabalhe dentro do ZIP.

**2. Abra a pasta `aula-07` no VS Code.** Use **Arquivo > Abrir Pasta** (*File > Open Folder*) e escolha a pasta `aula-07`, e não a pasta de fora. Se o VS Code perguntar se você confia nos autores, clique em **Sim** (*Yes*).

**3. Abra o terminal do VS Code.** Use **Terminal > Novo Terminal** (*Terminal > New Terminal*). A linha que aparece deve terminar com `aula-07`.

**4. Instale os pacotes da aula:**
```
uv sync
```

**5. Crie o seu arquivo `.env`:**
```
cp .env.exemplo .env
```
O comando é o mesmo no Windows (PowerShell) e no Mac. Se der certo, não aparece nada no terminal. **Não copie o `.env` da Aula 6:** o nome do banco do MongoDB mudou.

**6. Preencha a senha do Postgres.** Abra o arquivo `.env` no VS Code, escreva a sua senha logo depois de `PG_SENHA=`, sem espaço, e salve (**Ctrl + S**; no Mac, **Cmd + S**).
- É a mesma senha das Aulas 5 e 6.
- Se a senha tem espaço ou `#`, escreva entre aspas simples: `PG_SENHA='minha senha'`.
- Escreva no `.env`, e **não** no `.env.exemplo`: só o `.env` fica fora do GitHub.
- O MongoDB não pede senha.

**7. Confira se os dois bancos estão ligados.** Normalmente eles ligam junto com o computador. Se o passo 8 disser que um está desligado, veja [Ligar o MongoDB](#ligar-o-mongodb) ou [Ligar o Postgres](#ligar-o-postgres).

**8. Confira se está tudo certo:**
```
uv run python checar_ambiente.py
```
Deu certo se aparecer **Tudo pronto para a Aula 7**. Se não aparecer, a mensagem diz o que refazer.

**9. Prepare o notebook.** No VS Code, clique em `consultas_mongo.ipynb`. No canto superior direito, clique em **Selecionar Kernel** (*Select Kernel*), depois em **Ambientes do Python** (*Python Environments*), e escolha o que tem `.venv` no nome. Não precisa rodar nada ainda.

**O terminal não reconhece o `uv`?** Feche o VS Code, abra de novo e repita o passo 4.

**Deu erro?** Mande um print da tela no fórum do Moodle. **Nunca cole nem fotografe o que está dentro do `.env`.**

## Na aula: o notebook
1. No terminal, ponha os 40 filmes no banco do aplicativo:
   ```
   uv run python preparar_app.py
   ```
2. Abra o `consultas_mongo.ipynb` e rode as células de cima para baixo, com **Shift + Enter**.

## Na aula: o pipeline
Rode na ordem, no terminal. A tabela mostra o que deve aparecer no fim de cada rodada do pipeline, do lado do aplicativo e do lado do Postgres.

| Passo | Comando | Filmes | Elenco |
|---|---|---|---|
| A. Ponto de partida | `uv run python preparar_app.py` | | |
| B. Primeira carga | `uv run python pipeline_catalogo.py` | 40 x 40 | 120 x 120 |
| C. O aplicativo muda 3 filmes e cria 2 | `uv run python app_mudar_catalogo.py` | | |
| D. Carga só do que mudou | `uv run python pipeline_catalogo.py` | 42 x 42 | 127 x 127 |
| E. De novo, sem nada mudar | `uv run python pipeline_catalogo.py` | 42 x 42 | 127 x 127 |
| F. O aplicativo apaga um filme | `uv run python app_apagar_filme.py` e depois `uv run python pipeline_catalogo.py` | a turma descobre | a turma descobre |

**A contagem deu diferente, ou rodou fora de ordem?** Volte ao passo A: o `preparar_app.py` recomeça tudo.

**Quer ver um filme no Compass?** Conecte em `mongodb://localhost:27017`, abra o banco `cinema_app` e a coleção `filmes`. Clique em **Find** (buscar) para atualizar a tela.

## Sem o MongoDB
Dá para rodar o pipeline inteiro com uma cópia do catálogo, guardada em arquivos. As consultas do notebook você acompanha pela tela da professora.

1. Rode `uv run python preparar_app.py`. Ele avisa que o MongoDB não respondeu e prepara só o Postgres.
2. No topo do `pipeline_catalogo.py`, troque a `FONTE` para `"reserva"`.
3. Nos passos em que o aplicativo muda, troque a linha `RETRATO` em vez de rodar o script do aplicativo:

| Passo | `RETRATO` |
|---|---|
| B | `"dados/retrato_1_inicio.json"` |
| D e E | `"dados/retrato_2_mudou.json"` |
| F | `"dados/retrato_3_apagou.json"` |

Salve o arquivo (**Ctrl + S**; no Mac, **Cmd + S**) antes de cada rodada.

## Instalar o MongoDB e o Compass
São dois programas: o **MongoDB** é o banco, que trabalha escondido, e o **Compass** é a janela para ver o que está dentro dele. É como o Postgres e o DBeaver.

**Antes, confira o seu computador:**
- **Windows:** o MongoDB 9.0 é feito para o **Windows 11**. No Windows 10, a instalação pode até funcionar, mas o fabricante não garante: teste antes da aula.
- **Mac:** o MongoDB 9.0 pede o **macOS 15 ou mais novo**.
- Computadores muito antigos podem não rodar o MongoDB, mesmo com a instalação certa.
- A instalação pede permissão de **administrador**. Computador de trabalho costuma não ter.

### No Windows
1. Abra https://www.mongodb.com/try/download/community. A página é em inglês. Escolha:
   - **Version** (versão): a 9.0;
   - **Platform** (plataforma): **Windows**;
   - **Package** (pacote): **msi**.

   Clique em **Download** (baixar).
2. Dê dois cliques no arquivo que baixou. Se o Windows perguntar se o programa pode fazer alterações, clique em **Sim**.
3. Clique em **Next** (avançar), aceite os termos de uso, se concordar com eles, e escolha **Complete** (completa).
4. Na tela seguinte, **deixe marcado** *Install MongoD as a Service* (instalar o MongoDB como serviço) e não mude mais nada. É isso que faz o banco ligar sozinho com o computador.
5. Deixe marcado *Install MongoDB Compass* (instalar o Compass).
6. Clique em **Install** (instalar) e espere. Demora alguns minutos. No fim, clique em **Finish** (terminar).
7. Procure **MongoDB Compass** no menu Iniciar e abra.

**O Compass não apareceu?** Baixe em https://www.mongodb.com/try/download/compass e instale. Escolha a versão completa, e **não** a que tem *Readonly* (só leitura) no nome: ela não deixa inserir documentos.

### No Mac
Este caminho é mais longo. Faça com calma, no aplicativo **Terminal**.
1. Instale as ferramentas da Apple. Vai abrir uma janela: aceite e espere terminar.
   ```
   xcode-select --install
   ```
2. Confira se você tem o **Homebrew**, um instalador de programas:
   ```
   brew --version
   ```
   Não reconheceu? Abra https://brew.sh/pt-br, copie o comando da página, cole no Terminal e siga o que ele pedir. No fim, ele mostra alguns comandos em *Next steps* (próximos passos): rode também.
3. Rode estas linhas, uma de cada vez:
   ```
   brew tap mongodb/brew
   brew trust mongodb/brew
   brew update
   brew install mongodb-community
   ```
   Se o `brew trust` não for reconhecido, o seu Homebrew é mais antigo: siga para a linha seguinte.
4. Ligue o MongoDB:
   ```
   brew services start mongodb-community
   ```
5. Baixe o Compass em https://www.mongodb.com/try/download/compass. Abra o arquivo e arraste o ícone para a pasta **Aplicativos**.

## Ligar o MongoDB
**No Windows**
1. Aperte a tecla **Windows**, escreva `serviços` e abra o programa **Serviços**.
2. Procure na lista um nome que começa com `MongoDB`.
3. Olhe a coluna **Status**. Se não estiver escrito **Em execução**, clique com o botão direito no nome e escolha **Iniciar**.
4. Rode de novo o `checar_ambiente.py`.

Não achou nenhum `MongoDB` na lista? Ele não foi instalado como serviço: instale de novo, sem desmarcar nada.
O serviço não inicia, nem depois de reiniciar o computador? Pode ser um computador antigo demais. Escreva no fórum do Moodle. Enquanto isso, use a reserva: [Sem o MongoDB](#sem-o-mongodb).

**No Mac:** `brew services start mongodb-community`

## Ligar o Postgres
**No Windows**, é o mesmo caminho: programa **Serviços**, nome que começa com `postgresql`, botão direito, **Iniciar**.

**No Mac**, depende de como você instalou:
- **Postgres.app:** abra o aplicativo e clique em **Start** (iniciar).
- **Homebrew:** rode `brew services list`, veja o nome que aparece (como `postgresql@17`) e rode `brew services start postgresql@17`, com o nome do seu.
- **Instalador do site:** reinicie o computador. O Postgres liga junto.

## Porta diferente
A porta é o número da entrada do banco. No Postgres, o normal é **5432**. Quem tem duas versões costuma ter outra, como 5433. Se o `checar_ambiente.py` disser que outra porta responde, troque o número em `PG_PORTA` no `.env`, salve e rode de novo.

## Se aparecer uma mensagem em inglês

| Aparece | O que quer dizer e o que fazer |
|---|---|
| `ServerSelectionTimeoutError` ou `connect ECONNREFUSED` | o MongoDB não respondeu: [Ligar o MongoDB](#ligar-o-mongodb) |
| `Connection refused` | o Postgres está desligado ou a porta é outra: [Ligar o Postgres](#ligar-o-postgres) |
| `password authentication failed` ou `autenticação do tipo senha falhou` | usuário ou senha do Postgres errados: passo 6 |
| `KeyError` | o filme não tem esse campo, ou o nome está errado. Use o `.get` |
| `NameError` | uma célula de cima não foi rodada. Rode de cima para baixo |
| `unknown operator` | o `$gt` foi escrito errado |
| `ModuleNotFoundError` | falta um pacote (passo 4), ou o notebook está com outro Python (passo 9) |
| `SyntaxError` | erro de digitação: veja se faltou fechar chaves, aspas ou parênteses |
| `SystemExit` no notebook | leia a mensagem PAREI AQUI, logo acima: ela diz o que fazer |
| `running scripts is disabled` ou `a execução de scripts foi desabilitada` | pode ignorar: o `uv run` funciona assim mesmo |

**Preciso do Colab nesta aula?** Não. O Colab roda na internet e não alcança os bancos do seu computador.

**Preciso instalar o Draw.io?** Não. Na aula, só a professora desenha. Em casa, ele abre no navegador.

## O que tem nesta pasta

| Arquivo ou pasta | Para que serve |
|---|---|
| `checar_ambiente.py` | confere o seu computador (passo 8) |
| `preparar_app.py` | o ponto de partida. Serve também para recomeçar |
| `consultas_mongo.ipynb` | o notebook da primeira parte: contar, filtrar e achatar |
| `pipeline_catalogo.py` | leva o catálogo do MongoDB para o Postgres, só com o que mudou |
| `app_mudar_catalogo.py` e `app_apagar_filme.py` | fazem o papel do aplicativo do cinema |
| `conexoes.py` | a conexão com os dois bancos. Os outros arquivos usam este |
| `exercicios/` | os enunciados |
| `arquitetura-modelo.drawio` | o desenho para completar em casa |
| `dados/` | três retratos do catálogo: no início, depois da mudança e depois do filme apagado |
| `bruto/` e `logs/` | aparecem quando você roda o pipeline: o que chegou em cada carga e o que aconteceu |
| `.env.exemplo` | modelo do `.env`, com a senha vazia |
| `.gitignore` | a lista do que não vai para o GitHub, como o `.env` |
| `pyproject.toml`, `uv.lock` e `.python-version` | a lista de pacotes e a versão do Python que o uv usa |
