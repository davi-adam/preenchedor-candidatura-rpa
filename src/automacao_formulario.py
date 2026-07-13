"""
Camada de automação: usa o Selenium para abrir o formulário de candidatura,
preencher os campos com os dados de um candidato e confirmar o envio.
"""

import time
from src.config import TEMPO_VISUALIZACAO
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class AutomacaoFormulario:
    """Preenche e envia o formulário de candidatura para um candidato."""

    def __init__(self, driver, caminho_formulario: str):
        self.driver = driver
        self.caminho_formulario = caminho_formulario

    def abrir_formulario(self) -> None:
        """Abre o arquivo HTML do formulário no navegador."""
        # file:// é o protocolo usado para abrir arquivos locais no navegador
        url_local = f"file://{self.caminho_formulario}"
        self.driver.get(url_local)
    
    def preencher_campo(self, id_campo: str, valor) -> None:
        """
        Localiza um campo do formulário pelo id e digita o valor nele.
        """
        campo = self.driver.find_element(By.ID, id_campo)
        campo.clear
        campo.send_keys(str(valor))
        time.sleep(TEMPO_VISUALIZACAO) # pausa após preencher, antes de ir para o próximo campo

    def preencher_candidato(self, candidato: dict) -> None:
        """
        Preenche todos os campos do formulário com os dados de um candidato.

        Parâmetros:
            candidato: dicionário com as chaves nome, email, telefone,
                       cargo_desejado, anos_experiencia e linkedin.
        """
        self.preencher_campo("nome", candidato["nome"])
        self.preencher_campo("email", candidato["email"])
        self.preencher_campo("telefone", candidato["telefone"])
        self.preencher_campo("cargo", candidato["cargo_desejado"])
        self.preencher_campo("experiencia", candidato["anos_experiencia"])

        # LinkedIn não é obrigatório no CSV, então tratamos o caso de estar vazio
        linkedin = candidato.get("linkedin", "")
        if linkedin and str(linkedin) != "nan":
            self.preencher_campo("linkedin", linkedin)
        
    def enviar_formulario(self) -> None:
        """Clica no botão de envio do formulário."""
        time.sleep(TEMPO_VISUALIZACAO) # pausa antes de clicar, para dar tempo de ver o formulário preenchido
        botao_enviar = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        botao_enviar.click()

    def confirmar_envio(self, tempo_espera: int = 10) -> bool:
        """
        Espera a mensagem de sucesso aparecer na tela, confirmando
        que o formulário foi enviado corretamente.

        Retorna:
            True se a mensagem de sucesso apareceu, False caso contrário
        """
        try:
            WebDriverWait(self.driver, tempo_espera).until(
                EC.visibility_of_element_located((By.ID, "mensagem-sucesso"))
            )
            return True
        except TimeoutException:
            return False
        
    def candidatar(self, candidato: dict) -> bool:
        """
        Executa o fluxo completo de candidatura para um candidato:
        abre o formulário, preenche, envia e confirma.
        
        Retorna:
            True se a candidatura foi enviada com sucesso, False caso contrário.
        """
        self.abrir_formulario()
        self.preencher_candidato(candidato)
        self.enviar_formulario()
        return self.confirmar_envio()