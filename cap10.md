<div class="page-break"></div>

# Capítulo 10: Tratamento de Erros com `try` e `except` – Escrevendo Programas Robustos

Mesmo o código mais bem escrito vai enfrentar o mundo real: um usuário digita letras onde deveria haver um número, um arquivo esperado foi movido de pasta ou a conexão com a internet cai no meio de uma requisição. Se você não se preparar para esses imprevistos, o programa **quebra abruptamente** com um *traceback* assustador. A solução profissional é usar o **tratamento de exceções**.

## O que é uma exceção?

Em Python, um **erro que acontece durante a execução** do programa é chamado de **exceção**. Quando uma exceção não é tratada, o Python interrompe o programa imediatamente e exibe o rastro do erro.

```python
numero = int(input("Digite um número: "))
```

Se o usuário digitar `"abc"`, o Python lança uma exceção `ValueError`:

```text
ValueError: invalid literal for int() with base 10: 'abc'
```

Nosso objetivo é **capturar** essa exceção e responder de forma controlada.

## A estrutura `try...except`

O bloco `try` envolve o código "arriscado", enquanto o `except` define o plano de contingência caso o erro especificado aconteça.

<p class="legenda"><strong>Listagem 10.1:</strong> Capturando entrada inválida com <code>try...except</code></p>

```python
try:
    idade = int(input("Digite sua idade: "))
    print(f"Você tem {idade} anos.")
except ValueError:
    print("Erro: por favor, digite um número inteiro válido.")
```

Agora, mesmo que o usuário digite `"vinte"`, o programa exibe uma mensagem clara e continua funcionando sem travar.

## Tratando múltiplos tipos de erro

Um mesmo bloco `try` pode falhar por motivos diferentes. Você pode encadear vários blocos `except` para tratar cada cenário de forma específica:

<p class="legenda"><strong>Listagem 10.2:</strong> Tratando múltiplos tipos de exceção</p>

```python
try:
    num = int(input("Digite um número: "))
    resultado = 10 / num
    print(f"10 dividido por {num} é {resultado}")
except ValueError:
    print("Erro: valor inválido. Digite um número inteiro.")
except ZeroDivisionError:
    print("Erro: divisão por zero não é permitida!")
```

<div class="callout callout-dica"><strong>Dica:</strong> Sempre capture as exceções <strong>mais específicas</strong> antes das genéricas. Assim você sabe exatamente o que falhou e pode orientar o usuário corretamente.</div>

## O bloco `else` (opcional)

O bloco `else` só é executado **se nenhuma exceção ocorrer** dentro do `try`. Isso mantém o `try` enxuto, contendo apenas a linha que realmente pode falhar:

<p class="legenda"><strong>Listagem 10.3:</strong> Usando <code>else</code> para separar o código sem erro</p>

```python
try:
    arquivo = open("dados.txt", "r", encoding="utf-8")
except FileNotFoundError:
    print("Arquivo não encontrado.")
else:
    print("Arquivo aberto com sucesso!")
    conteudo = arquivo.read()
    arquivo.close()
```

## O bloco `finally` (opcional)

O bloco `finally` **sempre é executado**, tenha ocorrido erro ou não. Ele é ideal para liberar recursos (fechar conexões de banco de dados, arquivos ou sessões de rede):

<p class="legenda"><strong>Listagem 10.4:</strong> Garantindo limpeza de recursos com <code>finally</code></p>

```python
arquivo = None
try:
    arquivo = open("dados.txt", "r", encoding="utf-8")
    print(arquivo.read())
except FileNotFoundError:
    print("Arquivo não existe.")
finally:
    if arquivo:
        arquivo.close()
        print("Arquivo fechado.")
```

## Capturando a exceção em uma variável

Usando `as e`, você acessa a mensagem original da exceção para registrar em logs ou exibir detalhes úteis:

```python
try:
    resultado = 10 / 0
except ZeroDivisionError as e:
    print(f"Ocorreu um erro: {e}")
```

Saída:

```text
Ocorreu um erro: division by zero
```

## Lançando suas próprias exceções com `raise`

Você também pode **forçar** uma exceção quando uma regra de negócio for violada, usando `raise`:

<p class="legenda"><strong>Listagem 10.5:</strong> Validando argumentos com <code>raise</code></p>

```python
def dividir(a, b):
    if b == 0:
        raise ValueError("O divisor não pode ser zero!")
    return a / b

try:
    print(dividir(10, 0))
except ValueError as e:
    print("Erro personalizado:", e)
```

## Boas práticas no tratamento de erros

1. **Nunca use `except:` vazio (bare except):** capturar tudo sem especificar o tipo esconde bugs reais e até impede o `Ctrl + C` de funcionar.
   ```python
   # Ruim: esconde qualquer erro
   # except:
   #     print("Algo deu errado")

   # Bom: explícito e seguro
   except ValueError:
       print("Valor inválido")
   ```
2. **Escreva mensagens acionáveis:** diga ao usuário o que ele precisa corrigir.
3. **Registre erros em logs** em sistemas maiores para facilitar a investigação posterior.

## Exemplo final: Calculadora robusta

<p class="legenda"><strong>Listagem 10.6:</strong> Calculadora com tratamento completo de exceções</p>

```python
def calculadora():
    try:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
        operacao = input("Escolha a operação (+, -, *, /): ")

        if operacao == "+":
            resultado = a + b
        elif operacao == "-":
            resultado = a - b
        elif operacao == "*":
            resultado = a * b
        elif operacao == "/":
            if b == 0:
                raise ZeroDivisionError("Divisão por zero não permitida.")
            resultado = a / b
        else:
            raise ValueError("Operação inválida.")

        print(f"Resultado: {resultado}")

    except ValueError as e:
        if "could not convert" in str(e):
            print("Erro: digite números válidos.")
        else:
            print(f"Erro: {e}")
    except ZeroDivisionError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")

calculadora()
```

## Parabéns!

Você concluiu os **10 capítulos fundamentais de Python**! Agora você domina variáveis, entrada/saída, condicionais, loops, coleções, funções, módulos e tratamento de erros.

## E agora?

- **Pratique:** reescreva os exemplos e crie pequenos scripts para automatizar tarefas do seu dia a dia.
- **Aprofunde-se:** nos próximos capítulos vamos explorar **arquivos**, **orientação a objetos**, **Ciência de Dados com Pandas**, **Web Scraping**, **Web com Flask/Django**, **Testes** e **Boas Práticas**.

## Estudo de Caso Guiado: Validador Resiliente de Transferência Bancária

Em um sistema financeiro, uma transferência não pode quebrar o programa caso o usuário digite um valor inválido, tente transferir um valor negativo ou não tenha saldo suficiente. Vamos construir uma função robusta usando `try`, `except`, `else` e `raise`.

- **Passo 1:** Criar a função `transferir(saldo, valor)` que valide com `raise ValueError` se o valor é positivo e se há saldo suficiente.
- **Passo 2:** Criar um bloco interativo com `try...except` que converta a entrada do usuário para `float`, capture erros de digitação (`ValueError`) e exiba o novo saldo apenas no bloco `else`.

<p class="legenda"><strong>Listagem 10.7:</strong> Simulação de transferência bancária com tratamento de exceções</p>

```python
def transferir(saldo, valor):
    """Realiza uma transferência validando valor positivo e saldo disponível."""
    if valor <= 0:
        raise ValueError("O valor da transferência deve ser maior que zero.")
    if valor > saldo:
        raise ValueError("Saldo insuficiente para realizar a transferência.")
    return saldo - valor


saldo_atual = 1000.0
entradas_teste = ["abc", "-50", "1500", "250"]

for entrada in entradas_teste:
    print(f"Tentando transferir: {entrada}")
    try:
        valor = float(entrada)
        novo_saldo = transferir(saldo_atual, valor)
    except ValueError as erro:
        print(f"Erro na operação: {erro}")
    else:
        saldo_atual = novo_saldo
        print(f"Transferência concluída! Novo saldo: R$ {saldo_atual:.2f}")
    finally:
        print("-" * 40)
```

Saída esperada:

```text
Tentando transferir: abc
Erro na operação: could not convert string to float: 'abc'
----------------------------------------
Tentando transferir: -50
Erro na operação: O valor da transferência deve ser maior que zero.
----------------------------------------
Tentando transferir: 1500
Erro na operação: Saldo insuficiente para realizar a transferência.
----------------------------------------
Tentando transferir: 250
Transferência concluída! Novo saldo: R$ 750.00
----------------------------------------
```

## Exercícios Propostos

1. Escreva um programa que peça um número inteiro ao usuário e trate `ValueError` caso ele digite letras, repetindo a pergunta até receber um inteiro válido.
2. Crie uma função `dividir_seguro(a, b)` que retorne o resultado de `a / b`, mas trate `ZeroDivisionError` e `TypeError` retornando `None` e exibindo uma mensagem amigável.
3. Implemente uma função `buscar_indice(lista, indice)` que tente retornar o elemento na posição informada, tratando `IndexError` caso o índice não exista e usando `else` para confirmar o sucesso da leitura.
4. Crie uma função `cadastrar_idade(idade)` que lance (`raise`) um `ValueError` se a idade for menor que 0 ou maior que 130, e teste-a dentro de um bloco `try...except...finally`.

**Próximo capítulo veremos:** **Trabalhando com Arquivos – Lendo, Escrevendo e Gerenciando Dados em Disco**.
