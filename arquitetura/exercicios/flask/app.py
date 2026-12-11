"""Exercícios da aula 3 (Flask), reunidos num app só.

Rotas:
  /                  página com os exercícios
  /data              data e hora do servidor em JSON (slide 21)
  /mensagem          mensagem fixa em JSON (slides 28 e 29)
  /saudacao  GET     "Olá, NOME!" com o nome na URL (slides 36 e 37)
  /saudacao  POST    a mesma saudação, com o nome no corpo em JSON (slides 40 e 41)
  /verificar_idade   POST com a idade em JSON (slides 43 a 45)

O "Juntando tudo" (slides 48 a 52) virou o projeto final, em projeto_final/.
"""
import os
from datetime import datetime

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/data")
def data_atual():
    return jsonify(data_hora_servidor=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


@app.route("/mensagem")
def mensagem():
    return jsonify(mensagem="Olá, essa é a resposta do servidor Flask!")


@app.route("/saudacao", methods=["GET", "POST"])
def saudacao():
    if request.method == "POST":
        nome = (request.get_json(silent=True) or {}).get("nome", "")
    else:
        nome = request.args.get("nome", "")
    nome = nome.strip() or "Visitante"
    return jsonify(mensagem=f"Olá, {nome}! Seja bem-vindo.")


@app.route("/verificar_idade", methods=["POST"])
def verificar_idade():
    dados = request.get_json(silent=True) or {}
    try:
        idade = int(dados.get("idade", ""))
    except (TypeError, ValueError):
        return jsonify(mensagem="Idade inválida. Insira um número."), 400

    if idade < 18:
        msg = f"Você tem {idade} anos. Ainda é jovem!"
    elif idade < 60:
        msg = f"Você tem {idade} anos. Está na melhor fase da vida!"
    else:
        msg = f"Você tem {idade} anos. Sabedoria acumulada ao longo dos anos!"
    return jsonify(mensagem=msg)


if __name__ == "__main__":
    # No macOS a porta 5000 costuma estar ocupada pelo AirPlay: use PORTA=5001.
    app.run(debug=True, port=int(os.environ.get("PORTA", 5000)))
