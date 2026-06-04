from pages.base_page import BasePage


class ChallengingDomPage(BasePage):
    """
    Responsabilidade:
        Representar a página "Challenging DOM" e fornecer métodos
        para interação e extração de dados.

    Conceitos de POO utilizados:
        - Herança
        - Polimorfismo
        - Abstração

    Herança:
        Esta classe herda de BasePage, reutilizando atributos e
        comportamentos comuns a todas as páginas do sistema.

        Graças à herança, não precisamos recriar a lógica de acesso
        ao navegador e à página.

    Polimorfismo:
        O método 'open()' implementa o contrato definido pela
        classe BasePage.

        Cada página do sistema pode possuir sua própria implementação
        de 'open()', mas todas respondem ao mesmo método.

    Abstração:
        Esta classe abstrai os detalhes da página web.

        Em vez de outras partes do sistema precisarem conhecer
        seletores CSS, tabelas e elementos HTML, elas utilizam
        métodos mais intuitivos como:

            get_title()
            get_header()
            get_table()

        Dessa forma, a complexidade da página fica centralizada
        nesta classe.

    Benefícios:
        - Reutilização de código.
        - Baixo acoplamento.
        - Maior organização.
        - Facilidade de manutenção.
    """

    URL = (
        "https://the-internet.herokuapp.com/challenging_dom"
    )

    def open(self):
        """
        Implementa o contrato definido pela BasePage.

        Navega até a página Challenging DOM.
        """
        self.page.goto(self.URL)

    def get_title(self):
        """
        Retorna o título da página.
        """
        return self.page.title()

    def get_header(self):
        """
        Retorna o texto do cabeçalho principal.
        """
        return self.page.locator(
            ".example h3"
        ).text_content()

    def get_table(self):
        """
        Extrai todas as linhas da tabela e retorna
        uma lista contendo seus dados.
        """

        linhas = []

        rows = self.page.locator(
            "table tbody tr"
        ).all()

        for row in rows:

            cols = row.locator(
                "td"
            ).all_text_contents()

            linhas.append(cols)

        return linhas