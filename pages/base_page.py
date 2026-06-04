from abc import ABC, abstractmethod


class BasePage(ABC):
    """
    Responsabilidade:
        Servir como classe base para todas as páginas do sistema.

    Conceitos de POO utilizados:
        - Abstração
        - Polimorfismo

    Abstração:
        Esta classe representa uma página genérica da aplicação.
        Ela define comportamentos que toda página deve possuir,
        mas não se preocupa com os detalhes específicos de cada uma.

        Por exemplo:
            - LoginPage
            - HomePage
            - ProductsPage

        Todas são páginas, porém cada uma possui sua própria forma
        de abrir e interagir com seus elementos.

    Polimorfismo:
        O método 'open()' é declarado como abstrato, obrigando
        todas as classes filhas a implementarem sua própria versão.

        Isso permite tratar diferentes páginas da mesma maneira:

            pagina.open()

        independentemente de qual página está sendo utilizada.

    Benefícios:
        - Padronização das páginas.
        - Reutilização de código.
        - Menor acoplamento.
        - Facilidade de manutenção e expansão.
    """

    def __init__(self, browser):
        """
        Recebe uma instância do navegador e disponibiliza
        a página para as classes filhas.
        """
        self.browser = browser
        self.page = browser.page

    @abstractmethod
    def open(self):
        """
        Método obrigatório para todas as páginas.

        Cada página deve implementar sua própria lógica
        de navegação.
        """
        pass