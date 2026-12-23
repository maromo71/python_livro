<div class="page-break"></div>

# Apêndice: Respostas dos Exercícios Propostos

Este apêndice reúne as soluções completas, comentadas e funcionais para todos os 80 exercícios propostos ao longo dos 20 capítulos do livro.

---

## Capítulo 1

### Exercício 1.1
Exibe três linhas separadas usando a função `print()`, apresentando o título, a linguagem e o editor escolhido.

```python
# diagnostico.py
print("=== DIAGNÓSTICO DO AMBIENTE ===")
print("Linguagem: Python 3")
print("Editor: VS Code")
```

### Exercício 1.2
Utiliza a multiplicação de strings (`"-" * 30`) para criar as bordas superior e inferior da etiqueta de envio, exibindo os dados fictícios entre elas.

```python
# etiqueta.py
print("-" * 30)
print("Destinatário: Maria Silva")
print("Cidade: Curitiba")
print("Estado: PR")
print("-" * 30)
```

### Exercício 1.3
Demonstra o uso de comentários com `#` para documentar o propósito do script e imprime três boas práticas de programação em Python.

```python
# regras_ouro.py
# Objetivo: Exibir boas práticas fundamentais de programação em Python.
# Autor: Estudante de Python

print("1. Escreva código legível, priorizando a clareza.")
print("2. Use nomes descritivos para variáveis e arquivos.")
print("3. Comente o porquê das decisões importantes no código.")
```

### Exercício 1.4
Cria um banner com moldura de asteriscos (`*`), título centralizado manualmente com espaços e uma chamada vazia de `print()` para separar o título da frase motivacional.

```python
# banner_curso.py
print("*" * 40)
print("*       BEM-VINDO AO CURSO PYTHON      *")
print("*" * 40)
print()
print("A prática constante transforma iniciantes em especialistas!")
```

---

## Capítulo 2

### Exercício 2.1
Armazena a temperatura em Celsius, aplica a fórmula de conversão para Fahrenheit e exibe ambos os valores.

```python
# conversor_temperatura.py
celsius = 25.0
fahrenheit = celsius * 9 / 5 + 32

print("Temperatura em Celsius:", celsius, "°C")
print("Temperatura em Fahrenheit:", fahrenheit, "°F")
```

### Exercício 2.2
Calcula a divisão exata da conta por pessoa (`/`) e também a divisão inteira (`//`) e o resto (`%`) considerando apenas reais inteiros.

```python
# divisao_conta.py
valor_conta = 185.40
numero_pessoas = 4

valor_por_pessoa = valor_conta / numero_pessoas
valor_inteiro = int(valor_conta) // numero_pessoas
resto_inteiro = int(valor_conta) % numero_pessoas

print(f"Valor exato por pessoa: R$ {valor_por_pessoa:.2f}")
print(f"Em reais inteiros: R$ {valor_inteiro} por pessoa (sobra R$ {resto_inteiro})")
```

### Exercício 2.3
Combina expressões relacionais (`>=`) com o operador lógico `and` para avaliar se todas as condições de elegibilidade são verdadeiras.

```python
# elegibilidade_emprestimo.py
idade = 22
renda_mensal = 3200.0
nome_limpo = True

aprovado = idade >= 18 and renda_mensal >= 2500.0 and nome_limpo
print("Empréstimo aprovado:", aprovado)
```

### Exercício 2.4
Converte a string `"42.8"` para `float` e depois para `int` (truncando a parte decimal), exibindo os tipos antes e depois de cada conversão.

```python
valor_texto = "42.8"
print("Original:", valor_texto, "| Tipo:", type(valor_texto))

valor_float = float(valor_texto)
print("Float:", valor_float, "| Tipo:", type(valor_float))

valor_int = int(valor_float)
print("Inteiro:", valor_int, "| Tipo:", type(valor_int))
```

---

## Capítulo 3

### Exercício 3.1
Lê nome, idade (convertida para `int`) e profissão com `input()` e formata tudo em uma única frase usando f-string.

```python
# ficha_cadastral.py
nome = input("Digite seu nome completo: ")
idade = int(input("Digite sua idade: "))
profissao = input("Digite sua profissão: ")

print(f"{nome}, {idade} anos, atua como {profissao}.")
```

### Exercício 3.2
Solicita o valor em reais e a cotação do dólar como `float`, realiza a divisão e exibe o resultado formatado com duas casas decimais (`:.2f`).

```python
# conversor_moeda.py
reais = float(input("Valor em reais (R$): "))
cotacao = float(input("Cotação atual do dólar (R$): "))

dolares = reais / cotacao
print(f"Valor equivalente em dólares: US$ {dolares:.2f}")
```

### Exercício 3.3
Lê dia, mês e ano separadamente e utiliza o argumento `sep="/"` da função `print()` para formatar a data.

```python
# data_formatada.py
dia = input("Dia (DD): ")
mes = input("Mês (MM): ")
ano = input("Ano (AAAA): ")

print(dia, mes, ano, sep="/")
```

### Exercício 3.4
Recebe os dados do produto, calcula o subtotal e imprime um recibo organizado em múltiplas linhas com valores monetários alinhados em duas casas decimais.

```python
# recibo_loja.py
produto = input("Nome do produto: ")
quantidade = int(input("Quantidade comprada: "))
preco_unitario = float(input("Preço unitário (R$): "))

total = quantidade * preco_unitario

print("\n=== RECIBO DE COMPRA ===")
print(f"Produto:    {produto}")
print(f"Quantidade: {quantidade}")
print(f"Unitário:   R$ {preco_unitario:.2f}")
print(f"Total:      R$ {total:.2f}")
print("========================")
```

---

## Capítulo 4

### Exercício 4.1
Verifica se o resto da divisão do número por 2 é igual a zero (`% 2 == 0`) para determinar se é par ou ímpar.

```python
# par_ou_impar.py
numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print(f"O número {numero} é PAR.")
else:
    print(f"O número {numero} é ÍMPAR.")
```

### Exercício 4.2
Valida primeiro se a nota está fora do intervalo `[0, 10]` e, caso seja válida, usa `if/elif/else` para atribuir o conceito correspondente.

```python
# classificacao_nota.py
nota = float(input("Digite uma nota de 0 a 10: "))

if nota < 0 or nota > 10:
    print("Nota inválida! Digite um valor entre 0 e 10.")
elif nota >= 9.0:
    print("Conceito: A")
elif nota >= 7.0:
    print("Conceito: B")
elif nota >= 5.0:
    print("Conceito: C")
else:
    print("Conceito: D")
```

### Exercício 4.3
Aplica faixas de desconto progressivo conforme o valor da compra e exibe o valor do desconto e o total final a pagar.

```python
# desconto_progressivo.py
valor = float(input("Valor da compra (R$): "))

if valor >= 500.0:
    taxa = 0.15
elif valor >= 200.0:
    taxa = 0.10
else:
    taxa = 0.05

desconto = valor * taxa
valor_final = valor - desconto

print(f"Desconto aplicado ({taxa * 100:.0f}%): R$ {desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")
```

### Exercício 4.4
Testa a condição de existência de um triângulo (soma de quaisquer dois lados maior que o terceiro) e, se válida, classifica o triângulo pelo número de lados iguais.

```python
# verificador_triangulo.py
a = float(input("Lado A: "))
b = float(input("Lado B: "))
c = float(input("Lado C: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Forma um triângulo Equilátero.")
    elif a == b or a == c or b == c:
        print("Forma um triângulo Isósceles.")
    else:
        print("Forma um triângulo Escaleno.")
else:
    print("Os lados informados não podem formar um triângulo.")
```

---

## Capítulo 5

### Exercício 5.1
Usa `range(10, 0, -1)` para contar regressivamente de 10 até 1 e exibe `"Lançar!"` ao término do loop.

```python
# contagem_regressiva.py
for numero in range(10, 0, -1):
    print(numero)

print("Lançar!")
```

### Exercício 5.2
Percorre os números pares de 2 a 100 usando `range(2, 101, 2)` e acumula a soma em uma variável.

```python
# soma_pares.py
soma = 0
for numero in range(2, 101, 2):
    soma += numero

print(f"A soma dos pares entre 1 e 100 é: {soma}")
```

### Exercício 5.3
Mantém um loop `while` enquanto a nota digitada estiver fora do intervalo `[0, 10]`, solicitando nova entrada até que seja válida.

```python
# validador_nota.py
nota = float(input("Digite uma nota entre 0 e 10: "))

while nota < 0 or nota > 10:
    print("Nota inválida, tente novamente.")
    nota = float(input("Digite uma nota entre 0 e 10: "))

print(f"Nota aceita: {nota}")
```

### Exercício 5.4
Percorre cada caractere da frase em minúsculas (`.lower()`) e incrementa um contador sempre que o caractere estiver em `"aeiou"`.

```python
# contador_vogais.py
frase = input("Digite uma frase: ")
vogais = 0

for caractere in frase.lower():
    if caractere in "aeiou":
        vogais += 1

print(f"A frase possui {vogais} vogais.")
```

---

## Capítulo 6

### Exercício 6.1
Manipula uma lista de filmes com `.append()` e `.pop(1)`, exibindo o resultado numerado com `enumerate(..., start=1)`.

```python
filmes = ["Matrix", "Interestelar", "Cidade de Deus", "O Poderoso Chefão", "Parasita"]
filmes.append("Duna")
filmes.pop(1)  # Remove o segundo filme ("Interestelar")

for indice, filme in enumerate(filmes, start=1):
    print(f"{indice}. {filme}")
```

### Exercício 6.2
Aplica fatiamento (*slicing*) para extrair os três primeiros elementos (`[:3]`), os dois últimos (`[-2:]`) e a lista invertida (`[::-1]`).

```python
numeros = [10, 20, 30, 40, 50, 60, 70]

print("Três primeiros:", numeros[:3])
print("Dois últimos:", numeros[-2:])
print("Lista invertida:", numeros[::-1])
```

### Exercício 6.3
Desempacota a tupla de coordenadas em duas variáveis (`lat, lon`) e exibe os valores formatados.

```python
coordenadas = (-23.5505, -46.6333)
lat, lon = coordenadas

print(f"Latitude: {lat} | Longitude: {lon}")
```

### Exercício 6.4
Lê 6 números inteiros, armazena-os em uma lista e constrói uma segunda lista apenas com os números pares.

```python
# filtro_pares.py
numeros = []
for i in range(6):
    n = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(n)

pares = [n for n in numeros if n % 2 == 0]

print("Todos os números:", numeros)
print("Apenas os pares:", pares)
```

---

## Capítulo 7

### Exercício 7.1
Cria um dicionário, adiciona uma nova chave, atualiza uma chave existente e percorre todos os pares chave-valor com `.items()`.

```python
livro = {
    "titulo": "Python Fluente",
    "autor": "Luciano Ramalho",
    "ano": 2015,
}

livro["paginas"] = 800
livro["ano"] = 2023

for chave, valor in livro.items():
    print(f"{chave}: {valor}")
```

### Exercício 7.2
Usa `.get(cor, "Cor não cadastrada")` para buscar a tradução de forma segura sem gerar `KeyError`.

```python
# tradutor_cores.py
cores = {
    "vermelho": "red",
    "azul": "blue",
    "verde": "green",
    "amarelo": "yellow",
    "preto": "black",
}

cor = input("Digite uma cor em português: ").strip().lower()
traducao = cores.get(cor, "Cor não cadastrada")
print(f"Tradução: {traducao}")
```

### Exercício 7.3
Converte a lista para `set` para eliminar duplicatas automaticamente e usa `len()` para contar os e-mails únicos.

```python
emails = ["ana@x.com", "bob@x.com", "ana@x.com", "carol@x.com", "bob@x.com"]
emails_unicos = set(emails)

print("E-mails únicos:", emails_unicos)
print("Quantidade de e-mails únicos:", len(emails_unicos))
```

### Exercício 7.4
Utiliza operações de conjuntos: interseção (`&`), diferença (`-`) e união (`|`).

```python
python_alunos = {"Ana", "Bruno", "Carlos", "Diana"}
sql_alunos = {"Carlos", "Diana", "Eduardo", "Fernanda"}

print("Ambos os cursos:", python_alunos & sql_alunos)
print("Apenas Python:", python_alunos - sql_alunos)
print("Total de alunos distintos:", python_alunos | sql_alunos)
```

---

## Capítulo 8

### Exercício 8.1
Define a função `eh_par(numero)` retornando diretamente a expressão booleana `numero % 2 == 0`.

```python
def eh_par(numero):
    return numero % 2 == 0


print(eh_par(4))  # True
print(eh_par(7))  # False
```

### Exercício 8.2
Implementa `converter_temperatura` com parâmetro padrão `escala="F"`, suportando conversão para Fahrenheit (`"F"`) e Kelvin (`"K"`).

```python
def converter_temperatura(celsius, escala="F"):
    escala = escala.upper()
    if escala == "F":
        return celsius * 9 / 5 + 32
    elif escala == "K":
        return celsius + 273.15
    else:
        raise ValueError("Escala inválida. Use 'F' ou 'K'.")


print(converter_temperatura(25))       # 77.0
print(converter_temperatura(25, "K"))  # 298.15
```

### Exercício 8.3
Retorna uma tupla com três valores (`min`, `max` e média aritmética) calculados a partir da lista de notas.

```python
def resumo_notas(notas):
    menor = min(notas)
    maior = max(notas)
    media = sum(notas) / len(notas)
    return menor, maior, media


menor, maior, media = resumo_notas([7.5, 8.0, 9.5, 6.0])
print(f"Menor: {menor} | Maior: {maior} | Média: {media:.2f}")
```

### Exercício 8.4
Limpa espaços com `.strip()`, capitaliza cada palavra com `.title()` e, se `sobrenome_primeiro=True`, reorganiza para `"Último, Primeiro"`.

```python
def formatar_nome(nome_completo, sobrenome_primeiro=False):
    partes = nome_completo.strip().title().split()
    if not partes:
        return ""
    if sobrenome_primeiro and len(partes) > 1:
        return f"{partes[-1]}, {partes[0]}"
    return " ".join(partes)


print(formatar_nome("  maria silva  "))
print(formatar_nome("  maria silva  ", sobrenome_primeiro=True))
```

---

## Capítulo 9

### Exercício 9.1
Separa as funções de cálculo geométrico no módulo `geometria.py` e as importa no arquivo `app.py`.

```python
# geometria.py
import math


def area_retangulo(largura, altura):
    return largura * altura


def area_circulo(raio):
    return math.pi * (raio ** 2)
```

```python
# app.py
from geometria import area_retangulo, area_circulo

print("Área do retângulo (5x3):", area_retangulo(5, 3))
print(f"Área do círculo (raio 4): {area_circulo(4):.2f}")
```

### Exercício 9.2
Usa `random.sample(range(1, 61), 6)` para sortear 6 números distintos e `sorted()` para exibi-los em ordem crescente.

```python
import random

numeros = sorted(random.sample(range(1, 61), 6))
print("Números sorteados:", numeros)
```

### Exercício 9.3
Calcula a diferença entre o dia 1º de janeiro do próximo ano e a data atual usando `datetime.date.today()`.

```python
from datetime import date

hoje = date.today()
proximo_ano_novo = date(hoje.year + 1, 1, 1)
dias_restantes = (proximo_ano_novo - hoje).days

print(f"Faltam {dias_restantes} dias para o próximo Ano Novo!")
```

### Exercício 9.4
Estrutura o pacote `validadores/` com `__init__.py` e `texto.py` (protegido por `if __name__ == "__main__":`) e o importa em `principal.py`.

```python
# validadores/__init__.py
from .texto import tem_tamanho_minimo
```

```python
# validadores/texto.py
def tem_tamanho_minimo(texto, minimo=8):
    return len(texto) >= minimo


if __name__ == "__main__":
    print(tem_tamanho_minimo("abc"))        # False
    print(tem_tamanho_minimo("python123"))  # True
```

```python
# principal.py
from validadores import tem_tamanho_minimo

senha = input("Digite uma senha: ")
if tem_tamanho_minimo(senha):
    print("Senha válida!")
else:
    print("Senha muito curta (mínimo 8 caracteres).")
```

---

## Capítulo 10

### Exercício 10.1
Usa um loop `while True` com `try/except ValueError` para repetir a pergunta até que o usuário digite um inteiro válido.

```python
while True:
    try:
        numero = int(input("Digite um número inteiro: "))
        break
    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros.")

print(f"Você digitou: {numero}")
```

### Exercício 10.2
Captura `ZeroDivisionError` e `TypeError` dentro de `dividir_seguro`, exibindo uma mensagem amigável e retornando `None`.

```python
def dividir_seguro(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Erro: não é possível dividir por zero.")
        return None
    except TypeError:
        print("Erro: os valores informados devem ser numéricos.")
        return None


print(dividir_seguro(10, 2))
print(dividir_seguro(10, 0))
print(dividir_seguro(10, "a"))
```

### Exercício 10.3
Tenta acessar `lista[indice]`, trata `IndexError` caso o índice não exista e usa `else` para confirmar a leitura bem-sucedida.

```python
def buscar_indice(lista, indice):
    try:
        elemento = lista[indice]
    except IndexError:
        print(f"Erro: índice {indice} fora dos limites da lista.")
        return None
    else:
        print("Leitura realizada com sucesso!")
        return elemento


frutas = ["maçã", "banana", "uva"]
print(buscar_indice(frutas, 1))
print(buscar_indice(frutas, 10))
```

### Exercício 10.4
Lança `ValueError` com `raise` para idades inválidas e testa a função em um bloco `try...except...finally`.

```python
def cadastrar_idade(idade):
    if idade < 0 or idade > 130:
        raise ValueError("A idade deve estar entre 0 e 130 anos.")
    print(f"Idade {idade} cadastrada com sucesso.")


try:
    cadastrar_idade(150)
except ValueError as erro:
    print(f"Falha no cadastro: {erro}")
finally:
    print("Operação de cadastro encerrada.")
```

---

## Capítulo 11

### Exercício 11.1
Abre `diario.txt` em modo escrita (`"w"`) com `with open()` e grava 3 frases digitadas pelo usuário, uma por linha.

```python
with open("diario.txt", "w", encoding="utf-8") as arquivo:
    for i in range(3):
        frase = input(f"Digite a {i + 1}ª frase: ")
        arquivo.write(frase + "\n")

print("Frases gravadas em diario.txt!")
```

### Exercício 11.2
Lê o arquivo de texto linha por linha, contando o total de linhas e somando a quantidade de palavras obtida com `.split()`.

```python
total_linhas = 0
total_palavras = 0

with open("diario.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        total_linhas += 1
        total_palavras += len(linha.split())

print(f"Linhas: {total_linhas}")
print(f"Palavras: {total_palavras}")
```

### Exercício 11.3
Usa `csv.DictReader` para ler `notas.csv` e filtra apenas os alunos cuja nota é maior ou igual a `7.0`.

```python
import csv

with open("notas.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)
    print("Alunos aprovados (nota >= 7.0):")
    for linha in leitor:
        if float(linha["nota"]) >= 7.0:
            print(f"- {linha['aluno']}: {linha['nota']}")
```

### Exercício 11.4
Salva o dicionário inicial em `config.json`, lê os dados de volta, altera o tema para `"claro"` e salva novamente.

```python
import json

config = {"tema": "escuro", "idioma": "pt-BR"}

with open("config.json", "w", encoding="utf-8") as arquivo:
    json.dump(config, arquivo, indent=4, ensure_ascii=False)

with open("config.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

dados["tema"] = "claro"

with open("config.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=4, ensure_ascii=False)

print("Configuração atualizada:", dados)
```

---

## Capítulo 12

### Exercício 12.1
Define a classe `Retangulo` com `__init__` e os métodos `area()` e `perimetro()`.

```python
class Retangulo:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        return self.largura * self.altura

    def perimetro(self):
        return 2 * (self.largura + self.altura)


ret = Retangulo(5, 3)
print("Área:", ret.area())
print("Perímetro:", ret.perimetro())
```

### Exercício 12.2
Encapsula `_celsius` na classe `Termometro`, validando no método `definir_temperatura` que o valor não seja inferior ao zero absoluto (`-273.15`).

```python
class Termometro:
    def __init__(self, celsius=0.0):
        self._celsius = 0.0
        self.definir_temperatura(celsius)

    def definir_temperatura(self, valor):
        if valor < -273.15:
            raise ValueError("Temperatura não pode ser menor que -273.15 °C.")
        self._celsius = valor

    def em_fahrenheit(self):
        return self._celsius * 9 / 5 + 32


t = Termometro(25)
print("Em Fahrenheit:", t.em_fahrenheit())
```

### Exercício 12.3
Implementa herança entre `Funcionario` e `Gerente`, usando `super().__init__()` e adicionando o método `salario_total()`.

```python
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def salario_total(self):
        return self.salario + self.bonus


gerente = Gerente("Ana", 8000.0, 2000.0)
print(f"Salário total de {gerente.nome}: R$ {gerente.salario_total():.2f}")
```

### Exercício 12.4
Sobrescreve o método especial `__str__` em `Funcionario` e `Gerente` para formatar a saída de `print(objeto)`.

```python
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def __str__(self):
        return f"Funcionário: {self.nome} | Salário: R$ {self.salario:.2f}"


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def salario_total(self):
        return self.salario + self.bonus

    def __str__(self):
        return (
            f"Gerente: {self.nome} | Salário: R$ {self.salario:.2f} "
            f"| Bônus: R$ {self.bonus:.2f} | Total: R$ {self.salario_total():.2f}"
        )


print(Funcionario("Carlos", 3500.0))
print(Gerente("Ana", 8000.0, 2000.0))
```

---

## Capítulo 13

### Exercício 13.1
Cria um DataFrame com 4 produtos e filtra apenas aqueles com `estoque < 10`.

```python
import pandas as pd

df = pd.DataFrame({
    "produto": ["Teclado", "Mouse", "Monitor", "Cabo HDMI"],
    "preco": [150.0, 80.0, 950.0, 35.0],
    "estoque": [12, 5, 3, 25],
})

estoque_baixo = df[df["estoque"] < 10]
print(estoque_baixo)
```

### Exercício 13.2
Adiciona a coluna calculada `valor_em_estoque` multiplicando as colunas `preco` e `estoque`.

```python
import pandas as pd

df = pd.DataFrame({
    "produto": ["Teclado", "Mouse", "Monitor", "Cabo HDMI"],
    "preco": [150.0, 80.0, 950.0, 35.0],
    "estoque": [12, 5, 3, 25],
})

df["valor_em_estoque"] = df["preco"] * df["estoque"]
print(df)
```

### Exercício 13.3
Agrupa os registros pela coluna `turma` usando `groupby("turma")` e calcula a média da coluna `nota`.

```python
import pandas as pd

df_alunos = pd.DataFrame({
    "turma": ["A", "A", "B", "B"],
    "aluno": ["Ana", "Bruno", "Carlos", "Diana"],
    "nota": [8.5, 7.5, 9.0, 6.0],
})

medias = df_alunos.groupby("turma")["nota"].mean()
print(medias)
```

### Exercício 13.4
Ordena o DataFrame de vendas pela coluna `valor` em ordem decrescente (`ascending=False`) e exibe os 3 primeiros com `.head(3)`.

```python
import pandas as pd

df_vendas = pd.DataFrame({
    "vendedor": ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"],
    "valor": [1200.0, 4500.0, 800.0, 3100.0, 2700.0],
})

top_3 = df_vendas.sort_values(by="valor", ascending=False).head(3)
print(top_3)
```

---

## Capítulo 14

### Exercício 14.1
Faz uma requisição GET para `https://quotes.toscrape.com/`, exibe o status HTTP e extrai o texto da tag `<title>` com `BeautifulSoup`.

```python
import requests
from bs4 import BeautifulSoup

resposta = requests.get("https://quotes.toscrape.com/", timeout=10)
print("Status HTTP:", resposta.status_code)

soup = BeautifulSoup(resposta.text, "html.parser")
print("Título da página:", soup.title.text.strip())
```

### Exercício 14.2
Seleciona todos os elementos `a.tag` e utiliza um conjunto (`set`) para exibir apenas as tags únicas encontradas na primeira página.

```python
import requests
from bs4 import BeautifulSoup

resposta = requests.get("https://quotes.toscrape.com/", timeout=10)
soup = BeautifulSoup(resposta.text, "html.parser")

tags_unicas = sorted({tag.text.strip() for tag in soup.select("a.tag")})
print("Tags únicas:", tags_unicas)
```

### Exercício 14.3
Extrai citações e autores da página, armazena em uma lista de dicionários e grava o resultado em `citacoes.json`.

```python
import json
import requests
from bs4 import BeautifulSoup

resposta = requests.get("https://quotes.toscrape.com/", timeout=10)
soup = BeautifulSoup(resposta.text, "html.parser")

citacoes = []
for bloco in soup.select("div.quote"):
    texto = bloco.select_one("span.text").text.strip()
    autor = bloco.select_one("small.author").text.strip()
    citacoes.append({"citacao": texto, "autor": autor})

with open("citacoes.json", "w", encoding="utf-8") as arquivo:
    json.dump(citacoes, arquivo, indent=4, ensure_ascii=False)

print(f"{len(citacoes)} citações salvas em citacoes.json.")
```

### Exercício 14.4
Implementa `baixar_pagina(url)` com cabeçalho `User-Agent`, tratamento de `requests.RequestException` e pausa de 1 segundo com `time.sleep(1)`.

```python
import time
import requests


def baixar_pagina(url):
    headers = {"User-Agent": "PythonLivroBot/1.0"}
    try:
        resposta = requests.get(url, headers=headers, timeout=10)
        resposta.raise_for_status()
        return resposta.text
    except requests.RequestException as erro:
        print(f"Erro ao acessar {url}: {erro}")
        return None
    finally:
        time.sleep(1)


html = baixar_pagina("https://quotes.toscrape.com/")
if html:
    print("Página baixada com sucesso! Tamanho:", len(html))
```

---

## Capítulo 15

### Exercício 15.1
Percorre a pasta informada com `pathlib.Path`, calcula o tamanho em MB (`st_size / (1024 * 1024)`) e exibe apenas arquivos maiores que 10 MB.

```python
from pathlib import Path

pasta = Path(input("Informe o caminho da pasta: "))

for item in pasta.iterdir():
    if item.is_file():
        tamanho_mb = item.stat().st_size / (1024 * 1024)
        if tamanho_mb > 10:
            print(f"{item.name}: {tamanho_mb:.2f} MB")
```

### Exercício 15.2
Organiza arquivos por extensão ignorando arquivos ocultos (`.name.startswith(".")`) e contabiliza quantos arquivos foram movidos para cada categoria.

```python
import shutil
from pathlib import Path

pasta = Path("arquivos_para_organizar")
contagem = {}

for item in pasta.iterdir():
    if not item.is_file() or item.name.startswith("."):
        continue

    ext = item.suffix.lower().lstrip(".") or "sem_extensao"
    destino_dir = pasta / ext
    destino_dir.mkdir(exist_ok=True)

    shutil.move(str(item), str(destino_dir / item.name))
    contagem[ext] = contagem.get(ext, 0) + 1

for categoria, total in contagem.items():
    print(f"{categoria}: {total} arquivo(s) movido(s)")
```

### Exercício 15.3
Executa `python --version` via `subprocess.run()` e grava a saída padrão com data e hora em `log_sistema.txt`.

```python
import subprocess
from datetime import datetime


def registrar_versao_python():
    resultado = subprocess.run(
        ["python", "--version"],
        capture_output=True,
        text=True,
        check=True,
    )
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    saida = resultado.stdout.strip() or resultado.stderr.strip()

    with open("log_sistema.txt", "a", encoding="utf-8") as log:
        log.write(f"[{agora}] {saida}\n")


registrar_versao_python()
print("Log registrado em log_sistema.txt.")
```

### Exercício 15.4
Usa `schedule` para verificar a cada 10 segundos se `gatilho.txt` existe; se existir, exibe a mensagem e o renomeia para `gatilho_processado.txt`.

```python
import time
from pathlib import Path
import schedule


def verificar_gatilho():
    gatilho = Path("gatilho.txt")
    if gatilho.exists():
        print("Gatilho detectado!")
        gatilho.rename("gatilho_processado.txt")


schedule.every(10).seconds.do(verificar_gatilho)

while True:
    schedule.run_pending()
    time.sleep(1)
```

---

## Capítulo 16

### Exercício 16.1
Cria uma aplicação Flask com rota dinâmica `/saudacao/<nome>` e rota `/dobro/<int:numero>` retornando JSON via `jsonify`.

```python
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/saudacao/<nome>")
def saudacao(nome):
    return f"Olá, {nome}! Bem-vindo ao Flask."


@app.route("/dobro/<int:numero>")
def dobro(numero):
    return jsonify({"numero": numero, "dobro": numero * 2})


if __name__ == "__main__":
    app.run(debug=True)
```

### Exercício 16.2
Renderiza o template `contato.html` em `GET` e exibe uma confirmação personalizada com os dados enviados via `POST`.

```python
# app.py
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/contato", methods=["GET", "POST"])
def contato():
    if request.method == "POST":
        nome = request.form.get("nome", "")
        mensagem = request.form.get("mensagem", "")
        return f"Obrigado, {nome}! Sua mensagem foi recebida: {mensagem}"
    return render_template("contato.html")
```

```html
<!-- templates/contato.html -->
<form method="POST">
    <input type="text" name="nome" placeholder="Seu nome" required>
    <textarea name="mensagem" placeholder="Sua mensagem" required></textarea>
    <button type="submit">Enviar</button>
</form>
```

### Exercício 16.3
Adiciona a rota `DELETE /tarefas/<int:tarefa_id>` removendo a tarefa correspondente e retornando `200` ou `404`.

```python
from flask import Flask, jsonify

app = Flask(__name__)
tarefas = [
    {"id": 1, "titulo": "Estudar Flask", "concluida": False},
    {"id": 2, "titulo": "Criar API", "concluida": True},
]


@app.route("/tarefas/<int:tarefa_id>", methods=["DELETE"])
def remover_tarefa(tarefa_id):
    for i, tarefa in enumerate(tarefas):
        if tarefa["id"] == tarefa_id:
            tarefas.pop(i)
            return jsonify({"mensagem": "Tarefa removida com sucesso."}), 200
    return jsonify({"erro": "Tarefa não encontrada."}), 404
```

### Exercício 16.4
Lê o parâmetro de *query string* `concluida` com `request.args.get("concluida")` para filtrar as tarefas retornadas em `GET /tarefas`.

```python
from flask import Flask, jsonify, request

app = Flask(__name__)
tarefas = [
    {"id": 1, "titulo": "Estudar Flask", "concluida": False},
    {"id": 2, "titulo": "Criar API", "concluida": True},
]


@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    filtro = request.args.get("concluida")
    if filtro is not None:
        status = filtro.lower() == "true"
        filtradas = [t for t in tarefas if t["concluida"] == status]
        return jsonify(filtradas)
    return jsonify(tarefas)
```

---

## Capítulo 17

### Exercício 17.1
Define o modelo `Livro` no arquivo `models.py` do app Django com os campos solicitados.

```python
# models.py
from django.db import models


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    ano_publicacao = models.IntegerField()
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo
```

### Exercício 17.2
Registra o modelo `Livro` no painel administrativo do Django usando `@admin.register(Livro)` e `list_display`.

```python
# admin.py
from django.contrib import admin
from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "disponivel")
```

### Exercício 17.3
Cria a *view* `livros_por_autor` filtrando com `autor__icontains=autor` e enviando os dados para o template.

```python
# views.py
from django.shortcuts import render
from .models import Livro


def livros_por_autor(request, autor):
    livros = Livro.objects.filter(autor__icontains=autor)
    return render(request, "livros/por_autor.html", {"livros": livros, "autor": autor})
```

### Exercício 17.4
Implementa a busca simples via `request.GET.get("q", "")` para filtrar registros cujo título contenha o termo pesquisado.

```python
# views.py
from django.shortcuts import render
from .models import Livro


def lista_livros(request):
    termo = request.GET.get("q", "").strip()
    livros = Livro.objects.filter(titulo__icontains=termo) if termo else Livro.objects.all()
    return render(request, "livros/lista.html", {"livros": livros, "q": termo})
```

---

## Capítulo 18

### Exercício 18.1
Implementa `eh_palindromo(texto)` removendo espaços e convertendo para minúsculas, acompanhada de 3 testes com `unittest.TestCase`.

```python
import unittest


def eh_palindromo(texto):
    limpo = texto.replace(" ", "").lower()
    return limpo == limpo[::-1]


class TestPalindromo(unittest.TestCase):
    def test_palavra_simples(self):
        self.assertTrue(eh_palindromo("arara"))

    def test_frase_com_espacos_e_maiusculas(self):
        self.assertTrue(eh_palindromo("Ame a ema"))

    def test_nao_palindromo(self):
        self.assertFalse(eh_palindromo("python"))


if __name__ == "__main__":
    unittest.main()
```

### Exercício 18.2
Converte os testes para `pytest` utilizando `@pytest.mark.parametrize`.

```python
import pytest


def eh_palindromo(texto):
    limpo = texto.replace(" ", "").lower()
    return limpo == limpo[::-1]


@pytest.mark.parametrize("texto, esperado", [
    ("arara", True),
    ("Ame a ema", True),
    ("python", False),
])
def test_eh_palindromo(texto, esperado):
    assert eh_palindromo(texto) is esperado
```

### Exercício 18.3
Define uma *fixture* `usuario` no `pytest` e cria dois testes independentes para validar maioridade e status ativo.

```python
import pytest


@pytest.fixture
def usuario():
    return {"nome": "Lucas", "idade": 25, "ativo": True}


def test_usuario_maior_de_idade(usuario):
    assert usuario["idade"] >= 18


def test_usuario_esta_ativo(usuario):
    assert usuario["ativo"] is True
```

### Exercício 18.4
Implementa `dividir(a, b)` lançando `ZeroDivisionError` quando `b == 0` e valida a exceção com `pytest.raises`.

```python
import pytest


def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b


def test_dividir_por_zero():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)
```

---

## Capítulo 19

### Exercício 19.1
Comandos para criar a pasta `projeto_teste`, inicializar o ambiente virtual `.venv`, ativá-lo e confirmar o caminho do Python em uso.

```bash
# Linux / macOS
mkdir projeto_teste
cd projeto_teste
python3 -m venv .venv
source .venv/bin/activate
which python
```

```powershell
# Windows (PowerShell)
mkdir projeto_teste
cd projeto_teste
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Get-Command python
```

### Exercício 19.2
Com o ambiente virtual ativo, instala o pacote `requests`, exporta as dependências para `requirements.txt` e exibe o conteúdo gerado.

```bash
pip install requests
pip freeze > requirements.txt
cat requirements.txt
```

### Exercício 19.3
Cria um segundo ambiente virtual `.venv2`, ativa-o, instala as dependências a partir de `requirements.txt` e verifica os pacotes instalados com `pip list`.

```bash
python -m venv .venv2
source .venv2/bin/activate  # No Windows PowerShell: .\.venv2\Scripts\Activate.ps1
pip install -r requirements.txt
pip list
```

### Exercício 19.4
Arquivo `.gitignore` padrão para projetos Python, ignorando ambientes virtuais, cache de bytecode e arquivos `.pyc`.

```text
# .gitignore
.venv/
__pycache__/
*.pyc
```

---

## Capítulo 20

### Exercício 20.1
Reescreve a função seguindo a PEP 8, com nomes descritivos, *Type Hints* e *docstring*.

```python
def calcular_preco_com_desconto(preco_unitario: float, quantidade: float) -> float:
    """Calcula o valor total da compra aplicando 10% de desconto."""
    return preco_unitario * quantidade * 0.9
```

### Exercício 20.2
Lê `APP_ENV` e `DEBUG_MODE` de variáveis de ambiente com valores padrão seguros (`"producao"` e `False`).

```python
# config.py
import os

APP_ENV = os.getenv("APP_ENV", "producao")
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"
```

### Exercício 20.3
Estrutura de pastas recomendada para o projeto `meu_sistema`.

```text
meu_sistema/
├── meu_sistema/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_main.py
├── .gitignore
├── README.md
└── requirements.txt
```

### Exercício 20.4
Exemplo de `README.md` profissional para um projeto de organizador de arquivos em Python.

```markdown
# Organizador de Arquivos

Script em Python para organizar automaticamente arquivos de uma pasta em subpastas por extensão.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Uso

```bash
python organizador.py
```
```
