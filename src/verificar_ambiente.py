"""Conferência local da etapa 1. Não instala nem altera arquivos."""
import sys
import os
from pathlib import Path
from importlib.metadata import version, PackageNotFoundError

def main():
    erros = []
    print("Python:", sys.version.split()[0])
    print("Executável:", sys.executable)
    if sys.version_info[:2] != (3, 12):
        erros.append("Use Python 3.12.")
    conda_prefix = os.environ.get("CONDA_PREFIX")
    conda_ativo = bool(conda_prefix and Path(conda_prefix).resolve() == Path(sys.prefix).resolve())
    isolado = sys.prefix != sys.base_prefix or conda_ativo
    print("Ambiente isolado:", isolado)
    if not isolado:
        erros.append("Ative venv ou conda e confira o executável.")
    for nome in ["jupyterlab", "ipykernel", "pandas", "numpy", "matplotlib"]:
        try:
            print(nome + ":", version(nome))
        except PackageNotFoundError:
            erros.append("Dependência ausente: " + nome)
    if erros:
        print("PENDÊNCIAS:")
        for erro in erros:
            print("-", erro)
        return 1
    print("OK: ambiente inicial conferido. Prossiga para o notebook.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
