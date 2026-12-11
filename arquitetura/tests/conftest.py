"""Carrega os módulos das pastas do projeto sem transformá-las em pacotes.

projeto_final/app.py e exercicios/flask/app.py têm o mesmo nome de arquivo,
então cada um é carregado com um nome próprio.
"""
import importlib.util
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(caminho_relativo: str, nome: str):
    caminho = RAIZ / caminho_relativo
    pasta = str(caminho.parent)
    if pasta not in sys.path:
        sys.path.insert(0, pasta)
    spec = importlib.util.spec_from_file_location(nome, caminho)
    modulo = importlib.util.module_from_spec(spec)
    # O Flask acha a pasta templates/ a partir do módulo registrado.
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo
