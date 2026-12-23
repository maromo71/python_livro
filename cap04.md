<div class="page-break"></div>

# Capítulo 4: Estruturas Condicionais – Tomando Decisões com `if`, `elif` e `else`

Até agora, nossos programas seguiam um caminho único e previsível: executavam instrução por instrução, do início ao fim. Mas softwares reais precisam **tomar decisões**: liberar acesso apenas se a senha estiver correta, aplicar desconto se o valor da compra superar um limite ou alertar o usuário quando um campo estiver vazio. É exatamente isso que as **estruturas condicionais** permitem fazer.

## A instrução `if`

A palavra-chave `if` (em português, "se") avalia uma expressão booleana e executa um bloco de código **somente se essa condição for verdadeira** (`True`).

<p class="legenda"><strong>Listagem 4.1:</strong> Estrutura básica do <code>if</code></p>

```python
idade = 16
if idade < 18:
    print("Você é menor de idade.")
```

Repare nos dois pontos (`:`) ao final da linha do `if` e no recuo (indentação) da linha seguinte. Em Python, não existem chaves `{}` para delimitar blocos: **a indentação de 4 espaços define exatamente o que pertence ao `if`**.

<div class="callout callout-atencao"><strong>Atenção:</strong> Esquecer os dois pontos (<code>:</code>) após a condição ou errar a indentação do bloco gera um <code>SyntaxError</code> ou <code>IndentationError</code>.</div>

## A instrução `else`

Muitas vezes, queremos definir um plano B para quando a condição do `if` for falsa (`False`). Para isso usamos o `else` ("senão"):

<p class="legenda"><strong>Listagem 4.2:</strong> Decisão binária com <code>if</code> e <code>else</code></p>

```python
idade = 20
if idade < 18:
    print("Você é menor de idade.")
else:
    print("Você é maior de idade.")
```

Saída:

```text
Você é maior de idade.
```

Observe que apenas **um** dos dois blocos será executado — nunca ambos.

## A instrução `elif`

Quando há **três ou mais caminhos possíveis**, encadeamos condições com `elif` (abreviação de *else if*, "senão se"):

<p class="legenda"><strong>Listagem 4.3:</strong> Múltiplas condições com <code>if</code>, <code>elif</code> e <code>else</code></p>

```python
nota = 85

if nota >= 90:
    print("Conceito A - Excelente!")
elif nota >= 80:
    print("Conceito B - Muito bom!")
elif nota >= 70:
    print("Conceito C - Aprovado.")
else:
    print("Conceito D - Precisa reforçar.")
```

Saída:

```text
Conceito B - Muito bom!
```

<div class="callout callout-nota"><strong>Nota técnica:</strong> O Python avalia as condições <strong>de cima para baixo, em ordem</strong>. Assim que encontra a primeira condição verdadeira, executa o bloco correspondente e <strong>ignora todas as seguintes</strong>. Por isso, a ordem dos testes importa!</div>

## Condições compostas com operadores lógicos

Na prática, raramente tomamos decisões baseadas em um único critério. Você pode combinar múltiplas expressões usando `and`, `or` e `not`:

<p class="legenda"><strong>Listagem 4.4:</strong> Condições compostas com operadores lógicos</p>

```python
idade = 17
tem_autorizacao = True

if idade >= 18:
    print("Pode entrar.")
elif idade < 18 and tem_autorizacao:
    print("Pode entrar com autorização dos pais.")
else:
    print("Entrada proibida.")
```

Saída:

```text
Pode entrar com autorização dos pais.
```

Também é possível usar **operadores encadeados**, um recurso elegante do Python: em vez de escrever `nota >= 7 and nota <= 10`, você pode escrever diretamente `7 <= nota <= 10`.

## Valores que são "falsos" em condições

Em Python, todo valor tem uma interpretação booleana implícita (*truthiness*). Além de `False`, os seguintes valores são considerados **falsy** (avaliados como falsos dentro de um `if`):

- `False` e `None`
- `0` e `0.0` (zero de qualquer tipo numérico)
- Strings vazias: `""`
- Coleções vazias: `[]` (lista), `()` (tupla), `{}` (dicionário), `set()` (conjunto)

Qualquer outro valor (números diferentes de zero, strings com pelo menos um caractere, listas com itens) é considerado **truthy** (verdadeiro).

<p class="legenda"><strong>Listagem 4.5:</strong> Verificando se uma string não está vazia de forma pythônica</p>

```python
nome = ""
if nome:
    print(f"Olá, {nome}!")
else:
    print("Nome não informado.")
```

Saída:

```text
Nome não informado.
```

## Exemplo prático: Calculadora simples com escolha de operação

Vamos aplicar tudo o que vimos em uma calculadora interativa que reage à escolha do usuário:

<p class="legenda"><strong>Listagem 4.6:</strong> Calculadora simples com menu condicional</p>

```python
print("Escolha uma operação:")
print("1. Soma")
print("2. Subtração")

opcao = input("Digite o número da operação: ")

if opcao == "1":
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print(f"Resultado: {a + b}")
elif opcao == "2":
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    print(f"Resultado: {a - b}")
else:
    print("Opção inválida.")
```

## Dica de estilo

- Mantenha as condições simples e legíveis; se uma expressão ficar muito longa, extraia partes dela para variáveis booleanas com nomes claros (ex.: `cliente_vip = compras > 500 and ativo`).
- Evite aninhar muitos `if` dentro de `if` (*código "flecha"*). Sempre que possível, use `elif` ou retorne cedo (*early return* quando estiver em funções).
- Use `elif` para opções mutuamente exclusivas, em vez de vários `if` independentes.

### Desafio rápido do Capítulo 4

Expanda a calculadora da Listagem 4.6 para incluir **Multiplicação (3)** e **Divisão (4)**. Na divisão, adicione uma verificação extra com `if` para impedir a divisão por zero, exibindo uma mensagem amigável caso o segundo número seja `0`.

## Estudo de Caso Guiado: Sistema de Classificação de Risco de Crédito

Uma fintech precisa classificar solicitações de empréstimo com base na idade do cliente, na renda mensal e na pontuação de crédito (*score*). Dependendo das regras, o sistema deve aprovar, enviar para análise manual ou recusar o pedido.

### Passo 1: Definindo as regras de decisão

- Se a idade for menor que 18 anos: **Recusado** (menor de idade).
- Caso contrário, se o *score* for maior ou igual a 700 **e** a renda for maior ou igual a R\$ 3.000,00: **Aprovado automaticamente**.
- Caso contrário, se o *score* estiver entre 500 e 699 (inclusive): **Em análise manual**.
- Em qualquer outro caso: **Recusado**.

### Passo 2: Implementando com `if`, `elif` e `else`

<p class="legenda"><strong>Listagem 4.7:</strong> Classificador de risco de crédito (<code>analise_credito.py</code>)</p>

```python
# analise_credito.py
# Classifica pedidos de crédito com base em idade, renda e score

idade = int(input("Digite a idade do cliente: "))
renda = float(input("Digite a renda mensal (R$): "))
score = int(input("Digite o score de crédito (0 a 1000): "))

if idade < 18:
    status = "RECUSADO (cliente menor de idade)"
elif score >= 700 and renda >= 3000.0:
    status = "APROVADO AUTOMATICAMENTE"
elif 500 <= score <= 699:
    status = "EM ANÁLISE MANUAL"
else:
    status = "RECUSADO (critérios mínimos não atingidos)"

print(f"\nResultado da análise: {status}")
```

### Passo 3: Saída esperada (exemplo de execução)

```text
Digite a idade do cliente: 28
Digite a renda mensal (R$): 4200
Digite o score de crédito (0 a 1000): 750

Resultado da análise: APROVADO AUTOMATICAMENTE
```

## Exercícios Propostos

1. Crie um programa `par_ou_impar.py` que leia um número inteiro do usuário e informe se ele é **par** ou **ímpar** usando o operador `%` e `if/else`.
2. Escreva um script `classificacao_nota.py` que receba uma nota de `0` a `10` (`float`) e exiba o conceito correspondente: `A` (9.0 a 10.0), `B` (7.0 a 8.9), `C` (5.0 a 6.9) ou `D` (abaixo de 5.0). Valide também se a nota está fora do intervalo `[0, 10]`.
3. Crie um programa `desconto_progressivo.py` que leia o valor de uma compra (`float`). Se o valor for maior ou igual a R\$ 500,00, aplique 15% de desconto; se for entre R\$ 200,00 e R\$ 499,99, aplique 10%; abaixo disso, 5%. Exiba o desconto aplicado e o valor final.
4. Desenvolva um script `verificador_triangulo.py` que leia três comprimentos de lados (`float`) e verifique se eles podem formar um triângulo (a soma de quaisquer dois lados deve ser maior que o terceiro). Caso positivo, informe se é **Equilátero** (3 lados iguais), **Isósceles** (2 lados iguais) ou **Escaleno** (3 lados diferentes).

**Próximo capítulo veremos:** **Estruturas de Repetição – Loops com `while` e `for`**. Vamos aprender a executar blocos de código repetidamente, automatizando tarefas e processando listas!
