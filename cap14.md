<div class="page-break"></div>

# Capítulo 14: Web Scraping com Python – Extraindo Dados de Sites com `requests` e `BeautifulSoup`

A web é a maior base de dados do planeta, mas nem sempre as informações vêm prontas em uma planilha ou API. Quando você precisa monitorar preços de produtos, coletar editais públicos ou acompanhar notícias automaticamente, entra em cena o **Web Scraping**: a técnica de extrair dados estruturados diretamente do HTML de páginas web.

## Instalando as bibliotecas

Precisaremos de duas bibliotecas essenciais: `requests` (para baixar o conteúdo da página) e `beautifulsoup4` (para navegar e extrair informações do HTML):

```bash
pip install requests beautifulsoup4
```

## Passo 1: Baixando uma página com `requests`

<p class="legenda"><strong>Listagem 14.1:</strong> Fazendo uma requisição HTTP GET com <code>requests</code></p>

```python
import requests

url = "https://quotes.toscrape.com/"
resposta = requests.get(url, timeout=10)

if resposta.status_code == 200:
    print("Página baixada com sucesso!")
    html = resposta.text
else:
    print(f"Erro ao acessar: {resposta.status_code}")
```

<div class="callout callout-dica"><strong>Dica:</strong> Sempre passe o parâmetro <code>timeout=10</code> em requisições <code>requests.get()</code> para evitar que seu script fique travado indefinidamente caso o servidor demore a responder.</div>

## Passo 2: Analisando o HTML com BeautifulSoup

O `BeautifulSoup` transforma o texto bruto do HTML em uma árvore de objetos Python fácil de consultar:

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
print(soup.title.text)  # Exibe o título da aba do navegador
```

## Extraindo dados: métodos principais

### 1. Encontrar **um** elemento

```python
primeiro_h1 = soup.find("h1")
print(primeiro_h1.text)
```

### 2. Encontrar **todos** os elementos

```python
todos_links = soup.find_all("a")
for link in todos_links:
    print(link.text, "->", link.get("href"))
```

### 3. Buscar por classe ou ID

```python
citacoes = soup.find_all("span", class_="text")
for c in citacoes:
    print(c.text)
```

### 4. Buscar por atributos

```python
campo_email = soup.find("input", attrs={"type": "email"})
```

## Exemplo prático: Extrair títulos de notícias

<p class="legenda"><strong>Listagem 14.2:</strong> Coletando citações e autores de uma página</p>

```python
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
resposta = requests.get(url, timeout=10)
soup = BeautifulSoup(resposta.text, "html.parser")

for bloco in soup.find_all("div", class_="quote"):
    texto = bloco.find("span", class_="text").text
    autor = bloco.find("small", class_="author").text
    print(f"{texto} — {autor}")
```

## Lidando com páginas dinâmicas (JavaScript)

Alguns sites modernos carregam seus dados via JavaScript após o carregamento inicial. Nesses casos, `requests` recebe apenas o esqueleto HTML vazio. Para esses cenários, utilize ferramentas que controlam um navegador real, como **Selenium** ou **Playwright**.

## Salvando os dados extraídos

Você pode enviar os dados coletados diretamente para um CSV usando `csv` ou `pandas`:

```python
import pandas as pd

dados = [{"autor": "Albert Einstein", "frase": "A imaginação é mais importante que o conhecimento."}]
df = pd.DataFrame(dados)
df.to_csv("citacoes.csv", index=False, encoding="utf-8")
```

## Boas práticas de web scraping

1. **Verifique o `robots.txt`** do site (ex.: `https://exemplo.com/robots.txt`) para saber quais áreas permitem coleta.
2. **Respeite o servidor:** adicione pausas com `time.sleep(1)` entre requisições em loop para não sobrecarregar o site.
3. **Use `User-Agent` realista** nos cabeçalhos (`headers`) quando necessário.
4. **Prefira APIs oficiais** sempre que o site oferecer uma.

## Exemplo completo: Cotação do dólar (simulado)

<p class="legenda"><strong>Listagem 14.3:</strong> Estrutura de monitoramento periódico</p>

```python
import time
import requests
from bs4 import BeautifulSoup

def consultar_pagina(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")

# Exemplo de uso seguro com pausa
soup = consultar_pagina("https://quotes.toscrape.com/")
print("Título:", soup.title.text.strip())
time.sleep(1)
```

## Estudo de Caso Guiado: Coletor de Títulos e Links de Notícias

Imagine que você precisa monitorar uma página web de tecnologia para extrair todos os títulos de artigos e seus respectivos links, salvando-os em uma lista estruturada.

- **Passo 1:** Fazer a requisição HTTP GET com `requests.get()` definindo um `timeout` e verificando `response.raise_for_status()`.
- **Passo 2:** Analisar o HTML com `BeautifulSoup(response.text, "html.parser")`.
- **Passo 3:** Selecionar os elementos desejados com `.select()` e extrair o texto e o atributo `href`.

<p class="legenda"><strong>Listagem 14.4:</strong> Extração de citações e autores com tratamento de requisição</p>

```python
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

try:
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
except requests.RequestException as erro:
    print(f"Falha ao acessar a página: {erro}")
else:
    soup = BeautifulSoup(resposta.text, "html.parser")
    blocos = soup.select("div.quote")

    print(f"Total de citações encontradas: {len(blocos)}\n")
    for bloco in blocos[:3]:
        texto = bloco.select_one("span.text").get_text(strip=True)
        autor = bloco.select_one("small.author").get_text(strip=True)
        print(f"{autor}: {texto}")
```

Saída esperada:

```text
Total de citações encontradas: 10

Albert Einstein: “The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.”
J.K. Rowling: “It is our choices, Harry, that show what we truly are, far more than our abilities.”
Albert Einstein: “There are only two ways to live your life. One is as though nothing is a miracle. The other is as though everything is a miracle.”
```

## Exercícios Propostos

1. Faça uma requisição GET para `https://quotes.toscrape.com/` e exiba o código de status HTTP e o título (`<title>`) da página.
2. Extraia e exiba todas as tags únicas (elementos `a.tag`) presentes na primeira página de `https://quotes.toscrape.com/`.
3. Modifique o coletor para salvar as citações e autores extraídos em uma lista de dicionários e gravá-la em um arquivo `citacoes.json`.
4. Implemente uma função `baixar_pagina(url)` que envie um cabeçalho `User-Agent` personalizado, trate `requests.RequestException` e aguarde 1 segundo (`time.sleep(1)`) entre chamadas consecutivas.

**Próximo capítulo veremos:** **Automação de Tarefas com Python – Controlando Arquivos, Navegadores, E-mails e o Sistema Operacional**.
