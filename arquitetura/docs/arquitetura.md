# Arquitetura do Sistema de Cadastro

Modelagem do trabalho final com os diagramas UML vistos na aula de sexta (04/12/2026): caso de uso com ficha, classes e sequência. Os diagramas estão em Mermaid, que o GitHub desenha direto na página.

## 1. Visão de componentes

O sistema tem duas camadas e um arquivo. O navegador é o cliente. O Flask é o servidor e cuida das rotas e da validação. O Pandas cuida da persistência no CSV.

```mermaid
flowchart LR
    usuario(["Usuário"])

    subgraph cliente["Cliente (navegador)"]
        html["templates/index.html<br/>formulário + tabela"]
    end

    subgraph servidor["Servidor Flask (app.py)"]
        rotas["Rotas<br/>GET /  ·  POST /salvar"]
        pessoa["Pessoa<br/>validação do formulário"]
        repo["CadastroCSV<br/>Pandas: read_csv, concat, to_csv"]
    end

    csv[("data/dados.csv")]

    usuario --> html
    html -- "POST /salvar<br/>(form HTML)" --> rotas
    rotas -- "HTML renderizado<br/>ou redirect" --> html
    rotas --> pessoa
    rotas --> repo
    repo <--> csv
```

**Decisões:**

| Decisão | Por quê |
|---|---|
| Formulário HTML com `POST` comum, sem JavaScript | É o que o enunciado pede (slide 50), funciona sem script e o navegador já bloqueia campo vazio com `required`. |
| Validação também no servidor (`Pessoa.do_formulario`) | O `required` do HTML pode ser contornado. O servidor é quem garante que nada incompleto vai para o CSV. |
| Tudo em `app.py`, separado em classes | Segue a estrutura de pastas do slide 54 (`app.py`, `data/`, `templates/index.html`). Dentro do arquivo, domínio, persistência e rotas ficam em blocos separados. |
| Persistência separada das rotas (`CadastroCSV`) | As rotas não sabem que existe um CSV. Trocar por banco de dados mexe numa classe só. Também permite testar com um arquivo temporário. |
| `concat` de um DataFrame novo com o existente | É o que o enunciado pede (Pandas e concatenação). Para o volume da disciplina é suficiente. Ver limitações no README. |
| Redirect depois do `POST` (padrão Post/Redirect/Get) | Apertar F5 depois de salvar não duplica o cadastro. |
| CSV criado na subida da aplicação | `criar_app` chama `garantir_arquivo`, então `data/dados.csv` existe antes do primeiro acesso. |
| Telefone gravado e lido como texto | Mantém o zero à esquerda (`081...`), que viraria número e se perderia. |

## 2. Diagrama de casos de uso

```mermaid
flowchart LR
    ator(["👤 Usuário"])

    subgraph sistema["Sistema de Cadastro"]
        uc1(["UC01 Cadastrar pessoa"])
        uc2(["UC02 Validar dados"])
        uc3(["UC03 Consultar cadastros"])
    end

    ator --- uc1
    ator --- uc3
    uc1 -. "«include»" .-> uc2
```

Validar dados é `include`: todo cadastro passa por ela, sem exceção. Consultar cadastros é um caso de uso próprio porque o usuário chama direto, ao abrir a página.

### Ficha do UC01: Cadastrar pessoa

| Item | Descrição |
|---|---|
| Identificador | UC01 |
| Nome | Cadastrar pessoa |
| Descrição | O usuário informa os dados de uma pessoa e o sistema os guarda no arquivo CSV, sem apagar os cadastros anteriores. |
| Ator principal | Usuário |
| Prioridade | Essencial |
| Pré-condição | O servidor Flask está rodando e o usuário abriu a página inicial. |
| Pós-condição | A pessoa está gravada como uma nova linha em `data/dados.csv` e aparece na tabela da página. |
| RNF | Os dados ficam em CSV legível no Excel. Os registros anteriores nunca são sobrescritos. |

**Fluxo principal:**

| Ator | Sistema |
|---|---|
| 1. Abre a página inicial. | |
| | 2. Cria `data/dados.csv` se ele ainda não existir e mostra o formulário e a tabela de cadastros. |
| 3. Preenche nome, idade, telefone, endereço e hobby. | |
| 4. Clica em Salvar. | |
| | 5. Valida os dados (UC02). |
| | 6. Acrescenta a pessoa ao CSV. |
| | 7. Recarrega a página com a mensagem "Cadastro de NOME salvo com sucesso" e a pessoa na tabela. |

**Fluxos alternativos:**

- **4a. Campo vazio no navegador:** o navegador não envia o formulário e aponta o campo que falta. O fluxo volta ao passo 3.
- **5a. Campo vazio ou só com espaços (o `required` foi contornado):** o sistema responde com HTTP 400 e a mensagem "Preencha os campos obrigatórios: ...". O sistema mantém o que foi digitado e não grava nada. O fluxo volta ao passo 3.
- **5b. Idade inválida (não inteira, negativa ou acima de 130):** o sistema responde com HTTP 400 e explica o erro. Nada é gravado e o fluxo volta ao passo 3.

## 3. Diagrama de classes

```mermaid
classDiagram
    direction LR

    class Pessoa {
        +nome : str
        +idade : int
        +telefone : str
        +endereco : str
        +hobby : str
        +do_formulario(formulario) Pessoa$
    }

    class CadastroCSV {
        +caminho : Path
        +garantir_arquivo() None
        +listar() DataFrame
        +salvar(pessoa : Pessoa) None
    }

    class App {
        <<Flask app.py>>
        +index() HTML
        +salvar() redirect
    }

    App --> CadastroCSV : usa
    App ..> Pessoa : cria
    CadastroCSV ..> Pessoa : grava
```

- `App` associa-se a `CadastroCSV`: guarda uma instância por toda a vida da aplicação.
- `App` depende de `Pessoa`: cria uma por requisição.
- `CadastroCSV` depende de `Pessoa`: só a recebe como parâmetro para gravar.
- `do_formulario` é um método de classe (sublinhado na UML, `$` no Mermaid) que funciona como construtor com validação. As rotas de `App` são `GET /` (index) e `POST /salvar` (salvar).

## 4. Diagrama de sequência: salvar um cadastro

```mermaid
sequenceDiagram
    actor U as Usuário
    participant N as Navegador
    participant F as Flask (app.py)
    participant P as Pessoa
    participant C as CadastroCSV
    participant A as data/dados.csv

    U->>N: preenche e clica em Salvar
    N->>F: POST /salvar (nome, idade, telefone, endereço, hobby)
    F->>P: do_formulario(request.form)
    alt dados válidos
        P-->>F: pessoa
        F->>C: salvar(pessoa)
        C->>A: read_csv
        A-->>C: DataFrame existente
        C->>C: concat(existente, novo)
        C->>A: to_csv (todas as linhas)
        F-->>N: 302 redirect para /?salvo=NOME
        N->>F: GET /?salvo=NOME
        F->>C: listar()
        C-->>F: DataFrame
        F-->>N: página com confirmação e tabela
    else campo vazio ou idade inválida
        P-->>F: ValueError
        F-->>N: 400 com a mensagem e o formulário preenchido
    end
```
