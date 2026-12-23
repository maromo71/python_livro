<div class="page-break"></div>

# Capítulo 11: Trabalhando com Arquivos – Lendo, Escrevendo e Gerenciando Dados em Disco

Até aqui, todos os dados dos nossos programas desapareciam assim que o script terminava de rodar. Para que um sistema tenha **memória permanente** — salvando cadastros, relatórios, logs ou configurações —, precisamos gravar e ler **arquivos em disco**.

## Abrindo e fechando arquivos (modo básico)

A função `open()` abre um arquivo e retorna um objeto de arquivo. No modo manual, você é responsável por chamar `.close()` ao final:

```python
arquivo = open("mensagem.txt", "w", encoding="utf-8")
arquivo.write("Olá, mundo!")
arquivo.close()

arquivo = open("mensagem.txt", "r", encoding="utf-8")
conteudo = arquivo.read()
print(conteudo)  # Olá, mundo!
arquivo.close()
```

<div class="callout callout-erro"><strong>Erro comum:</strong> Esquecer de chamar <code>.close()</code> pode deixar o arquivo travado no sistema operacional ou impedir que os dados do buffer sejam gravados corretamente no disco.</div>

## O bloco `with` – forma segura e automática

Para evitar esquecimentos, Python oferece o gerenciador de contexto `with`. Ele garante que o arquivo será **fechado automaticamente** ao sair do bloco, mesmo que ocorra uma exceção no meio do caminho:

<p class="legenda"><strong>Listagem 11.1:</strong> Lendo e escrevendo arquivos com <code>with open()</code></p>

```python
# Escrevendo
with open("saudacao.txt", "w", encoding="utf-8") as f:
    f.write("Olá! Bem-vindo ao Python.\n")
    f.write("Esta é a segunda linha.")

# Lendo
with open("saudacao.txt", "r", encoding="utf-8") as f:
    texto = f.read()
    print(texto)
```

<div class="callout callout-dica"><strong>Dica:</strong> Use sempre <code>with open(..., encoding="utf-8")</code>. Especificar <code>utf-8</code> evita problemas com acentos e cedilhas no Windows.</div>

## Modos de abertura

| Modo | Descrição |
| :--- | :--- |
| `'r'` | Leitura (padrão; gera `FileNotFoundError` se não existir) |
| `'w'` | Escrita (cria o arquivo ou **sobrescreve** todo o conteúdo anterior) |
| `'a'` | Adição (*append* – escreve ao final sem apagar o que já existe) |
| `'x'` | Criação exclusiva (falha se o arquivo já existir) |
| `'b'` | Modo binário (ex.: `'rb'`, `'wb'` para imagens ou PDFs) |
| `'t'` | Modo texto (padrão) |

Exemplo de registro de log com `'a'`:

```python
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("Novo evento registrado.\n")
```

## Lendo linha por linha

Carregar um arquivo de 2 GB inteiro com `.read()` pode esgotar a memória RAM. Para arquivos grandes, itere diretamente sobre o objeto de arquivo — o Python lê uma linha por vez:

<p class="legenda"><strong>Listagem 11.2:</strong> Leitura eficiente linha por linha</p>

```python
with open("dados.txt", "r", encoding="utf-8") as f:
    for linha in f:
        print(linha.strip())  # .strip() remove \n e espaços extras
```

## Trabalhando com arquivos CSV

**CSV** (*Comma-Separated Values*) é o formato universal para exportar e importar planilhas. O módulo padrão `csv` cuida automaticamente de vírgulas, aspas e quebras de linha:

<p class="legenda"><strong>Listagem 11.3:</strong> Escrevendo e lendo arquivos CSV</p>

```python
import csv

dados = [
    ["Nome", "Idade"],
    ["Ana", 25],
    ["Carlos", 30]
]

# Escrevendo CSV
with open("pessoas.csv", "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerows(dados)

# Lendo CSV como dicionário
with open("pessoas.csv", "r", encoding="utf-8") as f:
    leitor = csv.DictReader(f)
    for linha in leitor:
        print(linha["Nome"], "tem", linha["Idade"], "anos.")
```

## Trabalhando com JSON

**JSON** (*JavaScript Object Notation*) é o padrão da web e de APIs para trocar dados estruturados. Sua sintaxe é praticamente idêntica à de dicionários e listas em Python:

<p class="legenda"><strong>Listagem 11.4:</strong> Salvando e carregando dados em JSON</p>

```python
import json

dados = {"nome": "Lucas", "ativo": True, "notas": [8, 9, 7]}

# Python -> JSON
with open("perfil.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, indent=4, ensure_ascii=False)

# JSON -> Python
with open("perfil.json", "r", encoding="utf-8") as f:
    perfil = json.load(f)
    print(perfil["nome"])  # Lucas
```

## Verificando se um arquivo existe

Use o módulo moderno `pathlib` (orientado a objetos) para verificar e montar caminhos de forma compatível com Windows, macOS e Linux:

```python
from pathlib import Path

arquivo = Path("dados.txt")
if arquivo.is_file():
    print("Arquivo encontrado!")
else:
    print("Arquivo não existe.")
```

## Boas práticas

- Sempre informe `encoding="utf-8"` ao abrir arquivos de texto.
- Prefira `pathlib.Path` em vez de concatenar strings com `/` ou `\`.
- Em arquivos CSV no Windows, passe sempre `newline=""` no `open()` para evitar linhas em branco extras.

### Desafio rápido do Capítulo 11

Crie um script que leia uma lista de 3 tarefas digitadas pelo usuário e as salve em um arquivo `tarefas.json` usando `json.dump()`. Em seguida, leia o arquivo novamente e exiba as tarefas numeradas na tela.

## Estudo de Caso Guiado: Conversor de Estoque CSV para Relatório JSON

Muitas empresas exportam planilhas de estoque em CSV e precisam convertê-las para JSON para alimentar sistemas web, calculando o valor total de cada item em estoque.

- **Passo 1:** Ler um arquivo `estoque.csv` usando `csv.DictReader`.
- **Passo 2:** Calcular o valor total (`quantidade * preco`) de cada produto e armazenar em uma lista de dicionários.
- **Passo 3:** Salvar o resultado estruturado em `relatorio_estoque.json` com `json.dump()` e indentação legível.

<p class="legenda"><strong>Listagem 11.5:</strong> Leitura de CSV e geração de relatório em JSON</p>

```python
import csv
import json
from pathlib import Path

# Passo 1: Criando um CSV de exemplo para o estudo de caso
caminho_csv = Path("estoque.csv")
with open(caminho_csv, "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerow(["produto", "quantidade", "preco"])
    escritor.writerow(["Teclado", "10", "120.00"])
    escritor.writerow(["Mouse", "25", "65.50"])

# Passo 2: Lendo o CSV e calculando os totais
relatorio = []
with open(caminho_csv, "r", newline="", encoding="utf-8") as f:
    leitor = csv.DictReader(f)
    for linha in leitor:
        qtd = int(linha["quantidade"])
        preco = float(linha["preco"])
        relatorio.append({
            "produto": linha["produto"],
            "quantidade": qtd,
            "preco_unitario": preco,
            "valor_total": round(qtd * preco, 2),
        })

# Passo 3: Salvando em JSON
caminho_json = Path("relatorio_estoque.json")
with open(caminho_json, "w", encoding="utf-8") as f:
    json.dump(relatorio, f, indent=4, ensure_ascii=False)

print("Relatório gerado com sucesso!")
print(json.dumps(relatorio, indent=2, ensure_ascii=False))
```

Saída esperada:

```text
Relatório gerado com sucesso!
[
  {
    "produto": "Teclado",
    "quantidade": 10,
    "preco_unitario": 120.0,
    "valor_total": 1200.0
  },
  {
    "produto": "Mouse",
    "quantidade": 25,
    "preco_unitario": 65.5,
    "valor_total": 1637.5
  }
]
```

## Exercícios Propostos

1. Escreva um programa que crie um arquivo `diario.txt` e grave 3 frases digitadas pelo usuário, uma por linha, usando `with open()`.
2. Crie um script que leia um arquivo de texto existente e conte quantas linhas e quantas palavras ele possui, exibindo o resultado na tela.
3. Desenvolva um programa que leia um arquivo `notas.csv` (com colunas `aluno` e `nota`) e exiba apenas os alunos com nota maior ou igual a 7.0.
4. Implemente um gerenciador simples de configurações que salve um dicionário (`{"tema": "escuro", "idioma": "pt-BR"}`) em `config.json`, leia o arquivo de volta e altere o tema para `"claro"`, salvando novamente.

**Próximo capítulo veremos:** **Programação Orientada a Objetos (POO) em Python – Classes, Objetos, Herança e Encapsulamento**. Vamos aprender a modelar o mundo real com código mais organizado, reutilizável e escalável!
