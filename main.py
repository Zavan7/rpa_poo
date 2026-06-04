from browser.browser import Browser
from pages.challenging_dom_page import (
    ChallengingDomPage
)
from models.table_data import TableData


def main():
    """
    Responsabilidade:
        Coordenar a execução da automação.

    Conceitos de POO utilizados:
        - Composição
        - Abstração

    Composição:
        O fluxo principal é construído através da combinação
        de objetos especializados.

        Browser:
            Responsável pelo gerenciamento do navegador.

        ChallengingDomPage:
            Responsável pelas interações com a página.

        TableData:
            Responsável pela manipulação dos dados coletados.

        Cada objeto possui uma responsabilidade específica e,
        juntos, compõem a solução completa.

    Abstração:
        O método main() não precisa conhecer detalhes internos
        do Playwright, dos seletores CSS ou da estrutura da tabela.

        Ele utiliza apenas as interfaces disponibilizadas pelas
        classes:

            page.open()
            page.get_title()
            page.get_header()
            page.get_table()
            tabela.total_rows()

        Isso torna o código mais legível e desacoplado.

    Benefícios:
        - Organização.
        - Separação de responsabilidades.
        - Facilidade de manutenção.
        - Reutilização de componentes.
    """

    browser = Browser()

    try:

        page = ChallengingDomPage(browser)

        page.open()

        titulo = page.get_title()
        cabecalho = page.get_header()

        tabela = TableData(
            page.get_table()
        )

        print(f"Título: {titulo}")
        print(f"Cabeçalho: {cabecalho}")

        print(
            f"Linhas: {tabela.total_rows()}"
        )

    finally:
        browser.close()


if __name__ == "__main__":
    main()