<div class="page-break"></div>

# Capítulo 3: Entrada e Saída de Dados – Interagindo com o Usuário

Até agora, todos os valores dos nossos programas estavam escritos diretamente no código-fonte. No mundo real, porém, programas precisam dialogar com quem os utiliza: pedir informações, processá-las e devolver respostas claras. Neste capítulo, vamos dominar a **entrada** (`input()`) e a **saída** (`print()`) de dados.

## A função `input()`

A função `input()` pausa a execução do programa, exibe uma mensagem opcional na tela e aguarda o usuário digitar algo e pressionar `Enter`. Tudo o que for digitado é devolvido pelo Python como uma **string** (`str`).

<p class="legenda"><strong>Listagem 3.1:</strong> Lendo dados do teclado com <code>input()</code></p>

```python
nome = input("Digite seu nome: ")
print("Olá,", nome)
```

Exemplo de execução no terminal:

```text
Digite seu nome: Maria
Olá, Maria
```

<div class="callout callout-atencao"><strong>Atenção:</strong> Mesmo que o usuário digite <code>25</code> ou <code>3.14</code>, a função <code>input()</code> <strong>sempre</strong> retorna uma string (<code>"25"</code>, <code>"3.14"</code>). Se você tentar somar esse valor diretamente com um número, ocorrerá um <code>TypeError</code>.</div>

Para trabalhar com números digitados pelo usuário, combine `input()` com `int()` ou `float()`:

<p class="legenda"><strong>Listagem 3.2:</strong> Convertendo a entrada do usuário para número</p>

```python
idade_texto = input("Quantos anos você tem? ")
idade = int(idade_texto)

# Forma mais direta e comum no dia a dia:
altura = float(input("Qual é a sua altura em metros? "))
```

## A função `print()` – Saída de dados

Você já usou `print()` para exibir mensagens simples, mas ela possui recursos poderosos para controlar exatamente como o texto aparece no terminal.

### 1. Imprimir múltiplos valores

Você pode passar vários argumentos separados por vírgula. Por padrão, o Python coloca um espaço entre eles e adiciona uma quebra de linha (`\n`) ao final:

```python
nome = "João"
idade = 30
print("Nome:", nome, "Idade:", idade)
# Saída: Nome: João Idade: 30
```

### 2. Personalizar o separador e o final

Os parâmetros nomeados `sep` (separador entre argumentos) e `end` (caractere final da linha) permitem customizar esse comportamento:

<p class="legenda"><strong>Listagem 3.3:</strong> Usando <code>sep</code> e <code>end</code> em <code>print()</code></p>

```python
print("Maçã", "Banana", "Laranja", sep=", ")
# Saída: Maçã, Banana, Laranja

print("Carregando", end="... ")
print("Concluído!")
# Saída: Carregando... Concluído!
```

### 3. Formatação de strings

Existem três maneiras principais de montar textos dinâmicos em Python. Conheça todas para saber ler códigos antigos, mas adote a primeira no seu dia a dia:

#### a) **f-strings** (recomendado desde Python 3.6+)

Basta colocar a letra `f` antes das aspas e inserir variáveis ou expressões diretamente entre chaves `{}`:

<p class="legenda"><strong>Listagem 3.4:</strong> Formatando textos e números com f-strings</p>

```python
nome = "Carlos"
idade = 28
salario = 4500.758

print(f"Meu nome é {nome} e tenho {idade} anos.")
print(f"Salário formatado: R$ {salario:.2f}")
# Saída: Salário formatado: R$ 4500.76
```

Você também pode realizar expressões e cálculos diretamente dentro das chaves:

```python
x = 10
y = 3
print(f"A soma de {x} e {y} é {x + y}.")
# Saída: A soma de 10 e 3 é 13.
```

#### b) **Método `.format()`** (comum em códigos legados)

```python
print("Olá, {}! Você tem {} anos.".format(nome, idade))
```

#### c) **Operador `%`** (estilo antigo herdado do C — evite em novos projetos)

```python
print("Olá, %s! Você tem %d anos." % (nome, idade))
```

<div class="callout callout-dica"><strong>Dica:</strong> Prefira sempre <strong>f-strings</strong>: além de serem mais legíveis e concisas, são mais rápidas em tempo de execução e permitem formatar casas decimais com facilidade (<code>{valor:.2f}</code>).</div>

## Exemplo completo: Programa interativo

Vamos juntar tudo o que aprendemos em um programa interativo que solicita nome e idade e estima o ano de nascimento do usuário:

<p class="legenda"><strong>Listagem 3.5:</strong> Programa interativo de cálculo de ano de nascimento</p>

```python
# Pede o nome e a idade do usuário
nome = input("Qual é o seu nome? ")
idade = int(input("Quantos anos você tem? "))

# Calcula o ano de nascimento (aproximado)
ano_atual = 2026
ano_nascimento = ano_atual - idade

# Exibe a mensagem formatada com f-string
print(f"Olá, {nome}! Você provavelmente nasceu em {ano_nascimento}.")
```

Exemplo de execução:

```text
Qual é o seu nome? Sofia
Quantos anos você tem? 22
Olá, Sofia! Você provavelmente nasceu em 2004.
```

<div class="callout callout-nota"><strong>Nota técnica:</strong> Este cálculo é aproximado porque não considera se o usuário já fez aniversário no ano corrente. Mais adiante, com estruturas condicionais e o módulo <code>datetime</code>, você poderá torná-lo exato.</div>

## Boas práticas

- Escreva prompts claros e diretos dentro do `input()`, deixando um espaço após os dois-pontos (ex.: `"Digite sua idade: "`) para que o cursor não fique colado ao texto.
- Converta a entrada para `int` ou `float` imediatamente quando esperar números.
- Use f-strings para todas as saídas formatadas, mantendo o código limpo e moderno.

### Desafio rápido do Capítulo 3

Crie um programa `cupom_desconto.py` que peça ao usuário o nome de um produto, o preço original (`float`) e o percentual de desconto (`float`). Calcule o valor final com desconto e exiba uma mensagem elegante usando f-string com exatamente duas casas decimais.

## Estudo de Caso Guiado: Simulador de Orçamento de Viagem

Você está planejando uma viagem de carro e quer um programa interativo que pergunte ao usuário o destino, a distância em quilômetros, o consumo do carro (km/l) e o preço do combustível por litro. Ao final, o programa deve exibir um resumo formatado com o gasto estimado.

### Passo 1: Coletando os dados com `input()` e convertendo tipos

O nome do destino permanece como `str`, enquanto distância, consumo e preço do combustível são convertidos para `float`.

### Passo 2: Calculando litros necessários e custo total

Dividimos a distância pelo consumo para achar os litros e multiplicamos pelo preço do litro.

### Passo 3: Exibindo o relatório com f-strings

Formatamos os valores monetários com `:.2f` e a quantidade de litros com `:.1f`.

<p class="legenda"><strong>Listagem 3.6:</strong> Simulador interativo de orçamento de viagem (<code>orcamento_viagem.py</code>)</p>

```python
# orcamento_viagem.py
# Calcula o gasto estimado de combustível para uma viagem

print("=== SIMULADOR DE VIAGEM ===")
destino = input("Qual é o destino da viagem? ")
distancia_km = float(input("Distância total (km): "))
consumo_kml = float(input("Consumo do veículo (km/l): "))
preco_litro = float(input("Preço do combustível (R$/l): "))

# Cálculos
litros_necessarios = distancia_km / consumo_kml
custo_total = litros_necessarios * preco_litro

# Saída formatada
print("\n--- RESUMO DA VIAGEM ---")
print(f"Destino: {destino}")
print(f"Distância: {distancia_km:.1f} km")
print(f"Combustível necessário: {litros_necessarios:.1f} litros")
print(f"Custo estimado: R$ {custo_total:.2f}")
```

### Passo 4: Saída esperada (exemplo de execução)

```text
=== SIMULADOR DE VIAGEM ===
Qual é o destino da viagem? Curitiba
Distância total (km): 408
Consumo do veículo (km/l): 12.5
Preço do combustível (R$/l): 5.89

--- RESUMO DA VIAGEM ---
Destino: Curitiba
Distância: 408.0 km
Combustível necessário: 32.6 litros
Custo estimado: R$ 192.25
```

## Exercícios Propostos

1. Crie um programa `ficha_cadastral.py` que peça ao usuário seu nome completo, idade (`int`) e profissão. Exiba uma frase única usando f-string apresentando os três dados de forma clara.
2. Escreva um script `conversor_moeda.py` que solicite um valor em reais (`float`) e a cotação atual do dólar (`float`). Calcule e exiba o valor equivalente em dólares formatado com exatamente duas casas decimais (`:.2f`).
3. Crie um programa `data_formatada.py` que peça separadamente o dia, o mês e o ano (todos como texto ou inteiro) e use `print()` com o parâmetro `sep="/"` para exibir a data no formato `DD/MM/AAAA`.
4. Desenvolva um script `recibo_loja.py` que pergunte o nome do produto, a quantidade comprada (`int`) e o preço unitário (`float`). Calcule o total e imprima um recibo organizado em múltiplas linhas usando f-strings, alinhando os valores monetários com duas casas decimais.

**Próximo capítulo veremos:** **Estruturas Condicionais – Tomando Decisões com `if`, `elif` e `else`**. Vamos ensinar seu programa a "pensar" e reagir de forma diferente com base em condições!
