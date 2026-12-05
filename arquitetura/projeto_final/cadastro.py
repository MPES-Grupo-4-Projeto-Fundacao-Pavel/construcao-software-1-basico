"""Domínio e persistência do cadastro.

Pessoa: os dados de um cadastro e a validação do formulário.
CadastroCSV: grava e lê as pessoas num CSV usando Pandas.
"""
from dataclasses import asdict, dataclass
from pathlib import Path

import pandas as pd

COLUNAS = ["nome", "idade", "telefone", "endereco", "hobby"]
ROTULOS = {
    "nome": "Nome",
    "idade": "Idade",
    "telefone": "Telefone",
    "endereco": "Endereço",
    "hobby": "Hobby",
}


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
