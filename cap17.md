<div class="page-break"></div>

# Capítulo 17: Desenvolvimento Web com Django – Construindo Aplicações Web Profissionais com Banco de Dados, Admin e Autenticação Prontos

Enquanto o Flask é minimalista, o **Django** segue a filosofia *"batteries included"* (baterias inclusas): ele já traz ORM para banco de dados, painel administrativo automático, sistema de autenticação, proteção contra ataques comuns (CSRF, SQL Injection) e muito mais.

## Instalando o Django

```bash
pip install django
```

## Criando seu primeiro projeto Django

### 1. Criar o projeto

```bash
django-admin startproject meu_portal
cd meu_portal
python manage.py runserver
```

### 2. Criar um app

No Django, um projeto é dividido em *apps* modulares (ex.: `blog`, `usuarios`, `loja`):

```bash
python manage.py startapp blog
```

## Configurando o app

Registre `'blog'` em `INSTALLED_APPS` no arquivo `meu_portal/settings.py`. Em seguida, crie seus modelos no `blog/models.py`:

<p class="legenda"><strong>Listagem 17.1:</strong> Modelo de artigo no Django ORM (<code>blog/models.py</code>)</p>

```python
from django.db import models

class Artigo(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
```

Aplique as migrações para criar as tabelas no banco de dados:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Criando o painel administrativo

Crie um superusuário com `python manage.py createsuperuser` e registre o modelo em `blog/admin.py`:

```python
from django.contrib import admin
from .models import Artigo

admin.site.register(Artigo)
```

Acesse `http://127.0.0.1:8000/admin` e você terá um painel completo pronto para criar, editar e excluir artigos!

## Criando views e templates

Em `blog/views.py`, busque os artigos no banco e envie para o template:

```python
from django.shortcuts import render
from .models import Artigo

def lista_artigos(request):
    artigos = Artigo.objects.all()
    return render(request, "blog/lista.html", {"artigos": artigos})
```

## Autenticação pronta

O Django já inclui views e formulários prontos para login, logout, troca de senha e controle de permissões (`@login_required`).

## Por que usar Django?

- **Produtividade extrema:** ideal para portais, SaaS, e-commerces e sistemas corporativos.
- **Segurança por padrão:** protege automaticamente contra XSS, CSRF e SQL Injection.

## Próximos passos com Django

Explore **Django REST Framework (DRF)** para construir APIs robustas e **Class-Based Views** para reaproveitar ainda mais código.

## Estudo de Caso Guiado: Catálogo de Produtos com Filtro de Estoque

Uma loja virtual precisa cadastrar produtos no Django e exibir apenas os itens disponíveis em estoque na página inicial. Vamos estruturar a solução em três passos:
- **Passo 1:** Definir o modelo `Produto` em `produtos/models.py` com nome, preço (`DecimalField`), estoque (`IntegerField`) e propriedade booleana `disponivel`.
- **Passo 2:** Criar a *view* `lista_produtos` que consulta o ORM filtrando `estoque__gt=0` e ordena pelo nome.
- **Passo 3:** Configurar a URL em `urls.py` para mapear `/produtos/` para a *view*.

<p class="legenda"><strong>Listagem 17.2:</strong> Modelo e view de catálogo de produtos no Django</p>

```python
# produtos/models.py
from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=120)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    estoque = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.nome} (R$ {self.preco})"

# produtos/views.py
from django.shortcuts import render
from .models import Produto

def lista_produtos(request):
    disponiveis = Produto.objects.filter(estoque__gt=0).order_by("nome")
    return render(request, "produtos/lista.html", {"produtos": disponiveis})
```

**Saída esperada (no template `produtos/lista.html` renderizado):**
```text
Produtos disponíveis:
- Caderno Universitário — R$ 24.90 (15 em estoque)
- Caneta Azul — R$ 3.50 (40 em estoque)
```

## Exercícios Propostos

1. Crie um modelo `Livro` em um app Django com os campos `titulo` (`CharField`), `autor` (`CharField`), `ano_publicacao` (`IntegerField`) e `disponivel` (`BooleanField`, padrão `True`).
2. Registre o modelo `Livro` no `admin.py` usando `@admin.register(Livro)` e configure `list_display` para exibir título, autor e disponibilidade no painel administrativo.
3. Escreva uma *view* `livros_por_autor(request, autor)` que filtre os livros pelo nome do autor (usando `autor__icontains=autor`) e envie o resultado para um template.
4. Adicione um campo de busca simples (`GET ?q=...`) na listagem de artigos ou produtos para filtrar os registros cujo título ou nome contenha o termo pesquisado.

**Próximo capítulo veremos:** **Testes em Python – Escrevendo Código Confiável com `unittest` e `pytest`**.
