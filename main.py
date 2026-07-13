"""
Ponto de entrada do projeto: orquestra a leitura dos candidatos,
a automação do formulário e o registro de log de cada execução.
"""

import logging
import time

from src.config import criar_driver, CAMINHO_CSV, CAMINHO_FORMULARIO, CAMINHO_LOG
from src.leitor_dados import LeitorDados
from src.automacao_formulario import AutomacaoFormulario

def configurar_log() -> None:
    """Configura o logging para gravar tanto no arquivo quanto no terminal."""
    # Garante que a pasta logs/ existe antes de tentar escrever nela
    CAMINHO_LOG.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",  
        handlers=[
            logging.FileHandler(CAMINHO_LOG, encoding="utf-8"),
            logging.StreamHandler(), # também imprime no terminal
        ],
    )

def executar_candidaturas() -> None:
    """Executa o fluxo completo: lê os candidatos e envia uma candidatura para cada um."""
    logging.info("Iniciando execução do bot de candidatura.")

    leitor = LeitorDados(CAMINHO_CSV)
    candidatos = leitor.carregar_candidatos()
    logging.info(f"{len(candidatos)} candidato(s) carregado(s) do CSV.")

    driver = criar_driver()
    automacao = AutomacaoFormulario(driver, str(CAMINHO_FORMULARIO))

    total_sucesso = 0
    total_falha = 0

    try:
        for candidato in candidatos:
            nome = candidato["nome"]
            logging.info(f"Candidatando: {nome}...")

            sucesso = automacao.candidatar(candidato)

            if sucesso:
                logging.info(f"Candidatura de '{nome}' enviada com sucesso.")
                total_sucesso += 1
            else:
                logging.warning(f"Falha ao confirmar candidatura de '{nome}'.")
                total_falha += 1
            
            # Pequena pausa entre candidaturas, simulando um comportamento
            # mais natural e dando tempo de visualizar cada envio.
            time.sleep(2)

    finally:
        # O 'finally' garante que o navegador fecha mesmo se algo der errado no meio do loop.
        driver.quit()
    
    logging.info(
        f"Execução finalizada. Sucesso: {total_sucesso} | Falhas: {total_falha}"
    )

if __name__ == "__main__":
    configurar_log()
    executar_candidaturas()