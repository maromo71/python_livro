<div class="page-break"></div>

# Capítulo 7: Dicionários e Conjuntos – Estruturas de Dados com Chaves e Elementos Únicos

Listas e tuplas são ótimas para guardar sequências, mas nem sempre lembrar que "o nome está no índice 0 e o telefone no índice 2" é prático. E se você pudesse buscar um dado pelo **nome do campo** — como em um cadastro ou agenda — ou eliminar itens repetidos automaticamente? É para isso que existem os **dicionários** e os **conjuntos**.

## Dicionários – Dados com rótulos

Um **dicionário** (`dict`) armazena informações em pares **chave: valor**. Em vez de acessar um item pela posição numérica, você o acessa por uma **chave** descritiva.

### Características:
- **Mutável:** você pode adicionar, atualizar ou remover pares a qualquer momento.
- **Ordenado por inserção:** desde o Python 3.7+, a ordem em que as chaves são inseridas é preservada.
- **Chaves únicas e imutáveis:** cada chave deve ser única e de tipo imutável (como `str`, `int` ou `tuple`).

### Criando um dicionário

<p class="legenda"><strong>Listagem 7.1:</strong> Criando um dicionário de aluno</p>

```python
aluno = {
    "nome": "Beatriz",
    "idade": 16,
    "nota": 9.5,
    "ativo": True
}

pessoa = {}       # dicionário vazio
outro = dict()    # forma alternativa
```

### Acessando valores

Você pode acessar valores usando colchetes `[]` ou o método `.get()`:

<p class="legenda"><strong>Listagem 7.2:</strong> Acesso seguro com <code>.get()</code></p>

```python
print(aluno["nome"])          # Beatriz

# .get() evita KeyError se a chave não existir
print(aluno.get("idade"))     # 16
print(aluno.get("telefone"))  # None
print(aluno.get("telefone", "Não informado"))  # Não informado
```

<div class="callout callout-dica"><strong>Dica:</strong> Prefira <code>dicionario.get(chave, padrao)</code> sempre que não tiver certeza se a chave existe. Isso evita que o programa quebre com <code>KeyError</code>.</div>

### Adicionando ou alterando itens

```python
aluno["nota"] = 10.0          # altera valor da chave existente
aluno["turma"] = "9A"         # adiciona uma nova chave
```

### Removendo itens

```python
del aluno["ativo"]            # remove a chave "ativo"
nota = aluno.pop("nota")      # remove a chave e retorna o valor
```

### Percorrendo um dicionário

Você pode iterar apenas pelas chaves, apenas pelos valores ou por ambos simultaneamente usando `.items()`:

<p class="legenda"><strong>Listagem 7.3:</strong> Iterando sobre chaves e valores de um dicionário</p>

```python
for chave in aluno:
    print(chave)

for valor in aluno.values():
    print(valor)

for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
```

Saída do último loop:

```text
nome: Beatriz
idade: 16
turma: 9A
```

### Verificando se uma chave existe

```python
if "nome" in aluno:
    print("Nome está presente!")
```

## Conjuntos – Coleções de itens únicos

Um **conjunto** (`set`) é uma coleção **não ordenada** e **sem elementos duplicados**. Ele é inspirado nos conjuntos da matemática e é extremamente rápido para verificar se um item pertence à coleção.

### Características:
- **Mutável**, mas seus elementos internos devem ser **imutáveis** (não é possível colocar uma lista dentro de um `set`).
- **Não aceita duplicatas:** qualquer item repetido é ignorado automaticamente.
- **Não possui índices:** não é possível fazer `conjunto[0]`.

### Criando um conjunto

<p class="legenda"><strong>Listagem 7.4:</strong> Criando conjuntos e eliminando duplicatas</p>

```python
cores = {"vermelho", "verde", "azul"}
numeros = {1, 2, 3, 2, 1}  # resultado: {1, 2, 3}
vazio = set()               # IMPORTANTE: {} cria um dicionário vazio!
```

<div class="callout callout-atencao"><strong>Atenção:</strong> Para criar um conjunto vazio, use sempre <code>set()</code>. Se você escrever <code>vazio = {}</code>, o Python criará um <strong>dicionário</strong> vazio!</div>

### Operações comuns

<p class="legenda"><strong>Listagem 7.5:</strong> Adicionando, removendo e testando pertinência em conjuntos</p>

```python
frutas = {"maçã", "banana"}
frutas.add("laranja")
frutas.discard("uva")     # não existe, mas não gera erro (ao contrário de .remove())
print("maçã" in frutas)   # True
```

### Operações matemáticas com conjuntos

<p class="legenda"><strong>Listagem 7.6:</strong> União, interseção e diferença entre conjuntos</p>

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)   # união: {1, 2, 3, 4, 5}
print(a & b)   # interseção: {3}
print(a - b)   # diferença (em a, mas não em b): {1, 2}
print(a ^ b)   # diferença simétrica (exclusivos de cada): {1, 2, 4, 5}
```

### Exemplo: remover duplicatas de uma lista

```python
lista_com_duplicatas = [1, 2, 2, 3, 4, 4, 5]
lista_unica = list(set(lista_com_duplicatas))
print(lista_unica)  # [1, 2, 3, 4, 5] (ordem pode variar)
```

## Comparação rápida das estruturas

| Estrutura | Ordenada? | Mutável? | Aceita duplicatas? | Acesso por... |
| :--- | :--- | :--- | :--- | :--- |
| Lista | Sim | Sim | Sim | Índice |
| Tupla | Sim | Não | Sim | Índice |
| Dicionário | Sim* | Sim | Chaves não | Chave |
| Conjunto | Não | Sim | Não | Pertinência (`in`) |

*\*Ordem de inserção mantida a partir do Python 3.7.*

## Exemplo prático: Contador de palavras

<p class="legenda"><strong>Listagem 7.7:</strong> Contando frequência de palavras com dicionário</p>

```python
texto = "python é ótimo e python é fácil"
palavras = texto.split()

contagem = {}
for palavra in palavras:
    palavra = palavra.lower()
    contagem[palavra] = contagem.get(palavra, 0) + 1

print(contagem)
# Saída: {'python': 2, 'é': 2, 'ótimo': 1, 'e': 1, 'fácil': 1}
```

### Desafio rápido do Capítulo 7

Crie uma agenda telefônica simples usando um dicionário onde a chave é o nome do contato e o valor é o telefone. Permita que o usuário consulte um nome digitado via `input()` e exiba o telefone usando `.get()`, ou a mensagem `"Contato não encontrado"`.

## Estudo de Caso Guiado: Controle de Estoque e Catálogo de Categorias

Uma loja de eletrônicos precisa manter um dicionário com o estoque atual de produtos (`produto: quantidade`) e também comparar as categorias disponíveis em duas filiais usando conjuntos (`set`) para descobrir quais categorias existem em ambas as lojas e quais são exclusivas da filial A.

### Passo 1: Atualizando o estoque com dicionários e `.get()`

Simulamos a entrada de um novo lote e a consulta segura de um item que pode não existir no estoque.

### Passo 2: Comparando categorias com operações de conjuntos

Usamos interseção (`&`) e diferença (`-`) entre os conjuntos das duas filiais.

<p class="legenda"><strong>Listagem 7.8:</strong> Gestão de estoque e comparação de categorias entre filiais (<code>estoque_filiais.py</code>)</p>

```python
# estoque_filiais.py
# Controla estoque com dicionário e compara categorias com conjuntos

estoque = {
    "teclado": 15,
    "mouse": 22,
    "monitor": 8,
}

# Atualizando quantidade de um item existente e adicionando um novo
estoque["mouse"] += 10
estoque["webcam"] = 12

# Consulta segura com .get()
qtd_headset = estoque.get("headset", 0)
print(f"Quantidade de headsets em estoque: {qtd_headset}")

print("\n--- ESTOQUE ATUAL ---")
for produto, qtd in estoque.items():
    print(f"- {produto.capitalize()}: {qtd} unidades")

# Comparando categorias entre duas filiais
categorias_filial_a = {"periféricos", "monitores", "áudio", "cabos"}
categorias_filial_b = {"monitores", "áudio", "cadeiras", "redes"}

em_ambas = categorias_filial_a & categorias_filial_b
exclusivas_a = categorias_filial_a - categorias_filial_b

print(f"\nCategorias em ambas as filiais: {em_ambas}")
print(f"Categorias exclusivas da Filial A: {exclusivas_a}")
```

### Passo 3: Saída esperada

```text
Quantidade de headsets em estoque: 0

--- ESTOQUE ATUAL ---
- Teclado: 15 unidades
- Mouse: 32 unidades
- Monitor: 8 unidades
- Webcam: 12 unidades

Categorias em ambas as filiais: {'monitores', 'áudio'}
Categorias exclusivas da Filial A: {'periféricos', 'cabos'}
```

## Exercícios Propostos

1. Crie um dicionário `livro` com as chaves `"titulo"`, `"autor"` e `"ano"`. Adicione posteriormente a chave `"paginas"`, atualize o `"ano"` e exiba todas as chaves e valores usando `.items()`.
2. Escreva um programa `tradutor_cores.py` com um dicionário contendo 5 cores em português como chaves e suas traduções em inglês como valores. Peça uma cor ao usuário e exiba a tradução usando `.get()`, retornando `"Cor não cadastrada"` caso não exista.
3. Dada a lista com duplicatas `emails = ["ana@x.com", "bob@x.com", "ana@x.com", "carol@x.com", "bob@x.com"]`, converta-a para um conjunto (`set`) para remover os repetidos e exiba quantos e-mails únicos existem usando `len()`.
4. Crie dois conjuntos representando os alunos inscritos no curso de Python (`{"Ana", "Bruno", "Carlos", "Diana"}`) e no curso de SQL (`{"Carlos", "Diana", "Eduardo", "Fernanda"}`). Exiba: quem faz **ambos** os cursos, quem faz **apenas Python** e a lista **total** de alunos distintos.

**Próximo capítulo veremos:** **Funções – Reutilizando e Organizando Seu Código**. Vamos aprender a criar blocos de código nomeados que podem ser chamados várias vezes, com ou sem parâmetros!
