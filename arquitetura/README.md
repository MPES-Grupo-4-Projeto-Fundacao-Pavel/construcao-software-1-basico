# Sistema de Cadastro Simples com Flask + CSV

Trabalho da disciplina de **Arquitetura (Básico)**: uma aplicação web em Flask que recebe os dados de uma pessoa por um formulário HTML e os guarda num arquivo CSV usando Pandas, sem apagar os cadastros anteriores. Estão aqui também os exercícios de Pandas e de Flask feitos em aula.

**Módulo:** Construção de Software I (Básico), MPES 2026.2, CESAR School
**Grupo:** Grupo 4 · Projeto Fundação Pável
**Professor:** Walter Seiffert
**Aulas:** 04/12/2026 (sex) e 05/12/2026 (sáb), online
**Horários:** Sexta: 14h às 17h e 18h às 21h · Sábado: 08h às 12h e 13h às 18h

> Este projeto ficava no repositório `arquitetura-basico-flask-pandas`, que foi arquivado. O histórico de commits veio junto, e as versões agora são as tags `arquitetura-v1.0.0` e `arquitetura-v1.0.1`.

![Tela do cadastro](docs/tela-cadastro.jpg)

## Entregáveis

| Artefato | Onde está | Situação |
|---|---|---|
| Trabalho final: cadastro com Flask, Pandas e CSV | [`projeto_final/`](projeto_final/) | feito |
| Arquitetura: componentes, casos de uso com ficha, classes e sequência | [`docs/arquitetura.md`](docs/arquitetura.md) e seção [Arquitetura](#arquitetura) | feito |
| Exercícios de Pandas (aula 2) | [`exercicios/pandas/`](exercicios/pandas/) | feito |
| Exercícios de Flask (aula 3) | [`exercicios/flask/`](exercicios/flask/) | feito |
| Testes automatizados | [`tests/`](tests/) e seção [Checklist de requisitos e evidências](#checklist-de-requisitos-e-evidências) | 25 testes passando |
| Atividades de sexta: caso de uso "Acessar o Instagram" e diagrama de classes da locadora (PDF e DOCX) | [`docs/atividades-sexta/`](docs/atividades-sexta/) | entregues no Classroom em 04/12 |
| Scripts de Pandas feitos pelo grupo em aula | [`exercicios/pandas/grupo4/`](exercicios/pandas/grupo4/) | feito |
| Docker: aplicação inteira com um comando | [`Dockerfile`](Dockerfile) e [`docker-compose.yml`](docker-compose.yml) | feito |
| CHANGELOG e versão | [`CHANGELOG.md`](CHANGELOG.md) e seção [Versões](#versões) | feito |

## Arquitetura

```mermaid
flowchart LR
    usuario(["Usuário"])

    subgraph cliente["Cliente (navegador)"]
        html["templates/index.html<br/>formulário + tabela"]
    end

    subgraph servidor["Servidor Flask (app.py)"]
        rotas["Rotas<br/>GET /  ·  POST /salvar"]
        pessoa["Pessoa<br/>validação"]
        repo["CadastroCSV<br/>Pandas"]
    end

    csv[("data/dados.csv")]

    usuario --> html
    html -- "POST /salvar" --> rotas
    rotas -- "HTML ou redirect" --> html
    rotas --> pessoa
    rotas --> repo
    repo <--> csv
```

**Como funciona:**

1. O usuário preenche o formulário e clica em Salvar.
2. O Flask recebe os dados e a classe `Pessoa` valida os campos.
3. A classe `CadastroCSV` lê o CSV existente, concatena o novo registro com `pd.concat` e grava tudo de volta.
4. A página recarrega com a confirmação e a tabela atualizada.

Se o arquivo não existe, ele é criado só com o cabeçalho no primeiro acesso.

Os diagramas de casos de uso, a ficha do UC01, o diagrama de classes, o diagrama de sequência e as decisões de projeto estão em [`docs/arquitetura.md`](docs/arquitetura.md).

## Estrutura

```
arquitetura/
├── README.md
├── CHANGELOG.md
├── requirements.txt          flask, pandas e pytest
├── Dockerfile                imagem única com Python 3.12, Flask e Pandas
├── docker-compose.yml        serviços cadastro, exercicios-flask, pandas e testes
├── projeto_final/            trabalho final
│   ├── app.py                classes Pessoa (validação) e CadastroCSV (Pandas) e rotas Flask
│   ├── data/                 dados.csv é criado aqui quando a aplicação sobe
│   └── templates/index.html  formulário, tabela e estilo da página
├── exercicios/
│   ├── pandas/               alunos.py, produtos.py, relatorios.py, leitura.py e dados/ (CSVs da aula)
│   │   └── grupo4/           scripts feitos pelo grupo em aula (DataFrame de alunos e produtos.csv)
│   └── flask/                app.py com as rotas dos exercícios e templates/index.html
├── tests/                    testes do trabalho final e dos exercícios
└── docs/                     arquitetura, print da tela e atividades de sexta (PDF e DOCX)
```

## Como rodar com Docker (recomendado)

Só é preciso ter o [Docker Desktop](https://www.docker.com/products/docker-desktop/) instalado. Não precisa de Python na máquina. Os comandos são os mesmos no Windows, no macOS e no Linux, rodados dentro da pasta `arquitetura/`:

```bash
docker compose up --build
```

| O quê | Endereço |
|---|---|
| Trabalho final (cadastro) | http://localhost:5001 |
| Exercícios de Flask | http://localhost:5002 |

Os cadastros ficam em `projeto_final/data/dados.csv` no seu computador, montado como volume, e continuam lá depois que o container para. Para parar, use `Ctrl+C` ou `docker compose down`.

Os exercícios de Pandas e os testes rodam sob demanda:

```bash
docker compose run --rm pandas   # 3 exercícios de Pandas, relatórios em exercicios/pandas/saida/
docker compose run --rm testes   # 25 testes automatizados
```

As portas do computador são 5001 e 5002 porque, no macOS, a 5000 é do AirPlay. Dentro do container o Flask roda na 5000.

## Instalação sem Docker

É preciso ter Python 3.10 ou mais novo.

**Windows (PowerShell):**

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Uso sem Docker

### Trabalho final

```bash
cd projeto_final
python app.py
```

Abra http://127.0.0.1:5000. Os cadastros ficam em `projeto_final/data/dados.csv`.

> **macOS:** a porta 5000 costuma estar ocupada pelo AirPlay. Rode com `PORTA=5001 python app.py` e abra http://127.0.0.1:5001. No Windows, se precisar trocar a porta, use `$env:PORTA=5001` antes de rodar.

### Exercícios de Pandas

Os scripts rodam de dentro da pasta, porque usam os CSVs de `dados/`:

```bash
cd exercicios/pandas
python alunos.py       # exercício 1: DataFrame de alunos
python produtos.py     # exercício 2: análise do produtos.csv
python relatorios.py   # exercício 3: merge das 4 bases e 4 relatórios em saida/
```

Os scripts que o grupo escreveu durante a aula estão em `grupo4/` e também rodam de dentro da própria pasta:

```bash
cd exercicios/pandas/grupo4
python dataframe_alunos_grupo4.py
python exercicio_parte1_grupo4.py
python exercicio_parte2_grupo4.py
```

Resultados com os dados da aula:

| Exercício | Pergunta | Resposta |
|---|---|---|
| 1 | Alunos com nota acima de 80 | Ana, Carla e Eva |
| 1 | Média, máxima e mínima | 82,4 · 95,0 · 61,5 |
| 2 | Quantos produtos | 30 |
| 2 | Soma das quantidades | 1067 |
| 2 | Média do valor de venda | R$ 159,40 |
| 2 | Fornecedor com mais produtos | Havan (código 9), com 5 |
| 3 | Relatórios | `saida/relatorio1.csv` a `relatorio4.csv` |

Os CSVs do professor vêm do Excel no Windows, por isso `leitura.py` lê todos da mesma forma:

- separador `;`;
- vírgula como separador decimal;
- nomes de coluna normalizados para minúsculas.

Lidos com as opções padrão do `read_csv`, que é o que o gabarito do slide 69 faz, os arquivos dão erro de encoding.

O encoding também muda de arquivo para arquivo. O `categorias.csv` está em `cp1252`, mas o `produtos.csv` foi salvo em `cp850`, o padrão antigo do DOS. Lido como `cp1252`, que é o que os slides usam, "Calças" vira "Cal‡as". Por isso o `leitura.py` define o encoding de cada arquivo.

### Exercícios de Flask

```bash
cd exercicios/flask
python app.py
```

A página inicial tem um botão para cada exercício:

1. data do servidor;
2. mensagem do servidor;
3. saudação por GET;
4. saudação por POST;
5. verificação de idade por POST.

O exercício "Juntando tudo" dos slides virou o trabalho final.

## Testes

De dentro da pasta `arquitetura/`:

```bash
python -m pytest -v
```

Os testes usam um CSV temporário, então não mexem no `dados.csv` de verdade.

## Checklist de requisitos e evidências

Requisitos do enunciado do trabalho final (aula 3, slides 54 e 55). Os testes automatizados foram rodados em 05/12/2026 e deram 25 aprovados. O teste manual foi feito no navegador, no mesmo dia, com um cadastro de exemplo.

| Requisito | Procedimento | Esperado | Obtido | Situação |
|---|---|---|---|---|
| Criar o CSV automaticamente | `test_cria_csv_automaticamente` | `data/dados.csv` criado quando a aplicação sobe, com cabeçalho | criado com `nome, idade, telefone, endereco, hobby` | ✅ |
| Formulário com nome, idade, telefone, endereço e hobby obrigatórios | `test_formulario_tem_os_cinco_campos_obrigatorios` | 5 campos com `required` e botão Salvar | 5 campos e botão presentes | ✅ |
| Cadastro salva corretamente no CSV | `test_salva_cadastro_no_csv_e_confirma` e teste manual | linha gravada com os 5 valores | gravada; telefone `081...` e endereço com vírgula preservados | ✅ |
| Não sobrescrever dados existentes | `test_nao_sobrescreve_registros_anteriores` | 3 cadastros resultam em 3 linhas, na ordem | 3 linhas, na ordem | ✅ |
| Pandas: uso de DataFrame e concatenação | revisão de `app.py` | `pd.DataFrame`, `pd.concat` e `to_csv` | `CadastroCSV.salvar` usa os três | ✅ |
| Página de confirmação ou recarga | `test_salva_cadastro_no_csv_e_confirma` | mensagem de sucesso depois de salvar | "Cadastro de NOME salvo com sucesso" e tabela atualizada | ✅ |
| Campos obrigatórios validados também no servidor | `test_recusa_campo_vazio` (5 casos) | HTTP 400 e nada gravado | 400 e CSV vazio nos 5 casos | ✅ |
| Idade válida | `test_recusa_idade_invalida` (4 casos) | `abc`, `-1`, `200` e `3.5` recusados | 400 nos 4 casos | ✅ |
| Executar em qualquer máquina | `docker compose up --build`, `run --rm testes` e `run --rm pandas` | cadastro em :5001 e exercícios em :5002 | cadastro gravou no CSV do host; 25 testes passaram no container | ✅ |
| Separação entre templates e backend | revisão da estrutura | HTML (com o estilo) em `templates/`, Python em `app.py`, igual à estrutura do slide 54 | conforme a [estrutura](#estrutura) | ✅ |
| Exercícios de Pandas | `test_alunos`, `test_produtos`, `test_relatorios`, `test_acentos_lidos_corretamente` | respostas da tabela de resultados | conferem | ✅ |
| Exercícios de Flask | `test_pagina_e_rotas_get`, `test_saudacao_get_e_post`, `test_verificar_idade*` | respostas JSON dos slides | conferem, e também no navegador | ✅ |

## Limitações

- **Escrita concorrente:** cada cadastro relê e regrava o CSV inteiro. Com duas pessoas salvando no mesmo instante, uma gravação pode se perder. Para a disciplina é suficiente. Em produção, o caminho é um banco de dados ou o modo de acréscimo (`mode="a"`) com trava de arquivo.
- **Desempenho:** regravar o arquivo inteiro a cada cadastro fica lento com dezenas de milhares de linhas.
- **Sem edição nem exclusão:** o enunciado pede só o cadastro.
- **Sem autenticação:** qualquer pessoa com acesso ao endereço consegue cadastrar.
- **Dados da aula com inconsistências:** em `produtos.csv`, os produtos 21 e 30 ("Camisas Polo Sport") estão na categoria Tênis e o 5 ("Jaqueta de basquete") está em Botas. Há 9 descrições repetidas com fornecedores diferentes e um "Camias polo". Os relatórios mostram os dados como vieram, sem corrigir.

## Versões

| Versão | Data | O que fechou |
|---|---|---|
| v1.0.0 | 05/12/2026 | trabalho final, exercícios das aulas 2 e 3, testes e arquitetura |
| v1.0.1 | 05/12/2026 | `projeto_final/` idêntico à estrutura do slide 54 e CSV criado na subida |

Detalhes no [CHANGELOG](CHANGELOG.md).

## Autores

Grupo 4 do MPES 2026.2:

- David Bezerra
- Leonardo Pessoa Cavalcanti
- Mácio Arruda
- Pedro Henrique Guimarães Liberal
- Victor Rodrigues

## Uso de IA generativa

O grupo usou IA generativa (Claude, da Anthropic, pelo Claude Code) como apoio em:

- leitura dos slides e da transcrição da aula, e organização do que era pedido;
- escrita do código do trabalho final, dos exercícios e dos testes;
- diagramas de arquitetura e redação da documentação.

As decisões de escopo, a conferência dos resultados e a validação no navegador foram do grupo, que responde por todo o conteúdo entregue.
