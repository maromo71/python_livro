<div class="page-break"></div>

# Capítulo 5: Estruturas de Repetição – Loops com `while` e `for`

Imagine ter que enviar um e-mail de boas-vindas para 500 clientes ou somar 10.000 vendas copiando e colando o mesmo código milhares de vezes. Inviável, certo? A verdadeira força da programação está na capacidade de **automatizar repetições** sem esforço. Para isso, Python oferece duas estruturas de repetição (loops): `while` e `for`.

## Loop `while` – “Enquanto”

O loop `while` repete um bloco de código **enquanto uma condição permanecer verdadeira**. Ele é ideal quando você não sabe de antemão quantas vezes o código precisará rodar.

### Sintaxe:

```python
while condição:
    # código a repetir enquanto a condição for True
```

### Exemplo 1: Contagem simples

<p class="legenda"><strong>Listagem 5.1:</strong> Contagem progressiva com <code>while</code></p>

```python
contador = 0
while contador < 5:
    print(f"Contagem: {contador}")
    contador += 1  # equivalente a: contador = contador + 1
```

Saída:

```text
Contagem: 0
Contagem: 1
Contagem: 2
Contagem: 3
Contagem: 4
```

<div class="callout callout-erro"><strong>Erro comum:</strong> Cuidado com <strong>loops infinitos</strong>! Se você esquecer de atualizar a variável de controle (como <code>contador += 1</code>), a condição nunca se tornará falsa e o programa ficará travado para sempre. (Se acontecer no terminal, pressione <code>Ctrl + C</code> para interromper.)</div>

### Exemplo 2: Validando entrada do usuário

Um uso clássico do `while` é insistir até que o usuário forneça uma entrada válida:

<p class="legenda"><strong>Listagem 5.2:</strong> Validação de senha com <code>while</code></p>

```python
senha = ""
while senha != "1234":
    senha = input("Digite a senha: ")
print("Acesso concedido!")
```

## Loop `for` – “Para cada”

O loop `for` é a estrela do Python para **percorrer sequências** (listas, strings, intervalos numéricos, arquivos, etc.). Em vez de gerenciar contadores manualmente, você apenas diz: *"para cada item dentro desta coleção, faça isso"*.

### Sintaxe básica:

```python
for variável in sequência:
    # código a executar para cada item
```

### Exemplo 1: Percorrendo uma lista

<p class="legenda"><strong>Listagem 5.3:</strong> Iterando sobre uma lista de frutas com <code>for</code></p>

```python
frutas = ["maçã", "banana", "laranja"]
for fruta in frutas:
    print(f"Eu gosto de {fruta}.")
```

Saída:

```text
Eu gosto de maçã.
Eu gosto de banana.
Eu gosto de laranja.
```

### Exemplo 2: Usando `range()`

Quando você precisa repetir algo um número exato de vezes, a função `range()` gera uma sequência de números sob demanda (sem desperdiçar memória):

<p class="legenda"><strong>Listagem 5.4:</strong> Repetição controlada com <code>range()</code></p>

```python
for i in range(3):
    print(f"Passo {i}")
```

Saída:

```text
Passo 0
Passo 1
Passo 2
```

As três formas de usar `range()`:

- `range(5)` → `0, 1, 2, 3, 4` (começa em 0, para antes de 5)
- `range(2, 6)` → `2, 3, 4, 5` (começa em 2, para antes de 6)
- `range(0, 10, 2)` → `0, 2, 4, 6, 8` (de 0 até 9, pulando de 2 em 2)

<div class="callout callout-dica"><strong>Dica:</strong> Precisa do índice e do valor ao mesmo tempo ao percorrer uma lista? Use a função <code>enumerate(frutas)</code> no <code>for</code>: <code>for indice, fruta in enumerate(frutas):</code>.</div>

### Exemplo 3: Percorrendo uma string

Strings também são sequências de caracteres, portanto podem ser percorridas diretamente com `for`:

<p class="legenda"><strong>Listagem 5.5:</strong> Iterando sobre os caracteres de uma string</p>

```python
palavra = "Python"
for letra in palavra:
    print(letra)
```

Saída:

```text
P
y
t
h
o
n
```

## Comandos de controle de loop

Às vezes precisamos alterar o fluxo normal de um loop antes que ele termine naturalmente.

### `break` – interrompe o loop imediatamente

Assim que o `break` é executado, o programa sai do loop e continua na primeira linha após o bloco:

<p class="legenda"><strong>Listagem 5.6:</strong> Interrompendo um loop com <code>break</code></p>

```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

Saída:

```text
0
1
2
3
4
```

### `continue` – pula o restante do bloco e vai para a próxima iteração

O `continue` não encerra o loop; ele apenas ignora o restante do código da volta atual e avança para o próximo item:

<p class="legenda"><strong>Listagem 5.7:</strong> Pulando uma iteração com <code>continue</code></p>

```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

Saída:

```text
0
1
3
4
```

## Exemplo prático: Tabuada interativa

Vamos combinar `input()`, `for` e `range()` para gerar a tabuada de qualquer número:

<p class="legenda"><strong>Listagem 5.8:</strong> Tabuada interativa com <code>for</code> e <code>range()</code></p>

```python
numero = int(input("Digite um número para ver sua tabuada: "))

for i in range(1, 11):  # de 1 a 10
    print(f"{numero} x {i} = {numero * i}")
```

Saída (exemplo com 7):

```text
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

## Quando usar `while` vs `for`?

- Use **`for`** quando você tiver uma **coleção definida** para percorrer (listas, strings, intervalos `range()`, linhas de um arquivo).
- Use **`while`** quando a repetição depender de uma **condição dinâmica** cujo número de voltas você não conhece (aguardar resposta válida do usuário, rodar um jogo até o jogador perder).

### Desafio rápido do Capítulo 5

Crie um jogo simples de adivinhação: defina um `numero_secreto = 7` e use um loop `while` para pedir palpites ao usuário até ele acertar. A cada tentativa errada, dê uma dica dizendo se o número secreto é maior ou menor que o palpite.

## Estudo de Caso Guiado: Caixa Registradora com Fechamento Automático

Um pequeno mercado precisa de um programa que registre os preços dos produtos passados no caixa até que o operador digite `0` para encerrar a compra. Ao final, o sistema deve mostrar a quantidade de itens, o valor total e o valor médio por item.

### Passo 1: Escolhendo o loop adequado

Como não sabemos quantos produtos o cliente vai passar no caixa, o loop `while True` com `break` quando o preço for `0` é a escolha ideal.

### Passo 2: Acumulando totais e validando entradas

Se o operador digitar um valor negativo, usamos `continue` para ignorar a entrada inválida sem encerrar o caixa.

<p class="legenda"><strong>Listagem 5.9:</strong> Caixa registradora interativa com <code>while</code>, <code>continue</code> e <code>break</code> (<code>caixa_mercado.py</code>)</p>

```python
# caixa_mercado.py
# Soma preços de produtos até que 0 seja digitado

total = 0.0
quantidade_itens = 0

print("Digite o preço de cada produto (ou 0 para finalizar):")

while True:
    preco = float(input("Preço do item (R$): "))

    if preco == 0:
        break  # Encerra o registro de itens

    if preco < 0:
        print("Valor inválido! Digite um preço positivo.")
        continue  # Volta para o início do loop

    total += preco
    quantidade_itens += 1

print("\n--- CUPOM FINAL ---")
print(f"Itens registrados: {quantidade_itens}")
print(f"Total a pagar: R$ {total:.2f}")

if quantidade_itens > 0:
    media = total / quantidade_itens
    print(f"Preço médio por item: R$ {media:.2f}")
```

### Passo 3: Saída esperada (exemplo de execução)

```text
Digite o preço de cada produto (ou 0 para finalizar):
Preço do item (R$): 12.50
Preço do item (R$): -5
Valor inválido! Digite um preço positivo.
Preço do item (R$): 7.50
Preço do item (R$): 0

--- CUPOM FINAL ---
Itens registrados: 2
Total a pagar: R$ 20.00
Preço médio por item: R$ 10.00
```

## Exercícios Propostos

1. Crie um programa `contagem_regressiva.py` usando `for` e `range()` que exiba uma contagem regressiva de `10` até `1` e, ao final, imprima `"Lançar!"`.
2. Escreva um script `soma_pares.py` que use um loop `for` para somar todos os números pares entre `1` e `100` (inclusive) e exiba o resultado final.
3. Crie um programa `validador_nota.py` usando `while` que peça ao usuário uma nota entre `0` e `10`. Enquanto o usuário digitar um valor fora desse intervalo, exiba `"Nota inválida, tente novamente"` e peça novamente. Quando válida, exiba a nota aceita.
4. Desenvolva um script `contador_vogais.py` que peça uma frase ao usuário e use um loop `for` para percorrer cada caractere da string, contando quantas vogais (`a, e, i, o, u`, maiúsculas ou minúsculas) existem na frase.

**Próximo capítulo veremos:** **Listas e Tuplas – Trabalhando com Coleções de Dados**. Vamos aprender a armazenar múltiplos valores em uma única variável e manipulá-los de forma eficiente!
