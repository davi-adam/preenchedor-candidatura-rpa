"""
Camada de dados: responsável por ler os candidatos a partir de um arquivo CSV
e entregá-los em um formato fácil de usar pelo resto do sistema.
"""

import pandas as pd
from pathlib import Path

class LeitorDados:
    """Lê os dados dos candidatos a partir de um arquivo CSV."""

    def __init__(self, caminho_csv: str):
        # Path deixa o caminho mais seguro de manipular do que uma string comum
        self.caminho_csv = Path(caminho_csv)

    def carregar_candidatos(self) -> list[dict]:
        """
        Lê o CSV e retorna uma lista de dicionários,
        onde cada dicionário representa um candidato.

        Exemplo de retorno:
        [
            {"nome": "Ana Silva", "email": "ana.silva@email.com", ...},
            {"nome": "Bruno Costa", "email": "bruno.costa@email.com", ...},
        ]
        """
        if not self.caminho_csv.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho_csv}")
        
        df = pd.read_csv(self.caminho_csv)

        # to_dict("records") transforma cada linha da planilha em um dicionário
        candidatos = df.to_dict(orient="records")

        return candidatos
    
# Bloco de teste rápido: só roda se você executar este arquivo diretamente
# (python src/leitor_dados.py), não quando ele é importado por outro módulo.
if __name__ == "__main__":
    leitor = LeitorDados("data/candidatos.csv")
    candidatos = leitor.carregar_candidatos()

    for candidato in candidatos:
        print(candidato)