<div class="page-break"></div>

# Capítulo 16: Desenvolvimento Web com Flask – Criando Aplicações Web Simples e APIs RESTful em Minutos

O **Flask** é um micro-framework web leve, elegante e extremamente popular em Python. Ele entrega o essencial para colocar um site ou API RESTful no ar em minutos, sem impor uma estrutura rígida.

## Instalando o Flask

```bash
pip install flask
```

## Seu primeiro aplicativo Flask

<p class="legenda"><strong>Listagem 16.1:</strong> Aplicação mínima em Flask (<code>app.py</code>)</p>

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "<h1>Olá, Flask!</h1><p>Seu servidor está no ar.</p>"

if __name__ == "__main__":
    app.run(debug=True)
```

Execute com `python app.py` e acesse `http://127.0.0.1:5000` no navegador.

## Rotas e parâmetros

### Rota com parâmetro dinâmico:

```python
@app.route("/usuario/<nome>")
def perfil(nome):
    return f"Bem-vindo, {nome}!"
```

### Parâmetro com tipo:

```python
@app.route("/produto/<int:id_produto>")
def produto(id_produto):
    return f"Exibindo produto #{id_produto}"
```

## Retornando templates HTML (com Jinja2)

Em vez de misturar HTML dentro de strings Python, coloque seus arquivos `.html` na pasta `templates/` e renderize-os com `render_template()`:

```python
from flask import render_template

@app.route("/sobre")
def sobre():
    return render_template("sobre.html", titulo="Sobre Nós")
```

## Recebendo dados: formulários e requisições

### Exemplo: formulário simples

<p class="legenda"><strong>Listagem 16.2:</strong> Tratando requisições GET e POST no Flask</p>

```python
from flask import request

@app.route("/contato", methods=["GET", "POST"])
def contato():
    if request.method == "POST":
        nome = request.form.get("nome")
        return f"Obrigado pelo contato, {nome}!"
    return '<form method="POST"><input name="nome"><button>Enviar</button></form>'
```

## Criando uma API RESTful

Para devolver dados em JSON (ideal para front-ends React/Vue ou aplicativos móveis), use `jsonify()`:

<p class="legenda"><strong>Listagem 16.3:</strong> Endpoint JSON simples</p>

```python
from flask import jsonify

@app.route("/api/status")
def api_status():
    return jsonify({"status": "online", "versao": "1.0"})
```

## Estrutura de projeto recomendada

```text
meu_site/
├── app.py
├── requirements.txt
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Dicas importantes

- Nunca deixe `debug=True` ativo em produção, pois expõe informações internas do servidor.
- Use variáveis de ambiente para chaves secretas (`app.secret_key`).

## Exemplo final: Mini blog

Combine rotas dinâmicas (`/post/<int:id>`) com uma lista de dicionários para listar e exibir artigos rapidamente.

## Estudo de Caso Guiado: API RESTful de Lista de Tarefas (To-Do)

Uma equipe pequena precisa de um serviço web leve para gerenciar tarefas diárias via requisições HTTP (GET para listar, POST para criar e PATCH para concluir). Vamos construir essa API passo a passo com Flask:
- **Passo 1:** Criar a instância do Flask e uma lista em memória simulando o banco de dados.
- **Passo 2:** Implementar a rota `GET /tarefas` para retornar todas as tarefas em JSON.
- **Passo 3:** Implementar `POST /tarefas` validando se o campo `titulo` foi enviado e retornando status `201 Created`.
- **Passo 4:** Implementar `PATCH /tarefas/<int:tarefa_id>/concluir` para marcar uma tarefa como concluída, retornando `404` caso o ID não exista.

<p class="legenda"><strong>Listagem 16.4:</strong> API RESTful de tarefas com Flask</p>

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

tarefas = [
    {"id": 1, "titulo": "Estudar Flask", "concluida": False},
    {"id": 2, "titulo": "Criar API REST", "concluida": True},
]

@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    return jsonify(tarefas), 200

@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    dados = request.get_json(silent=True) or {}
    titulo = dados.get("titulo", "").strip()
    if not titulo:
        return jsonify({"erro": "O campo 'titulo' é obrigatório."}), 400

    novo_id = max((t["id"] for t in tarefas), default=0) + 1
    nova = {"id": novo_id, "titulo": titulo, "concluida": False}
    tarefas.append(nova)
    return jsonify(nova), 201

@app.route("/tarefas/<int:tarefa_id>/concluir", methods=["PATCH"])
def concluir_tarefa(tarefa_id):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefa["concluida"] = True
            return jsonify(tarefa), 200
    return jsonify({"erro": "Tarefa não encontrada."}), 404

if __name__ == "__main__":
    app.run(debug=True)
```

**Saída esperada (ao consultar `GET /tarefas` após criar uma tarefa):**
```json
[
  {"id": 1, "titulo": "Estudar Flask", "concluida": false},
  {"id": 2, "titulo": "Criar API REST", "concluida": true},
  {"id": 3, "titulo": "Escrever testes", "concluida": false}
]
```

## Exercícios Propostos

1. Crie uma aplicação Flask com uma rota `/saudacao/<nome>` que retorne `"Olá, <nome>! Bem-vindo ao Flask."` e uma rota `/dobro/<int:numero>` que retorne o dobro do número informado em formato JSON.
2. Desenvolva um formulário HTML simples em um template `contato.html` (usando `render_template`) com campos `nome` e `mensagem`; ao enviar via `POST`, exiba na tela uma confirmação personalizada com os dados enviados.
3. Expanda a API da Listagem 16.4 adicionando a rota `DELETE /tarefas/<int:tarefa_id>` para remover uma tarefa da lista, retornando status `200` com mensagem de sucesso ou `404` se o ID não existir.
4. Implemente um filtro opcional via *query string* na rota `GET /tarefas?concluida=true` (ou `false`) para retornar apenas as tarefas que correspondem ao status solicitado.

**Próximo capítulo veremos:** **Desenvolvimento Web com Django – Construindo Aplicações Web Profissionais com Banco de Dados, Admin e Autenticação Prontos**.
