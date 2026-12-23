<div class="page-break"></div>

# Capítulo 12: Programação Orientada a Objetos (POO) em Python – Classes, Objetos, Herança e Encapsulamento

Até agora, organizamos nossos programas em torno de **funções** que manipulam dados soltos (listas, dicionários). Quando um sistema cresce — como um e-commerce com usuários, pedidos, carrinhos e pagamentos —, manter dados e funções separados fica difícil. A **Programação Orientada a Objetos (POO)** resolve isso unindo **dados (atributos)** e **comportamentos (métodos)** dentro de unidades chamadas **objetos**.

## Por que usar POO?

- **Organização natural:** modela entidades do mundo real diretamente no código (`Cliente`, `Produto`, `ContaBancaria`).
- **Reutilização:** você escreve um molde (classe) uma vez e cria quantas instâncias (objetos) precisar.
- **Manutenção centralizada:** regras de negócio ficam protegidas dentro da própria classe.
- **Escalabilidade:** é a base de grandes frameworks Python, como Django, SQLAlchemy e FastAPI.

## Classe e Objeto – A base da POO

- **Classe:** é a "planta baixa" ou o "molde" que define quais atributos e métodos um objeto terá.
- **Objeto:** é uma **instância** concreta construída a partir da classe.

<p class="legenda"><strong>Listagem 12.1:</strong> Definindo uma classe <code>Cachorro</code> e criando objetos</p>

```python
class Cachorro:
    def __init__(self, nome, raca):
        self.nome = nome
        self.raca = raca

    def latir(self):
        print(f"{self.nome} diz: Au au!")

# Criando objetos (instâncias)
rex = Cachorro("Rex", "Pastor Alemão")
luna = Cachorro("Luna", "Bulldog")

rex.latir()   # Rex diz: Au au!
luna.latir()  # Luna diz: Au au!
```

<div class="callout callout-nota"><strong>Nota técnica:</strong> O método <code>__init__</code> é o <strong>construtor</strong> da classe, executado automaticamente quando você cria um objeto. Já o parâmetro <code>self</code> representa a própria instância que está sendo criada ou manipulada naquele momento.</div>

## Atributos e Métodos

- **Atributos:** características armazenadas no objeto (`self.nome`, `self.raca`).
- **Métodos:** ações que o objeto sabe executar (funções definidas dentro da classe).

```python
def info(self):
    return f"{self.nome} é um {self.raca}."
```

## Encapsulamento – Controlando o acesso

Em sistemas reais, não queremos que qualquer parte do código altere o saldo de uma conta bancária diretamente para `-1000`. O **encapsulamento** protege os dados internos usando convenções de visibilidade:

- `_atributo`: indica que o atributo é **protegido** (uso interno da classe/subclasses).
- `__atributo`: ativa o *name mangling* (torna o acesso externo mais difícil, simulando um atributo **privado**).

<p class="legenda"><strong>Listagem 12.2:</strong> Protegendo o saldo com encapsulamento</p>

```python
class ContaBancaria:
    def __init__(self, saldo_inicial):
        self.__saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor

    def get_saldo(self):
        return self.__saldo

conta = ContaBancaria(100)
conta.depositar(50)
print(conta.get_saldo())  # 150
```

## Herança – Reaproveitando código

A **herança** permite criar uma classe filha que herda atributos e métodos de uma classe pai, evitando duplicação de código:

<p class="legenda"><strong>Listagem 12.3:</strong> Herança entre <code>Animal</code>, <code>Gato</code> e <code>Cachorro</code></p>

```python
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def fazer_som(self):
        pass

class Gato(Animal):
    def fazer_som(self):
        return "Miau!"

class Cachorro(Animal):
    def fazer_som(self):
        return "Au au!"

gato = Gato("Mingau")
cachorro = Cachorro("Rex")
print(gato.fazer_som())      # Miau!
print(cachorro.fazer_som())  # Au au!
```

## Polimorfismo – Uma interface, múltiplas formas

**Polimorfismo** significa que objetos de classes diferentes podem responder à mesma chamada de método, cada um à sua maneira:

```python
def ouvir_animal(animal):
    print(f"{animal.nome} faz: {animal.fazer_som()}")

ouvir_animal(gato)      # Mingau faz: Miau!
ouvir_animal(cachorro)  # Rex faz: Au au!
```

## Métodos especiais (métodos "mágicos")

Métodos cercados por dois sublinhados (`__dunder__`) permitem integrar suas classes aos recursos nativos do Python, como `print()`, `len()` e `==`:

<p class="legenda"><strong>Listagem 12.4:</strong> Personalizando <code>print()</code> com <code>__str__</code></p>

```python
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def __str__(self):
        return f"{self.nome}, {self.idade} anos"

p = Pessoa("Clara", 28)
print(p)  # Clara, 28 anos
```

## Exemplo completo: Sistema de Biblioteca

<p class="legenda"><strong>Listagem 12.5:</strong> Classe <code>Livro</code> com controle de empréstimo</p>

```python
class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return True
        return False

    def devolver(self):
        self.disponivel = True

    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"'{self.titulo}' por {self.autor} ({status})"

livro1 = Livro("1984", "George Orwell")
print(livro1)
livro1.emprestar()
print(livro1)
```

## Boas práticas em POO

1. **Uma classe, uma responsabilidade:** evite classes gigantes que fazem tudo.
2. **Use `PascalCase` para nomes de classes** (`ContaBancaria`, `PedidoCliente`).
3. **Prefira composição à herança** quando a relação for "tem um" (`Carro` tem um `Motor`), e use herança apenas quando for "é um" (`Cachorro` é um `Animal`).

### Desafio rápido do Capítulo 12

Crie uma classe `Produto` com `nome`, `preco` e `estoque`. Adicione um método `vender(quantidade)` que só reduza o estoque se houver unidades suficientes, retornando `True` ou `False`.

## Estudo de Caso Guiado: Sistema de Carrinho de Compras Orientado a Objetos

Em um e-commerce, um carrinho de compras precisa gerenciar itens adicionados, calcular o subtotal e aplicar regras de negócio de forma encapsulada. Vamos modelar esse cenário com duas classes: `ItemCarrinho` e `CarrinhoCompras`.

- **Passo 1:** Criar a classe `ItemCarrinho` com `nome`, `preco` e `quantidade`, além do método `subtotal()`.
- **Passo 2:** Criar a classe `CarrinhoCompras` que armazena uma lista privada `_itens` e oferece métodos `adicionar_item()`, `total()` e `__str__()`.

<p class="legenda"><strong>Listagem 12.6:</strong> Modelagem de carrinho de compras com POO</p>

```python
class ItemCarrinho:
    def __init__(self, nome, preco, quantidade=1):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def subtotal(self):
        return self.preco * self.quantidade

    def __str__(self):
        return f"{self.quantidade}x {self.nome} (R$ {self.subtotal():.2f})"


class CarrinhoCompras:
    def __init__(self):
        self._itens = []

    def adicionar_item(self, item):
        self._itens.append(item)

    def total(self):
        return sum(item.subtotal() for item in self._itens)

    def __str__(self):
        if not self._itens:
            return "Carrinho vazio."
        linhas = [str(item) for item in self._itens]
        linhas.append(f"Total: R$ {self.total():.2f}")
        return "\n".join(linhas)


# Testando o carrinho
carrinho = CarrinhoCompras()
carrinho.adicionar_item(ItemCarrinho("Livro Python", 89.90, 1))
carrinho.adicionar_item(ItemCarrinho("Caneca Dev", 35.00, 2))
print(carrinho)
```

Saída esperada:

```text
1x Livro Python (R$ 89.90)
2x Caneca Dev (R$ 70.00)
Total: R$ 159.90
```

## Exercícios Propostos

1. Crie uma classe `Retangulo` com os atributos `largura` e `altura` e os métodos `area()` e `perimetro()`.
2. Implemente uma classe `Termometro` com um atributo privado `_celsius`, um método `definir_temperatura(valor)` que impeça valores abaixo do zero absoluto (-273.15 °C) e um método `em_fahrenheit()`.
3. Crie uma classe base `Funcionario` com `nome` e `salario`, e uma subclasse `Gerente` que herde de `Funcionario` e adicione o atributo `bonus` e um método `salario_total()`.
4. Sobrescreva o método `__str__` na classe `Funcionario` e na classe `Gerente` para que `print(objeto)` exiba os dados formatados de forma clara.

**Próximo capítulo veremos:** **Manipulação de Dados com Pandas – Análise, Filtragem e Transformação de Dados em DataFrames**.
