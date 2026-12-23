<div class="page-break"></div>

# Capítulo 9: Módulos e Pacotes – Reutilizando Código e Organizando Projetos

Colocar um programa inteiro de 2.000 linhas em um único arquivo `.py` torna qualquer manutenção lenta e confusa. Além disso, você não precisa programar tudo do zero: o Python conta com uma biblioteca padrão gigantesca e um ecossistema com centenas de milhares de pacotes prontos. Tudo isso é organizado por meio de **módulos** e **pacotes**.

## O que é um módulo?

Um **módulo** é simplesmente **qualquer arquivo Python** (`.py`) que contém funções, classes ou variáveis reutilizáveis. Se você criar um arquivo chamado `matematica.py`, o nome do módulo será `matematica`.

<p class="legenda"><strong>Listagem 9.1:</strong> Criando um módulo próprio (<code>matematica.py</code>)</p>

```python
# matematica.py
def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b
```

## Importando módulos

Para utilizar o conteúdo de um módulo em outro arquivo (como `main.py` na mesma pasta), usamos a instrução `import`.

### 1. Importar o módulo inteiro

```python
# main.py
import matematica

resultado = matematica.somar(5, 3)
print(resultado)  # 8
```

### 2. Importar funções específicas

```python
from matematica import somar, multiplicar

print(somar(2, 4))        # 6
print(multiplicar(3, 7))  # 21
```

### 3. Dar um apelido (*alias*) ao módulo

```python
import matematica as mat

print(mat.somar(10, 2))  # 12
```

<div class="callout callout-dica"><strong>Dica:</strong> Usar apelidos curtos é uma convenção muito forte na comunidade de dados e web, como <code>import pandas as pd</code> e <code>import numpy as np</code>. Evite <code>from modulo import *</code>, pois isso polui o escopo atual e dificulta saber de onde veio cada função.</div>

## Módulos da biblioteca padrão

O Python segue a filosofia *"Batteries Included"* (baterias inclusas): ele já vem instalado com centenas de módulos testados e prontos para uso:

- `math`: funções matemáticas avançadas (`sqrt`, `ceil`, `floor`, `pi`).
- `random`: geração de números aleatórios e sorteios.
- `datetime`: manipulação precisa de datas, horas e intervalos.
- `os` e `pathlib`: interação com arquivos, pastas e sistema operacional.

<p class="legenda"><strong>Listagem 9.2:</strong> Sorteios e números aleatórios com <code>random</code></p>

```python
import random

numero_aleatorio = random.randint(1, 10)  # inteiro entre 1 e 10
print(f"Seu número da sorte é: {numero_aleatorio}")

cores = ["vermelho", "verde", "azul"]
escolhida = random.choice(cores)
print(f"Cor sorteada: {escolhida}")
```

<p class="legenda"><strong>Listagem 9.3:</strong> Formatando data e hora atual com <code>datetime</code></p>

```python
from datetime import datetime

agora = datetime.now()
print("Data e hora atual:", agora.strftime("%d/%m/%Y %H:%M"))
```

## O que é um pacote?

Quando um projeto cresce, vários módulos relacionados são agrupados dentro de uma pasta chamada **pacote**. Tradicionalmente, essa pasta contém um arquivo `__init__.py` (que pode estar vazio) para indicar ao Python que ela é um pacote importável.

```text
meu_projeto/
├── main.py
└── utils/
    ├── __init__.py
    ├── matematica.py
    └── strings.py
```

Com essa estrutura, você importa módulos de dentro do pacote usando notação de ponto:

```python
# main.py
from utils.matematica import somar
from utils.strings import inverter

print(somar(2, 3))          # 5
print(inverter("Python"))   # nohtyP
```

## Instalando pacotes de terceiros (com `pip`)

Além da biblioteca padrão, o **PyPI** (Python Package Index) hospeda bibliotecas criadas pela comunidade mundial. Para instalá-las, usamos o **`pip`** diretamente no terminal:

```bash
pip install requests
```

Após a instalação, você pode importar a biblioteca normalmente no seu código:

<p class="legenda"><strong>Listagem 9.4:</strong> Fazendo uma requisição HTTP com o pacote <code>requests</code></p>

```python
import requests

resposta = requests.get("https://api.github.com")
print(resposta.status_code)  # 200 indica sucesso
```

<div class="callout callout-atencao"><strong>Atenção:</strong> Em projetos profissionais, sempre instale pacotes de terceiros dentro de um <strong>ambiente virtual</strong> (<code>venv</code>), como veremos em detalhes no Capítulo 19, para evitar conflitos de versão entre projetos.</div>

## Criando seu próprio módulo – boas práticas

1. **Separe responsabilidades:** dê um tema claro a cada arquivo (ex.: `validacao.py`, `relatorios.py`).
2. **Proteja o código de teste com `if __name__ == "__main__":`:** quando um módulo é importado, todo código solto no topo do arquivo é executado. Para que testes locais só rodem quando você executar aquele arquivo diretamente, use o bloco abaixo:

<p class="legenda"><strong>Listagem 9.5:</strong> Protegendo testes locais com <code>__name__ == "__main__"</code></p>

```python
# matematica.py
def somar(a, b):
    return a + b

if __name__ == "__main__":
    # Só executa ao rodar: python matematica.py
    print("Teste:", somar(1, 2))
```

## Exemplo prático: Projeto organizado

```text
conversor_temp/
├── main.py
└── conversoes/
    ├── __init__.py
    └── temperatura.py
```

<p class="legenda"><strong>Listagem 9.6:</strong> Módulo de conversão (<code>conversoes/temperatura.py</code>)</p>

```python
def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5 / 9
```

<p class="legenda"><strong>Listagem 9.7:</strong> Arquivo principal (<code>main.py</code>)</p>

```python
from conversoes.temperatura import celsius_para_fahrenheit

c = float(input("Digite a temperatura em °C: "))
f = celsius_para_fahrenheit(c)
print(f"{c}°C = {f:.1f}°F")
```

### Desafio rápido do Capítulo 9

Crie um módulo `dados.py` com uma função `lancar_dado()` que use `random.randint(1, 6)` para retornar o resultado de um dado de 6 lados. Em seguida, crie um `jogo.py` que importe essa função e simule 3 lançamentos seguidos.

## Estudo de Caso Guiado: Gerador de Senhas e Registro de Auditoria

Em sistemas corporativos, é comum gerar senhas aleatórias seguras e registrar a data/hora exata da criação para fins de auditoria. Vamos resolver esse cenário combinando os módulos padrão `random`, `string` e `datetime`.

- **Passo 1:** Importar `random`, `string` e `datetime`.
- **Passo 2:** Criar uma função `gerar_senha(tamanho=12)` que sorteie caracteres dentre letras, dígitos e símbolos.
- **Passo 3:** Registrar o carimbo de data/hora (`timestamp`) formatado no padrão brasileiro ao gerar cada senha.

<p class="legenda"><strong>Listagem 9.8:</strong> Gerador de senhas com registro de data e hora</p>

```python
import random
import string
from datetime import datetime


def gerar_senha(tamanho=12):
    """Gera uma senha aleatória contendo letras, números e símbolos."""
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    senha = "".join(random.choice(caracteres) for _ in range(tamanho))
    return senha


def registrar_auditoria(usuario, tamanho=12):
    """Gera a senha e exibe o log com data e hora atuais."""
    senha = gerar_senha(tamanho)
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print(f"[{agora}] Usuário: {usuario} | Senha gerada: {senha}")


if __name__ == "__main__":
    registrar_auditoria("maria.oliveira", 10)
    registrar_auditoria("joao.santos", 14)
```

Saída esperada (os caracteres da senha e o horário variam a cada execução):

```text
[23/12/2026 11:45:10] Usuário: maria.oliveira | Senha gerada: k9@Lp2#xQ1
[23/12/2026 11:45:10] Usuário: joao.santos | Senha gerada: R7$mN4!vZ8&bW3
```

## Exercícios Propostos

1. Crie um módulo `geometria.py` com as funções `area_retangulo(largura, altura)` e `area_circulo(raio)` (usando `math.pi`). Em outro arquivo `app.py`, importe e teste ambas as funções.
2. Escreva um script que use o módulo `random` para sortear 6 números distintos entre 1 e 60 (como um jogo de loteria) e exiba-os em ordem crescente.
3. Utilize o módulo `datetime` para calcular quantos dias faltam para o próximo Ano Novo a partir da data atual.
4. Crie um pacote `validadores/` contendo `__init__.py` e um módulo `texto.py` com uma função `tem_tamanho_minimo(texto, minimo=8)`. Proteja os testes dentro de `texto.py` com `if __name__ == "__main__":` e importe a função em um arquivo `principal.py`.

**Próximo capítulo veremos:** **Tratamento de Erros com `try` e `except` – Escrevendo Programas Robustos que Não Quebram com Entradas Inesperadas**. Vamos aprender a lidar com erros de forma elegante e manter seu programa funcionando mesmo diante de problemas!
