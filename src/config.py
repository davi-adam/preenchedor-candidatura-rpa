"""
Camada de configuração: centraliza as opções do navegador (Selenium)
e os caminhos usados no projeto, para não espalhar "número mágicos"
e strings soltas pelo código.
"""

from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Caminhos do projeto
# BASE_DIR aponta para a pasta raiz do projeto, não importa de onde o script seja executado.
BASE_DIR = Path(__file__).resolve().parent.parent

CAMINHO_CSV = BASE_DIR / "data" / "candidatos.csv"
CAMINHO_FORMULARIO = BASE_DIR / "formulario" / "formulario.html"
CAMINHO_LOG = BASE_DIR / "logs" / "execucao.log"

# Configurações do Selenium
MODO_HEADLESS = False # True = navegador roda invisível (bom para produção/servidor)
TEMPO_ESPERA_PADRAO = 10 # segundos que o Selenium espera um elemento aparecer
TEMPO_VISUALIZACAO = 0.8 # segundos de pausa entre cada ação, só para acompanhar visualmente

def criar_driver() -> webdriver.Chrome:
    """
    Cria e configura uma instância do navegador Chrome controlada pelo Selenium.

    Retorna:
        Uma instânica de webdriver.Chrome, já pronta para uso.
    """
    opcoes = Options()

    if MODO_HEADLESS:
        opcoes.add_argument("--headless=new")
    
    # Evita mensagens de log desnecessárias do Chrome no terminal
    opcoes.add_argument("--log-level=3")

    # Desativa a barra de "Chrome está sendo controlado por software de teste automatizado"
    opcoes.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome(options=opcoes)

    # Espera implícita: sempre que o Selenium procurar um elemento e não achar
    # de primeira, ele tenta de novo por até X segundos antes de desistir.
    driver.implicitly_wait(TEMPO_ESPERA_PADRAO)

    return driver

# Bloco de teste rápido: abre e fecha o navegador, só para confirmar que está tudo certo.
if __name__ == "__main__":
    driver = criar_driver()
    print("Navegador aberto com sucesso.")
    driver.quit()
    print("Navegador fechado com sucesso.")