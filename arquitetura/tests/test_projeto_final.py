"""Testes do trabalho final, um por requisito do enunciado (slides 54 e 55)."""
import pandas as pd
import pytest

from conftest import carregar

app_final = carregar("projeto_final/app.py", "app_final")

PESSOA = {
    "nome": "Maria Silva",
    "idade": "30",
    "telefone": "081999990000",
    "endereco": "Rua da Aurora, 100, Recife",
    "hobby": "Leitura",
}


@pytest.fixture
def csv(tmp_path):
    return tmp_path / "data" / "dados.csv"


@pytest.fixture
def cliente(csv):
    app = app_final.criar_app(csv)
    app.config["TESTING"] = True
    return app.test_client()


def test_cria_csv_automaticamente(csv):
    # O arquivo nasce quando a aplicação sobe, antes de qualquer acesso à página.
    assert not csv.exists()
    app_final.criar_app(csv)
    assert csv.exists()
    assert list(pd.read_csv(csv).columns) == ["nome", "idade", "telefone", "endereco", "hobby"]


def test_formulario_tem_os_cinco_campos_obrigatorios(cliente):
    html = cliente.get("/").get_data(as_text=True)
    for campo in ["nome", "idade", "telefone", "endereco", "hobby"]:
        assert f'name="{campo}" ' in html
    assert html.count("required") == 5
    assert "Salvar" in html


def test_salva_cadastro_no_csv_e_confirma(cliente, csv):
    resposta = cliente.post("/salvar", data=PESSOA, follow_redirects=True)
    assert resposta.status_code == 200
    assert "salvo com sucesso" in resposta.get_data(as_text=True)

    df = pd.read_csv(csv, dtype={"telefone": str})
    assert len(df) == 1
    registro = df.iloc[0]
    assert registro["nome"] == "Maria Silva"
    assert registro["idade"] == 30
    assert registro["telefone"] == "081999990000"  # zero à esquerda preservado
    assert registro["endereco"] == "Rua da Aurora, 100, Recife"  # vírgula no texto
    assert registro["hobby"] == "Leitura"


def test_nao_sobrescreve_registros_anteriores(cliente, csv):
    cliente.post("/salvar", data=PESSOA)
    cliente.post("/salvar", data={**PESSOA, "nome": "João Souza", "idade": "25"})
    cliente.post("/salvar", data={**PESSOA, "nome": "Ana Lima", "idade": "41"})

    df = pd.read_csv(csv)
    assert list(df["nome"]) == ["Maria Silva", "João Souza", "Ana Lima"]


def test_lista_os_cadastros_na_pagina(cliente):
    cliente.post("/salvar", data=PESSOA)
    html = cliente.get("/").get_data(as_text=True)
    assert "Pessoas cadastradas (1)" in html
    assert "Rua da Aurora, 100, Recife" in html


@pytest.mark.parametrize("campo", ["nome", "idade", "telefone", "endereco", "hobby"])
def test_recusa_campo_vazio(cliente, csv, campo):
    resposta = cliente.post("/salvar", data={**PESSOA, campo: "   "})
    assert resposta.status_code == 400
    assert "Preencha os campos obrigatórios" in resposta.get_data(as_text=True)
    assert pd.read_csv(csv).empty


@pytest.mark.parametrize("idade", ["abc", "-1", "200", "3.5"])
def test_recusa_idade_invalida(cliente, csv, idade):
    resposta = cliente.post("/salvar", data={**PESSOA, "idade": idade})
    assert resposta.status_code == 400
    assert pd.read_csv(csv).empty


def test_erro_mantem_o_que_foi_digitado(cliente):
    resposta = cliente.post("/salvar", data={**PESSOA, "hobby": ""})
    assert 'value="Maria Silva"' in resposta.get_data(as_text=True)
