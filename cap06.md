<div class="page-break"></div>

# Capítulo 6: Listas e Tuplas – Trabalhando com Coleções de Dados

Imagine tentar gerenciar uma turma de 40 alunos criando variáveis chamadas `aluno1`, `aluno2`, `aluno3`... até `aluno40`. Seria um pesadelo para ler, ordenar ou calcular a média! Para resolver esse problema, Python oferece **coleções**: estruturas capazes de agrupar múltiplos valores sob um único nome. Neste capítulo, vamos dominar as duas sequências mais usadas no dia a dia: **listas** e **tuplas**.

## Listas – Coleções mutáveis e ordenadas

Uma **lista** (`list`) é uma sequência **ordenada** (mantém a posição em que os itens foram inseridos) e **mutável** (você pode adicionar, remover ou substituir elementos a qualquer momento). Ela é definida com colchetes `[]`.

### Criando uma lista

<p class="legenda"><strong>Listagem 6.1:</strong> Diferentes formas de criar listas em Python</p>

```python
frutas = ["maçã", "banana", "laranja"]
numeros = [1, 2, 3, 4, 5]
mistura = ["Python", 3.14, True, 42]
vazia = []
```

### Acessando elementos (índices)

Cada item da lista ocupa uma posição numérica chamada **índice**, que sempre começa em **`0`** (indexação baseada em zero):

<p class="legenda"><strong>Listagem 6.2:</strong> Acesso por índices positivos e negativos</p>

```python
frutas = ["maçã", "banana", "laranja"]
print(frutas[0])   # maçã (primeiro elemento)
print(frutas[2])   # laranja (terceiro elemento)

# Índices negativos contam de trás para frente:
print(frutas[-1])  # laranja (último elemento)
print(frutas[-2])  # banana (penúltimo elemento)
```

<div class="callout callout-erro"><strong>Erro comum:</strong> Tentar acessar um índice que não existe (como <code>frutas[5]</code> em uma lista de 3 itens) gera um <code>IndexError: list index out of range</code>.</div>

### Modificando elementos

Como listas são **mutáveis**, você pode substituir qualquer posição diretamente:

```python
frutas[1] = "morango"
print(frutas)  # ['maçã', 'morango', 'laranja']
```

### Adicionando e removendo elementos

Python oferece métodos diretos para manipular listas:

- **`append(item)`**: adiciona um item ao final da lista.
- **`insert(posição, item)`**: insere um item em uma posição específica, empurrando os demais para a direita.
- **`remove(item)`**: remove a **primeira** ocorrência do valor informado.
- **`pop(índice)`**: remove e retorna o item na posição (se omitir o índice, remove o último).
- **`del lista[índice]`**: remove um elemento pela posição sem retorná-lo.

<p class="legenda"><strong>Listagem 6.3:</strong> Adicionando e removendo itens de uma lista</p>

```python
cores = ["azul", "verde"]
cores.append("vermelho")       # ['azul', 'verde', 'vermelho']
cores.insert(1, "amarelo")     # ['azul', 'amarelo', 'verde', 'vermelho']
cores.remove("verde")          # ['azul', 'amarelo', 'vermelho']
ultima = cores.pop()           # 'vermelho'; cores agora é ['azul', 'amarelo']
```

### Outras operações úteis

- `len(lista)`: retorna a quantidade de elementos.
- `item in lista`: verifica se um item existe na lista (`True` ou `False`).
- `lista.sort()` / `sorted(lista)`: ordena os elementos em ordem crescente.
- **Fatiamento (`slicing`)**: extrai sub-listas usando `lista[inicio:fim:passo]` (lembrando que o índice `fim` não é incluído).

<p class="legenda"><strong>Listagem 6.4:</strong> Fatiamento (slicing) de listas</p>

```python
numeros = [0, 1, 2, 3, 4, 5]
print(numeros[1:4])   # [1, 2, 3]    → do índice 1 ao 3
print(numeros[:3])    # [0, 1, 2]    → do início até o índice 2
print(numeros[2:])    # [2, 3, 4, 5] → do índice 2 até o final
print(numeros[::-1])  # [5, 4, 3, 2, 1, 0] → lista invertida!
```

## Tuplas – Coleções imutáveis e ordenadas

Uma **tupla** (`tuple`) funciona de forma muito parecida com uma lista, mas com uma diferença fundamental: ela é **imutável** — depois de criada, seus elementos não podem ser alterados, adicionados ou removidos. É definida com parênteses `()`.

### Criando uma tupla

<p class="legenda"><strong>Listagem 6.5:</strong> Criando tuplas</p>

```python
coordenadas = (10, 20)
cores = ("vermelho", "verde", "azul")
um_item = (42,)        # vírgula obrigatória para tupla de 1 item!
vazia = ()
```

<div class="callout callout-dica"><strong>Dica:</strong> Sem a vírgula final em <code>(42,)</code>, o Python interpreta <code>(42)</code> apenas como o número inteiro <code>42</code> entre parênteses matemáticos, e não como uma tupla.</div>

### Acessando elementos

Assim como nas listas, usamos índices e fatiamento:

```python
print(coordenadas[0])  # 10
print(cores[-1])       # azul
```

### Por que usar tuplas?

- **Segurança:** garantem que dados constantes (como coordenadas geográficas, dias da semana ou configurações fixas) não sejam alterados acidentalmente.
- **Desempenho:** ocupam menos memória e são ligeiramente mais rápidas que listas.
- **Desempacotamento (*unpacking*):** permitem extrair valores facilmente: `x, y = coordenadas`.

<div class="callout callout-erro"><strong>Erro comum:</strong> Tentar modificar uma tupla com <code>coordenadas[0] = 5</code> gera um <code>TypeError: 'tuple' object does not support item assignment</code>.</div>

## Comparando listas e tuplas

| Característica | Lista | Tupla |
| :--- | :--- | :--- |
| Mutável? | Sim | Não |
| Sintaxe | `[1, 2, 3]` | `(1, 2, 3)` |
| Desempenho | Mais lenta (flexível) | Mais rápida (compacta) |
| Casos de uso | Dados que mudam (carrinhos, filas) | Dados fixos (coordenadas, registros) |

## Exemplo prático: Lista de compras

<p class="legenda"><strong>Listagem 6.6:</strong> Lista de compras interativa com <code>while</code> e <code>enumerate()</code></p>

```python
lista_compras = []

while True:
    item = input("Digite um item (ou 'sair' para terminar): ")
    if item.lower() == "sair":
        break
    lista_compras.append(item)

print("\nSua lista de compras:")
for i, item in enumerate(lista_compras, start=1):
    print(f"{i}. {item}")
```

Exemplo de execução:

```text
Digite um item (ou 'sair' para terminar): Leite
Digite um item (ou 'sair' para terminar): Pão
Digite um item (ou 'sair' para terminar): sair

Sua lista de compras:
1. Leite
2. Pão
```

### Desafio rápido do Capítulo 6

Crie um programa que leia 5 notas de um aluno, armazene-as em uma lista, calcule a média usando `sum(notas) / len(notas)` e exiba a maior e a menor nota usando `max(notas)` e `min(notas)`.

## Estudo de Caso Guiado: Painel de Temperaturas Semanais

Uma estação meteorológica registra as temperaturas máximas dos 7 dias da semana. Precisamos armazenar essas medições em uma lista, associá-las aos dias da semana (armazenados em uma tupla imutável), calcular a média semanal e identificar o dia mais quente e o mais frio.

### Passo 1: Definindo a tupla de dias e a lista de temperaturas

Os dias da semana nunca mudam, então uma **tupla** é ideal. Já as temperaturas podem ser atualizadas ou coletadas dinamicamente em uma **lista**.

### Passo 2: Processando os dados com funções nativas e `enumerate()`

Usamos `sum()`, `len()`, `max()`, `min()` e `.index()` para encontrar exatamente qual dia teve a maior e a menor temperatura.

<p class="legenda"><strong>Listagem 6.7:</strong> Análise de temperaturas semanais com listas e tuplas (<code>temperaturas_semana.py</code>)</p>

```python
# temperaturas_semana.py
# Analisa as temperaturas máximas de uma semana

dias_semana = ("Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom")
temperaturas = [26.5, 28.0, 24.3, 29.8, 31.2, 27.0, 25.4]

media = sum(temperaturas) / len(temperaturas)
maior_temp = max(temperaturas)
menor_temp = min(temperaturas)

dia_mais_quente = dias_semana[temperaturas.index(maior_temp)]
dia_mais_frio = dias_semana[temperaturas.index(menor_temp)]

print("=== RELATÓRIO METEOROLÓGICO ===")
for dia, temp in zip(dias_semana, temperaturas):
    print(f"{dia}: {temp:.1f} °C")

print(f"\nMédia semanal: {media:.1f} °C")
print(f"Dia mais quente: {dia_mais_quente} ({maior_temp:.1f} °C)")
print(f"Dia mais frio: {dia_mais_frio} ({menor_temp:.1f} °C)")
```

### Passo 3: Saída esperada

```text
=== RELATÓRIO METEOROLÓGICO ===
Seg: 26.5 °C
Ter: 28.0 °C
Qua: 24.3 °C
Qui: 29.8 °C
Sex: 31.2 °C
Sáb: 27.0 °C
Dom: 25.4 °C

Média semanal: 27.5 °C
Dia mais quente: Sex (31.2 °C)
Dia mais frio: Qua (24.3 °C)
```

## Exercícios Propostos

1. Crie uma lista com 5 nomes de filmes favoritos. Adicione mais um filme ao final com `.append()`, remova o segundo filme da lista com `.pop(1)` e exiba a lista final numerada usando `enumerate()`.
2. Dada a lista `numeros = [10, 20, 30, 40, 50, 60, 70]`, use fatiamento (*slicing*) para exibir: os três primeiros elementos, os dois últimos elementos e a lista invertida (`[::-1]`).
3. Crie uma tupla `coordenadas = (-23.5505, -46.6333)` representando latitude e longitude de São Paulo. Desempacote a tupla em duas variáveis (`lat, lon`) e exiba-as formatadas.
4. Escreva um programa `filtro_pares.py` que leia 6 números inteiros do usuário, armazene-os em uma lista e crie uma segunda lista contendo apenas os números pares digitados, exibindo ambas as listas ao final.

**Próximo capítulo veremos:** **Dicionários e Conjuntos – Estruturas de Dados com Chaves e Elementos Únicos**. Vamos aprender a armazenar dados com rótulos (como nomes de campos) e eliminar duplicatas automaticamente!
