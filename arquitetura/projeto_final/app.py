"""Sistema de Cadastro Simples com Flask + CSV (trabalho final).

O navegador envia o formulário para o Flask, a classe Pessoa valida os dados e
a classe CadastroCSV usa o Pandas para acrescentar o registro em data/dados.csv.
O arquivo é criado assim que a aplicação sobe, caso ainda não exista.
"""
import os
from dataclasses import asdict, dataclass
from pathlib import Path

import pandas as pd
from flask import Flask, redirect, render_template, request, url_for

ARQUIVO_CSV = Path(__file__).parent / "data" / "dados.csv"

COLUNAS = ["nome", "idade", "telefone", "endereco", "hobby"]
ROTULOS = {
    "nome": "Nome",
    "idade": "Idade",
    "telefone": "Telefone",
    "endereco": "Endereço",
    "hobby": "Hobby",
}


# ---------- Domínio: os dados de um cadastro e a validação ----------

@dataclass
class Pessoa:
    nome: str
    idade: int
    telefone: str
    endereco: str
    hobby: str

    @classmethod
    def do_formulario(cls, formulario) -> "Pessoa":
        """Monta a pessoa a partir do formulário. Levanta ValueError se algo estiver errado."""
        valores = {campo: (formulario.get(campo) or "").strip() for campo in COLUNAS}

        vazios = [ROTULOS[campo] for campo, valor in valores.items() if not valor]
        if vazios:
            raise ValueError("Preencha os campos obrigatórios: " + ", ".join(vazios) + ".")

        try:
            idade = int(valores["idade"])
        except ValueError:
            raise ValueError("A idade precisa ser um número inteiro.") from None
        if not 0 <= idade <= 130:
            raise ValueError("A idade precisa estar entre 0 e 130.")

        valores["idade"] = idade
        return cls(**valores)


# ---------- Persistência: o CSV manipulado com Pandas ----------

class CadastroCSV:
    """Guarda as pessoas num arquivo CSV, sem apagar os registros anteriores."""

    def __init__(self, caminho):
        self.caminho = Path(caminho)

    def garantir_arquivo(self) -> None:
        """Cria a pasta e o CSV só com o cabeçalho, caso ainda não existam."""
        if not self.caminho.exists():
            self.caminho.parent.mkdir(parents=True, exist_ok=True)
            pd.DataFrame(columns=COLUNAS).to_csv(self.caminho, index=False)

    def listar(self) -> pd.DataFrame:
        self.garantir_arquivo()
        # Telefone é texto: assim o zero à esquerda não se perde.
        return pd.read_csv(self.caminho, dtype={"telefone": str})

    def salvar(self, pessoa: Pessoa) -> None:
        existentes = self.listar()
        novo = pd.DataFrame([asdict(pessoa)], columns=COLUNAS)
        todos = novo if existentes.empty else pd.concat([existentes, novo], ignore_index=True)
        todos.to_csv(self.caminho, index=False)


# ---------- Aplicação Flask: as rotas ----------

def criar_app(caminho_csv=ARQUIVO_CSV) -> Flask:
    app = Flask(__name__)
    cadastro = CadastroCSV(caminho_csv)
    cadastro.garantir_arquivo()  # cria data/dados.csv na subida, se não existir

    def pagina(status=200, **contexto):
        pessoas = cadastro.listar().to_dict("records")
        html = render_template(
            "index.html", pessoas=pessoas, colunas=COLUNAS, rotulos=ROTULOS, **contexto
        )
        return html, status

    @app.get("/")
    def index():
        return pagina(salvo=request.args.get("salvo"))

    @app.post("/salvar")
    def salvar():
        try:
            pessoa = Pessoa.do_formulario(request.form)
        except ValueError as erro:
            return pagina(400, erro=str(erro), formulario=request.form)
        cadastro.salvar(pessoa)
        # Redireciona depois do POST para o F5 não duplicar o cadastro.
        return redirect(url_for("index", salvo=pessoa.nome))

    return app


app = criar_app()

if __name__ == "__main__":
    # No macOS a porta 5000 costuma estar ocupada pelo AirPlay: use PORTA=5001.
    app.run(debug=True, port=int(os.environ.get("PORTA", 5000)))
