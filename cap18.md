<div class="page-break"></div>

# Capítulo 18: Testes em Python – Escrevendo Código Confiável com `unittest` e `pytest`

Testar manualmente um programa rodando `python app.py` e digitando valores funciona quando o projeto tem 50 linhas. Quando ele chega a 5.000 linhas, qualquer alteração pode quebrar algo sem você perceber. **Testes automatizados** garantem que seu código continue funcionando hoje e após futuras refatorações.

## Por que testar?

- **Confiança para evoluir:** você refatora código sabendo imediatamente se algo quebrou.
- **Documentação viva:** os testes mostram exatamente como suas funções devem se comportar.
- **Menos bugs em produção:** erros são capturados antes de chegarem ao usuário.

## Testes com `unittest` (biblioteca padrão)

### Exemplo: testando uma função de cálculo

<p class="legenda"><strong>Listagem 18.1:</strong> Teste unitário com <code>unittest</code></p>

```python
import unittest

def somar(a, b):
    return a + b

class TestCalculadora(unittest.TestCase):
    def test_somar_positivos(self):
        self.assertEqual(somar(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

## Testes com `pytest` (recomendado para novos projetos)

### Instalação:

```bash
pip install pytest
```

### Mesmo exemplo, com `pytest`:

<p class="legenda"><strong>Listagem 18.2:</strong> Teste limpo e direto com <code>pytest</code></p>

```python
def somar(a, b):
    return a + b

def test_somar_positivos():
    assert somar(2, 3) == 5
```

Execute no terminal apenas digitando `pytest`.

### Vantagens do `pytest`:

- Sintaxe simples usando `assert` nativo do Python;
- Relatórios de erro detalhados quando um teste falha;
- Ecossistema rico de plugins.

## Testes parametrizados (com `pytest`)

Evite duplicar testes para vários cenários usando `@pytest.mark.parametrize`:

```python
import pytest

@pytest.mark.parametrize("a, b, esperado", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_somar_varios(a, b, esperado):
    assert a + b == esperado
```

## Fixtures – configurando o ambiente de teste

Fixtures preparam dados ou conexões reutilizáveis antes de cada teste:

```python
import pytest

@pytest.fixture
def usuario_padrao():
    return {"nome": "Ana", "ativo": True}

def test_usuario_ativo(usuario_padrao):
    assert usuario_padrao["ativo"] is True
```

## Cobertura de testes

Use `pytest-cov` para medir qual porcentagem do seu código está coberta por testes:

```bash
pip install pytest-cov
pytest --cov=meu_projeto
```

## Boas práticas de teste

1. **Testes independentes:** um teste não deve depender da execução de outro.
2. **Nomes descritivos:** `test_nao_permite_saque_maior_que_saldo`.
3. **Teste casos de borda:** zero, números negativos, listas vazias e strings nulas.

## Exemplo real: testando uma função de validação

```python
def email_valido(email):
    return "@" in email and "." in email.split("@")[-1]

def test_email_valido():
    assert email_valido("ana@exemplo.com") is True
    assert email_valido("invalido") is False
```

## Integração contínua (CI)

Ferramentas como **GitHub Actions** rodam `pytest` automaticamente a cada `git push`, impedindo que código quebrado entre no repositório principal.

## Estudo de Caso Guiado: Testando um Carrinho de Compras com `pytest`

Em um sistema de e-commerce, erros no cálculo de descontos ou totais geram prejuízo financeiro. Vamos testar uma função `calcular_total_carrinho(itens, cupom=None)` passo a passo:
- **Passo 1:** Definir uma *fixture* `itens_padrao` com uma lista de produtos (nome, preço e quantidade).
- **Passo 2:** Testar o cálculo normal sem cupom.
- **Passo 3:** Usar `@pytest.mark.parametrize` para validar diferentes cupons (`"DESC10"`, `"DESC20"`, cupom inválido) e garantir que valores negativos lancem `ValueError`.

<p class="legenda"><strong>Listagem 18.3:</strong> Suíte de testes com fixture e parametrização no <code>pytest</code></p>

```python
import pytest

def calcular_total_carrinho(itens, cupom=None):
    descontos = {"DESC10": 0.10, "DESC20": 0.20}
    total = 0.0
    for item in itens:
        if item["preco"] < 0 or item["qtd"] <= 0:
            raise ValueError("Preço e quantidade devem ser positivos.")
        total += item["preco"] * item["qtd"]

    if cupom in descontos:
        total *= 1 - descontos[cupom]
    return round(total, 2)

@pytest.fixture
def itens_padrao():
    return [
        {"nome": "Teclado", "preco": 150.0, "qtd": 1},
        {"nome": "Mouse", "preco": 50.0, "qtd": 2},
    ]

def test_total_sem_cupom(itens_padrao):
    assert calcular_total_carrinho(itens_padrao) == 250.0

@pytest.mark.parametrize("cupom,esperado", [
    ("DESC10", 225.0),
    ("DESC20", 200.0),
    ("INVALIDO", 250.0),
])
def test_total_com_cupons(itens_padrao, cupom, esperado):
    assert calcular_total_carrinho(itens_padrao, cupom=cupom) == esperado

def test_item_preco_negativo_gera_erro():
    with pytest.raises(ValueError):
        calcular_total_carrinho([{"nome": "Erro", "preco": -10.0, "qtd": 1}])
```

**Saída esperada ao executar `pytest -v`:**
```text
collected 5 items

test_carrinho.py::test_total_sem_cupom PASSED
test_carrinho.py::test_total_com_cupons[DESC10-225.0] PASSED
test_carrinho.py::test_total_com_cupons[DESC20-200.0] PASSED
test_carrinho.py::test_total_com_cupons[INVALIDO-250.0] PASSED
test_carrinho.py::test_item_preco_negativo_gera_erro PASSED

5 passed in 0.03s
```

## Exercícios Propostos

1. Escreva uma função `eh_palindromo(texto)` (que ignora espaços e maiúsculas/minúsculas) e crie pelo menos 3 testes unitários para ela usando `unittest.TestCase`.
2. Converta os testes do exercício anterior para `pytest` utilizando `@pytest.mark.parametrize` com casos positivos (`"arara"`, `"Ame a ema"`) e negativos (`"python"`).
3. Crie uma *fixture* no `pytest` que forneça um dicionário representando um usuário (`nome`, `idade`, `ativo`) e escreva dois testes: um verificando se o usuário é maior de idade e outro verificando se está ativo.
4. Implemente uma função `dividir(a, b)` que lance `ZeroDivisionError` quando `b == 0` e escreva um teste com `pytest.raises(ZeroDivisionError)` para validar esse comportamento.

**Próximo capítulo veremos:** **Ambientes Virtuais e Gerenciamento de Dependências – Isolando Projetos com `venv`, `pip` e `requirements.txt`**.
