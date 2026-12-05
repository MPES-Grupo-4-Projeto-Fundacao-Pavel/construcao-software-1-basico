"""Sistema de Cadastro Simples com Flask + CSV (trabalho final).

O navegador envia o formulário para o Flask, o Flask valida os dados e o
CadastroCSV usa o Pandas para acrescentar o registro em data/dados.csv.
"""
import os
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from cadastro import COLUNAS, ROTULOS, CadastroCSV, Pessoa

ARQUIVO_CSV = Path(__file__).parent / "data" / "dados.csv"


def criar_app(caminho_csv=ARQUIVO_CSV) -> Flask:
    app = Flask(__name__)
    cadastro = CadastroCSV(caminho_csv)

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
