# Exercícios · Aula 7 · Do MongoDB para o Postgres

Nada é entregue e nada vale nota: os exercícios servem para fixar. Os básicos são feitos junto na aula; os outros são para casa.

## Básico 1 (feito junto na aula) · Só o que mudou
No `consultas_mongo.ipynb`, complete a primeira **LACUNA**: o filtro que traz só os filmes com `atualizado_em` depois de 15/01/2027.

**Deu certo se** aparecem 6 filmes.

## Básico 2 (feito junto na aula) · Cada pessoa vira uma linha
No mesmo notebook, complete a segunda **LACUNA**: a linha que leva o `id_filme` para cada pessoa do elenco.

**Deu certo se** um filme dá 3 linhas e os 40 dão 120.

## Intermediário (para casa) · Os prêmios
Alguns filmes têm a lista `premios`. Cada prêmio tem dois campos: `premio` e `ano`.

**1.** No fim do `consultas_mongo.ipynb`, crie uma célula nova. Monte uma tabela com uma linha por prêmio e três colunas: `id_filme`, `premio` e `ano`.
**2.** Conte as linhas e quantos filmes diferentes aparecem.
**3.** Na aula, os dois lados batiam: 40 filmes e 40 filmes. Aqui são 8 filmes de 40. Isso é erro? E o que você contaria no MongoDB para provar que nenhum prêmio ficou para trás? Responda em até três frases.

- Pista 1: é o mesmo desenho do elenco, com um laço dentro do outro.
- Pista 2: a maioria dos filmes não tem o campo. O `.get` aceita um segundo valor, para usar quando o campo não existe: `filme.get("premios", [])` devolve uma lista vazia.
- Pista 3: para a pergunta 3, pense no que o pipeline compara na etapa de reconciliar, além do número de filmes.

**Deu certo se** a tabela tem 10 linhas, de 8 filmes, e nenhum erro apareceu.

## Desafio (para casa) · O filme que sumiu
No fim da aula, o pipeline mostrou 41 filmes de um lado e 42 do outro. Se você recomeçou, refaça a sequência do `LEIA-ME`, até o passo F.

**1.** Crie um arquivo `achar_filme.py`. Compare os códigos dos dois bancos e descubra qual filme está **só no Postgres**.
**2.** Escolha: apagar esse filme do Postgres ou marcar como inativo? Justifique em duas linhas. Lembre que a bilheteria das semanas passadas ainda usa o código dele.
**3.** Aplique a sua escolha no Postgres.

- Pista 1: comece com `from conexoes import abrir_mongo, abrir_postgres`.
- Pista 2: monte uma lista de códigos de cada lado. Depois, passe por uma e veja quem não está na outra, com `not in`.
- Pista 3: para marcar como inativo, a tabela precisa de uma coluna nova. Em SQL: `ALTER TABLE catalogo_filmes ADD COLUMN IF NOT EXISTS ativo BOOLEAN DEFAULT TRUE`.
- Pista 4: para mudar algo no Postgres, use `with engine.begin() as conexao:`, como no pipeline.

**Deu certo se** o seu código encontra um filme só e, depois da sua escolha, o Postgres tem 41 filmes ativos.

## Opcional (para casa) · O desenho
Abra o `arquitetura-modelo.drawio` em https://app.diagrams.net e ponha cada peça na área certa. Depois, desenhe as setas. O desenho pronto fica no Moodle.

**Para voltar ao começo:** `uv run python preparar_app.py`.
