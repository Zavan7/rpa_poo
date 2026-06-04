# Programação Orientada a Objetos (POO) em Python

## Guia Completo: Teoria, Exemplos e Projeto RPA

---

# Sumário

1. O que é POO
2. Classe e Objeto
3. Atributos
4. Métodos
5. Construtor (`__init__`)
6. Pilar 1 - Abstração
7. Pilar 2 - Encapsulamento
8. Pilar 3 - Herança
9. Pilar 4 - Polimorfismo
10. Associação
11. Agregação
12. Composição
13. Métodos Estáticos
14. Métodos de Classe
15. Properties
16. Classes Abstratas
17. Boas Práticas
18. Projeto RPA utilizando todos os pilares
19. Estrutura Profissional do Projeto
20. Próximos Passos

---

# O que é POO

Programação Orientada a Objetos é um paradigma que organiza o software em objetos.

Um objeto possui:

- Estado (atributos)
- Comportamento (métodos)

Exemplo do mundo real:

Pessoa

Atributos:

- nome
- idade

Comportamentos:

- falar
- andar
- dormir

---

# Classe e Objeto

Classe é o molde.

```python
class Pessoa:
    pass
```

Objeto é uma instância da classe.

```python
pessoa = Pessoa()
```

---

# Atributos

```python
class Pessoa:

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
```

```python
pessoa = Pessoa("Vitor", 25)

print(pessoa.nome)
print(pessoa.idade)
```

---

# Métodos

```python
class Pessoa:

    def falar(self):
        print("Olá")
```

```python
pessoa = Pessoa()
pessoa.falar()
```

---

# O que é self

O self representa a própria instância.

```python
class Pessoa:

    def falar(self):
        print(self)
```

```python
pessoa = Pessoa()
pessoa.falar()
```

Python envia automaticamente a referência do objeto.

---

# Construtor

```python
class Pessoa:

    def __init__(self, nome):
        self.nome = nome
```

Executado quando o objeto é criado.

```python
p = Pessoa("João")
```

---

# Pilar 1 - Abstração

Abstração significa esconder detalhes internos e expor apenas o necessário.

Exemplo:

```python
class Carro:

    def ligar(self):
        print("Ligando carro")
```

O usuário não precisa saber como o motor funciona.

---

# Classes Abstratas

```python
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def emitir_som(self):
        pass
```

```python
class Cachorro(Animal):

    def emitir_som(self):
        print("Au Au")
```

---

# Pilar 2 - Encapsulamento

Protege os dados internos.

## Público

```python
self.nome
```

## Protegido

```python
self._nome
```

## Privado

```python
self.__nome
```

---

## Exemplo

```python
class Conta:

    def __init__(self):
        self.__saldo = 0

    def depositar(self, valor):
        self.__saldo += valor

    def consultar_saldo(self):
        return self.__saldo
```

---

# Property

Forma moderna de encapsulamento.

```python
class Pessoa:

    def __init__(self):
        self._idade = 0

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):

        if valor < 0:
            raise ValueError("Inválido")

        self._idade = valor
```

---

# Pilar 3 - Herança

Permite reutilizar código.

```python
class Animal:

    def dormir(self):
        print("Dormindo")
```

```python
class Cachorro(Animal):

    def latir(self):
        print("Au Au")
```

---

## Herança com super()

```python
class Funcionario:

    def __init__(self, nome):
        self.nome = nome
```

```python
class Desenvolvedor(Funcionario):

    def __init__(self, nome, linguagem):

        super().__init__(nome)

        self.linguagem = linguagem
```

---

# Pilar 4 - Polimorfismo

Objetos diferentes respondem à mesma interface.

```python
class Cachorro:

    def emitir_som(self):
        print("Au Au")
```

```python
class Gato:

    def emitir_som(self):
        print("Miau")
```

```python
def fazer_barulho(animal):
    animal.emitir_som()
```

---

# Associação

Relacionamento simples.

```python
class Professor:
    pass

class Curso:

    def __init__(self, professor):
        self.professor = professor
```

---

# Agregação

Objetos independentes.

```python
class Aluno:
    pass

class Turma:

    def __init__(self):
        sel
```
