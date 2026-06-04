# O que é POO

Programação Orientada a Objetos (POO) é um paradigma de programação que organiza o software em **objetos**, buscando representar entidades do mundo real dentro do código.

Ao invés de criar apenas funções e variáveis soltas, a POO agrupa dados e comportamentos relacionados em uma mesma estrutura chamada **classe**.

Um objeto possui:

- **Estado:** informações que descrevem o objeto.
- **Comportamento:** ações que o objeto pode executar.

Por exemplo, imagine uma pessoa.

## Estado

- nome
- idade
- altura

## Comportamento

- falar
- caminhar
- dormir

Na POO, tentamos modelar essas características utilizando classes e objetos.

## Benefícios da POO

- Organização do código.
- Reutilização através da herança.
- Facilidade de manutenção.
- Menor acoplamento entre componentes.
- Maior escalabilidade para projetos grandes.

---

# Classe e Objeto

Uma **classe** funciona como um molde ou projeto para a criação de objetos.

Ela define quais atributos e comportamentos os objetos terão.

```python
class Pessoa:
    pass
```

Nesse momento criamos apenas a definição da classe.

Para criar uma pessoa real dentro do programa precisamos instanciá-la:

```python
pessoa = Pessoa()
```

Agora `pessoa` é um objeto criado a partir da classe `Pessoa`.

## Analogia

Imagine uma fábrica de carros:

- A planta da fábrica é a classe.
- Cada carro produzido é um objeto.

```text
Classe -> Projeto
Objeto -> Instância do projeto
```

---

# Atributos

Atributos representam as características ou propriedades de um objeto.

São os dados que descrevem o estado daquele objeto.

```python
class Pessoa:

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
```

Criando uma instância:

```python
pessoa = Pessoa("Vitor", 25)
```

Acessando os atributos:

```python
print(pessoa.nome)
print(pessoa.idade)
```

Saída:

```text
Vitor
25
```

## O que acontece?

Quando criamos o objeto:

```python
Pessoa("Vitor", 25)
```

Python armazena esses valores dentro da instância.

Cada objeto possui seus próprios atributos.

```python
pessoa1 = Pessoa("João", 20)
pessoa2 = Pessoa("Maria", 30)
```

Mesmo sendo da mesma classe, cada objeto possui seu próprio estado.

---

# Métodos

Métodos são funções que pertencem a uma classe.

Eles definem os comportamentos que um objeto pode executar.

```python
class Pessoa:

    def falar(self):
        print("Olá")
```

Utilização:

```python
pessoa = Pessoa()

pessoa.falar()
```

Saída:

```text
Olá
```

## Diferença entre função e método

Função:

```python
def somar():
    pass
```

Método:

```python
class Calculadora:

    def somar(self):
        pass
```

Todo método é uma função associada a uma classe.

---

# O que é self

O parâmetro `self` representa a própria instância do objeto.

Ele permite que o objeto acesse seus atributos e métodos internos.

```python
class Pessoa:

    def falar(self):
        print(self)
```

```python
pessoa = Pessoa()

pessoa.falar()
```

Saída semelhante:

```text
<__main__.Pessoa object at 0x...>
```

O Python envia automaticamente o objeto atual para o primeiro parâmetro do método.

Por isso:

```python
pessoa.falar()
```

é equivalente a:

```python
Pessoa.falar(pessoa)
```

Na prática, o `self` é utilizado para acessar atributos:

```python
class Pessoa:

    def __init__(self, nome):
        self.nome = nome

    def apresentar(self):
        print(f"Meu nome é {self.nome}")
```

---

# Construtor (**init**)

O construtor é um método especial executado automaticamente quando um objeto é criado.

Sua principal função é inicializar atributos.

```python
class Pessoa:

    def __init__(self, nome):
        self.nome = nome
```

Quando fazemos:

```python
pessoa = Pessoa("João")
```

O Python executa automaticamente o método `__init__()`.

Após a execução:

```python
print(pessoa.nome)
```

Saída:

```text
João
```

## Por que usar construtores?

Sem construtor:

```python
pessoa = Pessoa()

pessoa.nome = "João"
```

Com construtor:

```python
pessoa = Pessoa("João")
```

O objeto já nasce em um estado válido.

---

# Pilar 1 - Abstração

Abstração consiste em esconder detalhes complexos e expor apenas o que é necessário para utilizar um objeto.

O objetivo é simplificar a utilização do sistema.

Imagine um carro.

Quando você gira a chave:

```text
Motor liga
Combustível é injetado
Sensores são acionados
Sistema elétrico é inicializado
```

Mas você não precisa conhecer todos esses detalhes.

Você apenas executa:

```text
Ligar carro
```

No código acontece o mesmo.

```python
class Carro:

    def ligar(self):
        print("Ligando carro")
```

Quem utiliza a classe não precisa saber como a lógica interna foi implementada.

## Benefícios

- Redução da complexidade.
- Código mais legível.
- Menor acoplamento.
- Facilidade de manutenção.

---

# Classes Abstratas

Uma classe abstrata define um contrato que deve ser seguido pelas classes filhas.

Ela não representa um objeto específico, mas uma ideia genérica.

```python
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def emitir_som(self):
        pass
```

Agora toda classe que herdar de `Animal` será obrigada a implementar `emitir_som()`.

```python
class Cachorro(Animal):

    def emitir_som(self):
        print("Au Au")
```

Isso garante padronização no sistema.

```python
class Gato(Animal):

    def emitir_som(self):
        print("Miau")
```

Ambos seguem o mesmo contrato.
