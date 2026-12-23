<div class="page-break"></div>

# Capítulo 13: Manipulação de Dados com Pandas – Análise, Filtragem e Transformação de Dados em DataFrames

Se você trabalha com planilhas do Excel, arquivos CSV, relatórios financeiros ou Ciência de Dados, o **Pandas** é a biblioteca que vai multiplicar sua velocidade. Construído sobre o **NumPy**, ele permite carregar milhões de linhas, filtrar registros, limpar dados sujos e gerar resumos estatísticos em poucas linhas de código.

## Instalando o Pandas

```bash
pip install pandas
```

## Estruturas principais do Pandas

1. **`Series`:** uma única coluna de dados unidimensional com índices.
2. **`DataFrame`:** uma tabela bidimensional (linhas e colunas nomeadas), semelhante a uma planilha do Excel ou tabela SQL.

## Criando um DataFrame

<p class="legenda"><strong>Listagem 13.1:</strong> Criando um DataFrame a partir de um dicionário</p>

```python
import pandas as pd

dados = {
    "Nome": ["Ana", "Bruno", "Carla"],
    "Idade": [25, 30, 28],
    "Cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte"]
}

df = pd.DataFrame(dados)
print(df)
```

## Lendo dados de arquivos

```python
df = pd.read_csv("vendas.csv")
df_excel = pd.read_excel("relatorio.xlsx")  # requer: pip install openpyxl
```

## Visualizando dados

- `df.head()` / `df.tail()`: primeiras ou últimas 5 linhas.
- `df.info()`: tipos de dados de cada coluna e contagem de valores não nulos.
- `df.describe()`: estatísticas descritivas (média, desvio padrão, mínimo, máximo, quartis).

## Selecionando dados

<p class="legenda"><strong>Listagem 13.2:</strong> Seleção de colunas e filtragem condicional</p>

```python
nomes = df["Nome"]              # Series
sub_df = df[["Nome", "Idade"]]  # DataFrame

# Filtrando linhas com condição
adultos = df[df["Idade"] > 26]

# Múltiplas condições (use & para E, | para OU, sempre com parênteses)
filtro = (df["Cidade"] == "São Paulo") & (df["Idade"] < 30)
resultado = df[filtro]
```

## Adicionando e modificando colunas

```python
df["Ano Nascimento"] = 2026 - df["Idade"]
df["Nome"] = df["Nome"].str.upper()
```

## Tratando valores nulos

Dados do mundo real quase sempre têm lacunas (`NaN`). O Pandas facilita o diagnóstico e a limpeza:

```python
print(df.isnull().sum())        # conta nulos por coluna
df_limpo = df.dropna()          # remove linhas com nulos
df["Idade"] = df["Idade"].fillna(df["Idade"].mean())  # preenche com a média
```

## Agrupando dados (`groupby`)

O `groupby` funciona como uma Tabela Dinâmica do Excel diretamente em código:

<p class="legenda"><strong>Listagem 13.3:</strong> Agrupando e somando vendas por vendedor</p>

```python
vendas = pd.DataFrame({
    "Vendedor": ["Ana", "Ana", "Bruno", "Bruno"],
    "Produto": ["A", "B", "A", "B"],
    "Valor": [100, 150, 200, 120]
})

total_por_vendedor = vendas.groupby("Vendedor")["Valor"].sum()
print(total_por_vendedor)
```

## Salvando dados

```python
df.to_csv("saida.csv", index=False)
df.to_excel("saida.xlsx", index=False)
```

<div class="callout callout-dica"><strong>Dica:</strong> Passe sempre <code>index=False</code> ao exportar para CSV ou Excel para evitar gravar uma coluna extra com os números de índice (0, 1, 2...).</div>

## Exemplo prático: Análise de vendas

<p class="legenda"><strong>Listagem 13.4:</strong> Relatório completo de faturamento por produto</p>

```python
import pandas as pd

dados_vendas = {
    "Data": ["2026-01-01", "2026-01-02", "2026-01-01", "2026-01-03"],
    "Produto": ["Notebook", "Mouse", "Notebook", "Teclado"],
    "Quantidade": [2, 10, 1, 5],
    "Preco_Unitario": [3000, 50, 3000, 80]
}

df = pd.DataFrame(dados_vendas)
df["Data"] = pd.to_datetime(df["Data"])
df["Total"] = df["Quantidade"] * df["Preco_Unitario"]

relatorio = df.groupby("Produto")["Total"].sum().reset_index()
print(relatorio)
```

## Dicas finais

- O motor do Pandas é otimizado em C, processando centenas de milhares de linhas em milissegundos.
- Combine-o com `matplotlib` ou `seaborn` para transformar tabelas em gráficos.

## Estudo de Caso Guiado: Análise de Desempenho de Vendas Regionais

Uma equipe comercial precisa analisar rapidamente as vendas de diferentes regiões para identificar onde o faturamento foi maior e qual foi o ticket médio por pedido.

- **Passo 1:** Criar um DataFrame com colunas `regiao`, `vendedor` e `valor`.
- **Passo 2:** Filtrar apenas os pedidos acima de R\$ 500,00.
- **Passo 3:** Agrupar por `regiao` calculando a soma total e a média dos valores com `.agg()`.

<p class="legenda"><strong>Listagem 13.5:</strong> Análise regional de vendas com filtragem e agrupamento</p>

```python
import pandas as pd

dados = {
    "regiao": ["Sul", "Sudeste", "Sul", "Nordeste", "Sudeste", "Nordeste"],
    "vendedor": ["Ana", "Bruno", "Carla", "Diego", "Elena", "Fábio"],
    "valor": [800.0, 450.0, 1200.0, 600.0, 950.0, 300.0],
}

df = pd.DataFrame(dados)

# Filtrando pedidos acima de R$ 500,00
pedidos_altos = df[df["valor"] > 500]
print("Pedidos acima de R$ 500,00:")
print(pedidos_altos, "\n")

# Agrupando por região: soma e média
resumo_regional = df.groupby("regiao")["valor"].agg(["sum", "mean", "count"])
print("Resumo por região:")
print(resumo_regional)
```

Saída esperada:

```text
Pedidos acima de R$ 500,00:
     regiao vendedor   valor
0       Sul      Ana   800.0
2       Sul    Carla  1200.0
3  Nordeste    Diego   600.0
4   Sudeste    Elena   950.0

Resumo por região:
             sum   mean  count
regiao                        
Nordeste   900.0  450.0      2
Sudeste   1400.0  700.0      2
Sul       2000.0 1000.0      2
```

## Exercícios Propostos

1. Crie um DataFrame com 4 produtos contendo as colunas `produto`, `preco` e `estoque`, e exiba apenas os produtos com estoque abaixo de 10 unidades.
2. Adicione ao DataFrame anterior uma nova coluna calculada chamada `valor_em_estoque` (`preco * estoque`).
3. Dado um DataFrame de alunos com colunas `turma`, `aluno` e `nota`, utilize `groupby("turma")["nota"].mean()` para calcular a média de cada turma.
4. Ordene um DataFrame de vendas pela coluna `valor` em ordem decrescente usando `sort_values()` e exiba apenas os 3 maiores registros com `.head(3)`.

**Próximo capítulo veremos:** **Web Scraping com Python – Extraindo Dados de Sites com `requests` e `BeautifulSoup`**.
