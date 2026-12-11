# CHANGELOG

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versões no [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Alterado

- O projeto saiu do repositório `arquitetura-basico-flask-pandas` e passou a ficar em `construcao-software-1-basico/arquitetura/`, com o histórico preservado. As tags viraram `arquitetura-v1.0.0` e `arquitetura-v1.0.1`.
- A imagem Docker passou a se chamar `construcao-software-arquitetura`.

### Adicionado

- Versões em DOCX das atividades de sexta, em `docs/atividades-sexta/`.
- Scripts de Pandas feitos pelo grupo em aula, em `exercicios/pandas/grupo4/`.

### Corrigido

- Os scripts de `exercicios/pandas/grupo4/` leem `produtos.csv` em `cp850`, como o `leitura.py`. Em `cp1252`, "Calças" saía como "Cal‡as". As contas não mudam.

## [1.0.1] - 2026-12-05

### Alterado

- `projeto_final/` segue exatamente a estrutura do slide 54: `app.py`, `data/` e `templates/index.html`. As classes `Pessoa` e `CadastroCSV` passaram de `cadastro.py` para dentro do `app.py`, com o mesmo desenho. O CSS saiu de `static/estilo.css` e foi para dentro do `index.html`.
- `data/dados.csv` passa a ser criado quando a aplicação sobe, e não só no primeiro acesso à página.

## [1.0.0] - 2026-12-05

### Adicionado

- Trabalho final: sistema de cadastro com Flask e CSV (`projeto_final/`). O formulário tem cinco campos obrigatórios. O CSV é criado automaticamente e cada cadastro é acrescentado com Pandas e `concat`. Há validação no servidor e uma tabela com os cadastros.
- Exercícios de Pandas da aula 2 (`exercicios/pandas/`): alunos, análise de produtos e quatro relatórios com `merge`.
- Exercícios de Flask da aula 3 (`exercicios/flask/`): data do servidor, mensagem, saudação por GET e POST, e verificação de idade.
- Docker: `Dockerfile` e `docker-compose.yml`. Um comando sobe o cadastro (porta 5001) e os exercícios de Flask (porta 5002). Os exercícios de Pandas e os testes rodam sob demanda.
- 25 testes automatizados com pytest (`tests/`).
- Documentação de arquitetura com diagramas de componentes, casos de uso com ficha, classes e sequência (`docs/arquitetura.md`).
- Atividades de sexta entregues no Classroom: caso de uso "Acessar o Instagram" e diagrama de classes da locadora (`docs/atividades-sexta/`).
