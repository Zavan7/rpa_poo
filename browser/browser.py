from playwright.sync_api import sync_playwright


class Browser:
    """
    Classe responsável por iniciar e gerenciar o navegador.

    Conceito de POO utilizado:
        Encapsulamento

    O encapsulamento consiste em esconder detalhes internos da
    implementação e expor apenas o que outras partes do sistema
    realmente precisam utilizar.

    Nesta classe, os atributos '__playwright' e '__browser'
    são privados, impedindo que outras classes manipulem
    diretamente a configuração do navegador.

    Dessa forma, as páginas do sistema precisam conhecer apenas:

        - page
        - close()

    sem se preocupar com como o Playwright foi iniciado ou
    como o navegador foi configurado.

    Benefícios:
        - Menor acoplamento.
        - Maior segurança.
        - Facilidade de manutenção.
        - Alterações internas não afetam outras classes.
    """

    def __init__(self):
        """
        Inicializa o Playwright, cria uma instância do navegador
        e disponibiliza uma página para interação.
        """

        self.__playwright = sync_playwright().start()

        self.__browser = (
            self.__playwright.chromium.launch(
                headless=False
            )
        )

        self.page = self.__browser.new_page()

    def close(self):
        """
        Finaliza a execução do navegador e encerra o Playwright.
        """

        self.__browser.close()
        self.__playwright.stop()