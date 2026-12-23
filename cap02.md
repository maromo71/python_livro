<div class="page-break"></div>

# Capítulo 2: Variáveis, Tipos de Dados e Operadores Básicos

## O que são variáveis?

Pense em uma **variável** como uma etiqueta colada em uma caixa na memória do computador. Quando você precisa guardar um dado — como o nome de um cliente, o saldo de uma conta ou a pontuação de um jogo —, você cria uma variável, dá um nome claro a ela e armazena o valor usando o sinal de atribuição (`=`).

<div class="callout callout-nota"><strong>Nota técnica:</strong> Em Python, o sinal <code>=</code> não significa "igualdade matemática", mas sim <strong>atribuição</strong> ("guarde o valor da direita dentro do nome da esquerda"). Para comparar se dois valores são iguais, usamos <code>==</code>.</div>

<p class="legenda"><strong>Listagem 2.1:</strong> Criando e exibindo variáveis em Python</p>

```python
nome = "Ana"
idade = 25
salario = 4250.50

print(nome)
print(idade)
print(salario)
```

Você também pode atualizar o valor de uma variável a qualquer momento. Basta atribuir um novo valor ao mesmo nome, e a etiqueta passa a apontar para o novo dado na memória.

## Principais tipos de dados em Python

Python é uma linguagem **dinamicamente tipada**: você não precisa declarar o tipo da variável antes de usá-la, pois o próprio interpretador identifica o tipo automaticamente no momento da atribuição. Ainda assim, conhecer os tipos fundamentais é essencial para evitar erros lógicos:

1. **`int` (inteiros):** números sem parte decimal, positivos, negativos ou zero. Em Python, inteiros têm precisão arbitrária (não sofrem *overflow* como em C ou Java).
   ```python
   quantidade = 10
   temperatura = -5
   populacao = 215_000_000  # Sublinhados facilitam a leitura de números grandes
   ```

2. **`float` (ponto flutuante):** números reais com casas decimais (usando ponto `.` em vez de vírgula).
   ```python
   pi = 3.14159
   preco = 49.90
   ```

3. **`str` (strings / textos):** sequências de caracteres delimitadas por aspas simples (`'...'`) ou duplas (`"..."`).
   ```python
   mensagem = "Olá, Python!"
   letra = 'A'
   ```

4. **`bool` (booleanos):** representam valores lógicos — apenas `True` (verdadeiro) ou `False` (falso), sempre com a primeira letra maiúscula.
   ```python
   ativo = True
   tem_desconto = False
   ```

5. **`None` (nulo):** representa a ausência intencional de valor, muito útil para inicializar variáveis cujo valor só será definido depois.
   ```python
   resultado = None
   ```

Para inspecionar o tipo de qualquer variável em tempo de execução, use a função embutida `type()`:

<p class="legenda"><strong>Listagem 2.2:</strong> Inspecionando tipos com <code>type()</code></p>

```python
idade = 25
mensagem = "Olá, Python!"
preco = 19.90
ativo = True

print(type(idade))     # <class 'int'>
print(type(mensagem))  # <class 'str'>
print(type(preco))     # <class 'float'>
print(type(ativo))     # <class 'bool'>
```

## Regras para nomes de variáveis

Escolher bons nomes torna o código autoexplicativo. Além das regras obrigatórias da sintaxe, a comunidade Python segue convenções claras:

- **Obrigatório:** deve começar com uma letra (`a-z`, `A-Z`) ou sublinhado (`_`), nunca com um número.
- **Obrigatório:** só pode conter letras, números e sublinhados (sem espaços, hífens ou caracteres especiais como `@`, `$`, `%`).
- **Sensibilidade a maiúsculas:** `idade`, `Idade` e `IDADE` são três variáveis completamente diferentes.
- **Palavras reservadas:** não use termos da própria linguagem (`if`, `for`, `while`, `class`, `def`, `True`, `None`, etc.).

<div class="callout callout-dica"><strong>Dica:</strong> A convenção oficial do Python (PEP 8) para nomes de variáveis e funções é o padrão <code>snake_case</code>: todas as letras minúsculas separadas por sublinhado, como <code>nome_completo</code>, <code>total_vendas</code> e <code>taxa_juros</code>.</div>

<p class="legenda"><strong>Listagem 2.3:</strong> Exemplos de nomes válidos seguindo <code>snake_case</code></p>

```python
usuario_ativo = "Carlos"
_total_interno = 100
nota_final_1 = 8.5
```

## Operadores Básicos

### 1. Operadores aritméticos

Os operadores aritméticos permitem realizar cálculos matemáticos diretamente no código:

| Operador | Operação        | Exemplo   | Resultado |
| :------- | :-------------- | :-------- | :-------- |
| `+`      | Adição          | `5 + 3`   | `8`       |
| `-`      | Subtração       | `5 - 3`   | `2`       |
| `*`      | Multiplicação   | `5 * 3`   | `15`      |
| `/`      | Divisão         | `5 / 2`   | `2.5`     |
| `//`     | Divisão inteira | `5 // 2`  | `2`       |
| `%`      | Módulo (resto)  | `5 % 2`   | `1`       |
| `**`     | Potenciação     | `2 ** 3`  | `8`       |

<div class="callout callout-atencao"><strong>Atenção:</strong> A divisão simples (<code>/</code>) <strong>sempre</strong> retorna um <code>float</code>, mesmo quando o resultado é exato (<code>10 / 2</code> resulta em <code>5.0</code>). Já a divisão inteira (<code>//</code>) descarta a parte decimal, e o operador módulo (<code>%</code>) é muito usado para descobrir se um número é par (<code>n % 2 == 0</code>).</div>

Lembre-se também da **precedência de operadores**: assim como na matemática, potenciação (`**`) é avaliada primeiro, seguida por multiplicação/divisão (`*`, `/`, `//`, `%`) e, por fim, adição/subtração (`+`, `-`). Use parênteses `()` sempre que quiser garantir ou deixar explícita a ordem dos cálculos.

### 2. Operadores de comparação

Comparam dois valores e **sempre retornam um booleano** (`True` ou `False`):

<p class="legenda"><strong>Listagem 2.4:</strong> Operadores de comparação</p>

```python
print(5 == 5)   # True  (igualdade)
print(5 != 3)   # True  (diferente)
print(10 > 3)   # True  (maior que)
print(10 < 3)   # False (menor que)
print(2 <= 2)   # True  (menor ou igual)
print(7 >= 10)  # False (maior ou igual)
```

### 3. Operadores lógicos

Combinam expressões booleanas para formar condições mais ricas:

- `and`: retorna `True` somente se **ambas** as condições forem verdadeiras.
- `or`: retorna `True` se **pelo menos uma** das condições for verdadeira.
- `not`: inverte o valor booleano (`not True` vira `False`).

<p class="legenda"><strong>Listagem 2.5:</strong> Combinando condições com operadores lógicos</p>

```python
idade = 18
possui_titulo = True

maior_de_idade = idade >= 18
pode_votar = maior_de_idade and possui_titulo
print(pode_votar)  # True
```

## Conversão entre tipos (type casting)

Muitas vezes recebemos um dado como texto (`str`) e precisamos usá-lo em cálculos (`int` ou `float`), ou vice-versa. Esse processo é chamado de **type casting** e utiliza funções com o mesmo nome dos tipos: `int()`, `float()`, `str()` e `bool()`.

<p class="legenda"><strong>Listagem 2.6:</strong> Convertendo tipos de dados</p>

```python
numero_texto = "42"
numero = int(numero_texto)      # converte string para inteiro: 42

altura = 1.75
altura_texto = str(altura)      # converte float para string: "1.75"

preco_texto = "19.90"
preco = float(preco_texto)      # converte string para float: 19.9
```

<div class="callout callout-erro"><strong>Erro comum:</strong> Tentar converter uma string com ponto decimal diretamente para inteiro, como <code>int("3.14")</code>, gera um <code>ValueError</code>. Se precisar da parte inteira de uma string decimal, converta primeiro para <code>float</code> e depois para <code>int</code>: <code>int(float("3.14"))</code>.</div>

### Desafio rápido do Capítulo 2

Crie um script `calculadora_imc.py` que defina duas variáveis (`peso` em kg e `altura` em metros), calcule o IMC usando a fórmula $\text{IMC} = \frac{\text{peso}}{\text{altura}^2}$ com o operador `**` e exiba o resultado na tela.

## Estudo de Caso Guiado: Fechamento de Caixa de uma Cafeteria

Uma cafeteria precisa de um script simples para calcular o resumo do fechamento de um pedido: quantidade de cafés vendidos, preço unitário, taxa de serviço de 10% e verificação booleana se o pedido dá direito a um brinde (pedidos acima de R\$ 50,00).

### Passo 1: Definindo as variáveis de entrada

Criamos variáveis com nomes claros em `snake_case` para armazenar os dados do pedido.

### Passo 2: Calculando subtotal, taxa e total

Usamos os operadores aritméticos (`*` e `+`) para obter o subtotal, a taxa de 10% (`0.10`) e o valor final.

### Passo 3: Verificando a regra do brinde com operadores relacionais

Usamos o operador `>` para gerar um valor booleano (`True` ou `False`) indicando se o cliente ganhou o brinde.

<p class="legenda"><strong>Listagem 2.7:</strong> Cálculo de fechamento de pedido na cafeteria (<code>fechamento_cafe.py</code>)</p>

```python
# fechamento_cafe.py
# Calcula o total de um pedido e verifica se há direito a brinde

nome_cliente = "Mariana"
quantidade_cafes = 4
preco_unitario = 12.50
taxa_servico = 0.10  # 10%

# Cálculos financeiros
subtotal = quantidade_cafes * preco_unitario
valor_taxa = subtotal * taxa_servico
total_pagar = subtotal + valor_taxa

# Regra de negócio: brinde para pedidos acima de R$ 50,00
ganha_brinde = total_pagar > 50.0

print("Cliente:", nome_cliente)
print("Subtotal: R$", subtotal)
print("Taxa de serviço (10%): R$", valor_taxa)
print("Total a pagar: R$", total_pagar)
print("Ganha brinde?", ganha_brinde)
```

### Passo 4: Saída esperada

```text
Cliente: Mariana
Subtotal: R$ 50.0
Taxa de serviço (10%): R$ 5.0
Total a pagar: R$ 55.0
Ganha brinde? True
```

## Exercícios Propostos

1. Crie um script `conversor_temperatura.py` que armazene uma temperatura em graus Celsius na variável `celsius = 25.0`, converta para Fahrenheit usando a fórmula `fahrenheit = celsius * 9 / 5 + 32` e exiba ambos os valores.
2. Escreva um programa `divisao_conta.py` que defina `valor_conta = 185.40` e `numero_pessoas = 4`. Calcule quanto cada pessoa deve pagar e também o resto da divisão inteira (`//` e `%`) caso o valor fosse dividido em reais inteiros.
3. Crie um script `elegibilidade_emprestimo.py` com as variáveis `idade = 22`, `renda_mensal = 3200.0` e `nome_limpo = True`. Crie uma variável booleana `aprovado` que seja `True` somente se a pessoa tiver 18 anos ou mais, renda maior ou igual a `2500.0` **e** nome limpo. Exiba o resultado.
4. Dada a string `valor_texto = "42.8"`, escreva um código que converta `valor_texto` para `float`, depois extraia apenas a parte inteira usando `int()` e exiba os tipos (`type()`) antes e depois das conversões.

**Próximo capítulo veremos:** **Entrada e Saída de Dados: Interagindo com o Usuário**. Vamos aprender a receber informações do usuário (com `input()`) e exibir mensagens formatadas de forma elegante!
