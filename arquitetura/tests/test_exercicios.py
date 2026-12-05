"""Testes dos exercícios de Pandas (aula 2) e de Flask (aula 3)."""
import pytest

from conftest import carregar

alunos = carregar("exercicios/pandas/alunos.py", "alunos")
produtos = carregar("exercicios/pandas/produtos.py", "produtos")
relatorios = carregar("exercicios/pandas/relatorios.py", "relatorios")
app_exercicios = carregar("exercicios/flask/app.py", "app_exercicios")


# ---------- Pandas ----------

def test_alunos():
    df = alunos.criar_df_alunos()
    assert list(alunos.alunos_acima_de(df)["nome"]) == ["Ana", "Carla", "Eva"]
    assert round(df["nota"].mean(), 1) == 82.4
    assert df["nota"].max() == 95.0
    assert df["nota"].min() == 61.5


def test_produtos():
    r = produtos.analisar()
    assert r["quantidade_produtos"] == 30
    assert r["soma_quantidades"] == 1067
    assert r["media_valor_venda"] == 159.4
    assert r["ordenados_desc"]["descricao"].iloc[0] == "Vestido praia"
    assert r["fornecedor_top"] == (9, "Havan", 5)


def test_acentos_lidos_corretamente():
    # produtos.csv está em cp850 e categorias.csv em cp1252: os dois precisam dar "Calças".
    df = relatorios.unir_bases()
    assert "Calças jeans" in set(df["descricao"])
    assert "Calças" in set(df["nome_categoria"])
    assert not df["descricao"].str.contains("‡").any()


def test_relatorios():
    r = relatorios.gerar_relatorios()
    assert len(r["relatorio1"]) == 30
    assert r["relatorio1"]["nome_fornecedor"].is_monotonic_increasing
    assert r["relatorio2"]["quantidade_produtos"].sum() == 30
    assert r["relatorio3"]["quantidade_produtos"].sum() == 30
    assert r["relatorio4"].notna().all().all()  # todo produto achou fornecedor, marca e categoria
    assert list(r["relatorio4"].columns) == [
        "nome_fornecedor", "nome_marca", "nome_categoria",
        "descricao", "quantidade", "valor_custo", "valor_venda",
    ]


# ---------- Flask ----------

@pytest.fixture
def cliente():
    app_exercicios.app.config["TESTING"] = True
    return app_exercicios.app.test_client()


def test_pagina_e_rotas_get(cliente):
    assert cliente.get("/").status_code == 200
    assert "data_hora_servidor" in cliente.get("/data").get_json()
    assert cliente.get("/mensagem").get_json()["mensagem"].startswith("Olá")


def test_saudacao_get_e_post(cliente):
    assert cliente.get("/saudacao?nome=Maria").get_json()["mensagem"] == "Olá, Maria! Seja bem-vindo."
    assert cliente.post("/saudacao", json={"nome": "João"}).get_json()["mensagem"] == "Olá, João! Seja bem-vindo."
    assert "Visitante" in cliente.post("/saudacao", json={}).get_json()["mensagem"]


@pytest.mark.parametrize("idade, trecho", [
    (15, "Ainda é jovem"),
    (30, "melhor fase"),
    (70, "Sabedoria"),
])
def test_verificar_idade(cliente, idade, trecho):
    assert trecho in cliente.post("/verificar_idade", json={"idade": idade}).get_json()["mensagem"]


def test_verificar_idade_invalida(cliente):
    resposta = cliente.post("/verificar_idade", json={"idade": "abc"})
    assert resposta.status_code == 400
