<div class="page-break"></div>

# Capítulo 8: Funções – Reutilizando e Organizando Seu Código

À medida que seus programas crescem, copiar e colar o mesmo trecho de código em vários lugares se torna uma receita para o caos: se você precisar corrigir um cálculo, terá que caçar e alterar cada cópia manualmente. A solução elegante para isso são as **funções**: blocos nomeados de código que encapsulam uma tarefa específica e podem ser **chamados** sempre que necessário.

## O que é uma função?

Pense em uma função como uma pequena máquina especializada dentro do seu programa:

- Ela tem um **nome** claro que descreve o que faz;
- Pode receber **entradas** (chamadas de *parâmetros* ou *argumentos*);
- Processa essas entradas e pode **devolver** um resultado (`return`);
- Pode ser **reutilizada** quantas vezes você quiser, em qualquer parte do projeto.

## Definindo uma função com `def`

Usamos a palavra-chave `def` (de *define*) para criar uma função. Note que definir uma função apenas a registra na memória; o código dentro dela só roda quando você a **chama**.

<p class="legenda"><strong>Listagem 8.1:</strong> Definindo e chamando uma função simples</p>

```python
def saudacao():
    print("Olá! Bem-vindo ao Python.")

# Chamando a função
saudacao()
saudacao()
```

Saída:

```text
Olá! Bem-vindo ao Python.
Olá! Bem-vindo ao Python.
```

## Funções com parâmetros

Parâmetros funcionam como variáveis especiais que recebem valores no momento em que a função é chamada, tornando-a flexível para trabalhar com dados diferentes:

<p class="legenda"><strong>Listagem 8.2:</strong> Função com um parâmetro</p>

```python
def saudacao_personalizada(nome):
    print(f"Olá, {nome}! Seja bem-vindo(a).")

saudacao_personalizada("Carlos")
saudacao_personalizada("Diana")
```

Saída:

```text
Olá, Carlos! Seja bem-vindo(a).
Olá, Diana! Seja bem-vindo(a).
```

### Múltiplos parâmetros:

Você pode passar quantos parâmetros precisar, separados por vírgula. Também é possível passar argumentos **nomeados** (ex.: `somar(b=3, a=5)`), o que aumenta a clareza em funções com muitos parâmetros.

```python
def somar(a, b):
    resultado = a + b
    print(f"A soma de {a} e {b} é {resultado}.")

somar(5, 3)   # A soma de 5 e 3 é 8.
```

## Retornando valores com `return`

Exibir algo com `print()` mostra o texto na tela, mas não entrega o valor para o restante do programa continuar calculando. Para que uma função **devolva** um resultado reutilizável, usamos `return`:

<p class="legenda"><strong>Listagem 8.3:</strong> Retornando valores com <code>return</code></p>

```python
def multiplicar(x, y):
    return x * y

produto = multiplicar(4, 7)
print(f"O produto é {produto}.")  # O produto é 28.
```

Assim que o Python encontra um `return`, a função **encerra imediatamente** e entrega o valor. Por isso, você pode usar `return` para sair cedo de uma função:

```python
def verificar_par(numero):
    return numero % 2 == 0

print(verificar_par(10))  # True
print(verificar_par(7))   # False
```

<div class="callout callout-dica"><strong>Dica:</strong> Se uma função não tiver <code>return</code> (ou tiver apenas <code>return</code> vazio), ela retorna <code>None</code> automaticamente.</div>

## Parâmetros com valores padrão

Você pode definir um **valor padrão** (*default*) para um parâmetro. Se quem chamar a função não informar esse argumento, o Python usa o valor padrão:

<p class="legenda"><strong>Listagem 8.4:</strong> Parâmetros com valores padrão</p>

```python
def repetir_mensagem(mensagem, vezes=1):
    for i in range(vezes):
        print(mensagem)

repetir_mensagem("Oi!")     # imprime 1 vez (usa o padrão vezes=1)
repetir_mensagem("Oi!", 3)  # imprime 3 vezes
```

<div class="callout callout-atencao"><strong>Atenção:</strong> Na definição da função, todos os parâmetros <strong>com</strong> valor padrão devem vir <strong>depois</strong> dos parâmetros obrigatórios (sem padrão).</div>

## Escopo de variáveis

O **escopo** define onde uma variável existe e pode ser acessada:

- **Variáveis locais:** criadas dentro de uma função; nascem quando a função começa e desaparecem quando ela termina.
- **Variáveis globais:** criadas fora de qualquer função; podem ser lidas em todo o arquivo.

<p class="legenda"><strong>Listagem 8.5:</strong> Diferença entre escopo local e global</p>

```python
nome = "Global"  # variável global

def minha_funcao():
    nome = "Local"  # variável local (não altera a global!)
    print(nome)

minha_funcao()   # Local
print(nome)      # Global
```

<div class="callout callout-erro"><strong>Erro comum:</strong> Evite modificar variáveis globais dentro de funções usando a palavra-chave <code>global</code>. Isso cria dependências ocultas e dificulta a depuração. Prefira sempre passar dados por parâmetros e devolver resultados com <code>return</code>.</div>

## Boas práticas com funções

1. **Dê nomes que indiquem ação:** `calcular_media()` ou `enviar_email()` são muito melhores que `calc()` ou `processar()`.
2. **Responsabilidade única:** cada função deve fazer uma coisa bem feita. Se ela precisa de "e" no nome (ex.: `validar_e_salvar_e_enviar`), provavelmente deve ser dividida.
3. **Mantenha-as curtas:** funções com 5 a 25 linhas são fáceis de ler, testar e reutilizar.
4. **Documente com docstrings:** use aspas triplas logo abaixo do `def` para explicar o que a função faz, seus parâmetros e seu retorno:

<p class="legenda"><strong>Listagem 8.6:</strong> Documentando uma função com docstring</p>

```python
def dividir(a, b):
    """
    Divide dois números e retorna o resultado.
    Se b for zero, retorna None.
    """
    if b == 0:
        return None
    return a / b
```

Você pode consultar essa documentação a qualquer momento com `help(dividir)`.

## Exemplo prático: Calculadora modular

<p class="legenda"><strong>Listagem 8.7:</strong> Calculadora organizada em funções</p>

```python
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def exibir_menu():
    print("\n=== Calculadora ===")
    print("1. Somar")
    print("2. Subtrair")
    print("0. Sair")

while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        break
    elif opcao in ("1", "2"):
        x = float(input("Digite o primeiro número: "))
        y = float(input("Digite o segundo número: "))

        if opcao == "1":
            print("Resultado:", somar(x, y))
        else:
            print("Resultado:", subtrair(x, y))
    else:
        print("Opção inválida!")
```

### Desafio rápido do Capítulo 8

Crie uma função `calcular_desconto(preco, percentual=10)` que receba o preço de um produto e um percentual de desconto (com padrão de 10%) e **retorne** o valor final com desconto. Teste-a chamando com um e com dois argumentos.

## Estudo de Caso Guiado: Calculadora de Folha de Pagamento Modular

Uma pequena empresa precisa calcular o salário líquido de seus funcionários considerando horas trabalhadas, valor da hora, bônus opcional e desconto de impostos. Em vez de repetir fórmulas em vários trechos do código, vamos decompor o problema em funções pequenas e reutilizáveis.

- **Passo 1:** Criar uma função `calcular_salario_bruto(horas, valor_hora, bonus=0)` que retorne o total bruto.
- **Passo 2:** Criar uma função `calcular_imposto(salario_bruto)` que aplique 8% para salários até R\$ 2.500,00 e 15% acima desse valor.
- **Passo 3:** Criar uma função principal `gerar_holerite(nome, horas, valor_hora, bonus=0)` que integre os cálculos e exiba o resumo formatado.

<p class="legenda"><strong>Listagem 8.8:</strong> Sistema modular de cálculo de folha de pagamento</p>

```python
def calcular_salario_bruto(horas, valor_hora, bonus=0.0):
    """Calcula o salário bruto somando horas trabalhadas e bônus opcional."""
    return (horas * valor_hora) + bonus


def calcular_imposto(salario_bruto):
    """Aplica alíquota de 8% até R$ 2.500,00 ou 15% acima desse valor."""
    if salario_bruto <= 2500.0:
        return salario_bruto * 0.08
    return salario_bruto * 0.15


def gerar_holerite(nome, horas, valor_hora, bonus=0.0):
    """Gera e exibe o resumo salarial completo de um colaborador."""
    bruto = calcular_salario_bruto(horas, valor_hora, bonus)
    imposto = calcular_imposto(bruto)
    liquido = bruto - imposto

    print(f"=== Holerite: {nome} ===")
    print(f"Salário Bruto:   R$ {bruto:.2f}")
    print(f"Imposto Retido:  R$ {imposto:.2f}")
    print(f"Salário Líquido: R$ {liquido:.2f}\n")


# Testando o sistema com dois colaboradores
gerar_holerite("Ana Silva", 160, 20.0, bonus=300.0)
gerar_holerite("Carlos Souza", 120, 18.0)
```

Saída esperada:

```text
=== Holerite: Ana Silva ===
Salário Bruto:   R$ 3500.00
Imposto Retido:  R$ 525.00
Salário Líquido: R$ 2975.00

=== Holerite: Carlos Souza ===
Salário Bruto:   R$ 2160.00
Imposto Retido:  R$ 172.80
Salário Líquido: R$ 1987.20
```

## Exercícios Propostos

1. Escreva uma função `eh_par(numero)` que receba um número inteiro e retorne `True` se ele for par ou `False` caso contrário.
2. Crie uma função `converter_temperatura(celsius, escala="F")` que converta uma temperatura em Celsius para Fahrenheit (`"F"`) ou Kelvin (`"K"`), usando `"F"` como padrão.
3. Implemente uma função `resumo_notas(notas)` que receba uma lista de números e retorne três valores: a menor nota, a maior nota e a média aritmética.
4. Desenvolva uma função `formatar_nome(nome_completo, sobrenome_primeiro=False)` que remova espaços extras nas pontas, capitalize cada palavra e, se `sobrenome_primeiro=True`, retorne no formato `"Último, Primeiro"`.

**Próximo capítulo veremos:** **Módulos e Pacotes – Reutilizando Código de Outros Programadores e Organizando Seus Projetos**. Vamos aprender a usar bibliotecas do Python e a dividir seu código em vários arquivos!
