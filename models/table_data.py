class TableData:
    """
    Responsabilidade:
        Representar os dados coletados de uma tabela.

    Conceito de POO utilizado:
        Abstração

    A abstração consiste em representar apenas as informações
    relevantes para o problema que estamos resolvendo.

    Esta classe abstrai os dados da tabela em um único objeto,
    evitando que outras partes do sistema precisem manipular
    diretamente listas e estruturas complexas.

    Em vez de perguntar:

        len(rows)

    o sistema pode perguntar:

        tabela.total_rows()

    Dessa forma, a regra de negócio fica mais clara e legível.

    Benefícios:
        - Código mais organizado.
        - Maior legibilidade.
        - Reutilização de regras relacionadas à tabela.
        - Facilidade para futuras evoluções.
    """

    def __init__(self, rows):
        """
        Recebe as linhas extraídas da tabela e as armazena
        para processamento posterior.
        """
        self.rows = rows

    def total_rows(self):
        """
        Retorna a quantidade total de linhas da tabela.
        """
        return len(self.rows)