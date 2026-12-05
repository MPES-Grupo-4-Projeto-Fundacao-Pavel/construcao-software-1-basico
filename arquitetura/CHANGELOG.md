# CHANGELOG

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versões no [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [1.0.0] - 2026-12-05

### Adicionado

- Trabalho final: sistema de cadastro com Flask e CSV (`projeto_final/`). O formulário tem cinco campos obrigatórios. O CSV é criado automaticamente e cada cadastro é acrescentado com Pandas e `concat`. Há validação no servidor e uma tabela com os cadastros.
- Exercícios de Pandas da aula 2 (`exercicios/pandas/`): alunos, análise de produtos e quatro relatórios com `merge`.
- Exercícios de Flask da aula 3 (`exercicios/flask/`): data do servidor, mensagem, saudação por GET e POST, e verificação de idade.
- Docker: `Dockerfile` e `docker-compose.yml`. Um comando sobe o cadastro (porta 5001) e os exercícios de Flask (porta 5002). Os exercícios de Pandas e os testes rodam sob demanda.
- 25 testes automatizados com pytest (`tests/`).
- Documentação de arquitetura com diagramas de componentes, casos de uso com ficha, classes e sequência (`docs/arquitetura.md`).
- Atividades de sexta entregues no Classroom: caso de uso "Acessar o Instagram" e diagrama de classes da locadora (`docs/atividades-sexta/`).
