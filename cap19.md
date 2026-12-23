<div class="page-break"></div>

# Capítulo 19: Ambientes Virtuais e Gerenciamento de Dependências – Isolando Projetos com `venv`, `pip` e `requirements.txt`

Imagine trabalhar em dois projetos no mesmo computador: o Projeto A exige `Django 4.2`, enquanto o Projeto B precisa do `Django 5.1`. Se você instalar tudo globalmente no sistema, um projeto vai quebrar o outro. A solução padrão em Python são os **ambientes virtuais**.

## O que é um ambiente virtual?

Um **ambiente virtual** é uma pasta isolada que contém sua própria cópia do interpretador Python e seus próprios pacotes instalados via `pip`. O que você instala dentro de um ambiente não afeta outros projetos nem o Python global do sistema.

## Criando um ambiente virtual com `venv` (incluso no Python 3.3+)

### Passo 1: Criar o ambiente

```bash
python -m venv .venv
```

### Passo 2: Ativar o ambiente

- **No Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **No Windows (CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **No macOS/Linux:**
  ```bash
  source .venv/bin/activate
  ```

Quando ativado, o nome `(.venv)` aparece no início da linha do terminal.

### Passo 3: Instalar dependências

```bash
pip install flask requests
```

### Passo 4: Salvar dependências em `requirements.txt`

Para que outras pessoas (ou servidores) possam reproduzir exatamente o seu ambiente, exporte a lista de pacotes:

```bash
pip freeze > requirements.txt
```

### Passo 5: Instalar dependências a partir de `requirements.txt`

Ao clonar um projeto em outra máquina, basta criar/ativar o `.venv` e rodar:

```bash
pip install -r requirements.txt
```

## Boas práticas

- **Nunca suba a pasta `.venv/` para o Git:** adicione `.venv/` ao seu `.gitignore`.
- **Sempre versione o `requirements.txt`:** ele é o "mapa" das dependências do projeto.
- Para sair do ambiente virtual a qualquer momento, digite `deactivate`.

## Alternativas modernas (opcional)

Além do `venv` + `pip`, ferramentas modernas como **`uv`** (ultrarrápido, escrito em Rust) e **`Poetry`** vêm ganhando grande espaço para gerenciar dependências e ambientes virtuais em projetos profissionais.

## Exemplo completo: configurando um projeto Flask

<p class="legenda"><strong>Listagem 19.1:</strong> Fluxo completo de criação de projeto isolado</p>

```bash
mkdir meu_projeto_flask
cd meu_projeto_flask
python -m venv .venv
# Ative o .venv conforme seu sistema operacional
pip install flask
pip freeze > requirements.txt
```

## Estudo de Caso Guiado: Reproduzindo um Projeto de Análise de Dados em Outra Máquina

Você recebeu um projeto Python de um colega contendo `analise.py` e `requirements.txt`, mas ao tentar rodar diretamente no seu sistema global ocorre erro de versão incompatível. Vamos resolver isso de forma limpa:
- **Passo 1:** Criar um ambiente virtual isolado `.venv` na pasta do projeto e ativá-lo.
- **Passo 2:** Instalar exatamente as dependências listadas em `requirements.txt` com `pip install -r requirements.txt`.
- **Passo 3:** Verificar os pacotes instalados com `pip list` e executar o script dentro do ambiente isolado.

<p class="legenda"><strong>Listagem 19.2:</strong> Sequência de comandos para clonar, isolar e rodar um projeto Python</p>

```bash
# Passo 1: Criar e ativar o ambiente virtual (Linux/macOS)
python3 -m venv .venv
source .venv/bin/activate

# No Windows (PowerShell), a ativação é:
# .\.venv\Scripts\Activate.ps1

# Passo 2: Instalar dependências exatas do projeto
pip install -r requirements.txt

# Passo 3: Conferir pacotes instalados e executar o projeto
pip list
python analise.py
```

**Saída esperada (parcial):**
```text
Package         Version
--------------- -------
numpy           2.1.0
pandas          2.2.3
pip             24.3.1
```

## Exercícios Propostos

1. Crie uma pasta chamada `projeto_teste`, inicialize um ambiente virtual `.venv` dentro dela, ative-o e confirme com `which python` (Linux/macOS) ou `Get-Command python` (PowerShell) que o Python em uso é o do `.venv`.
2. Com o ambiente virtual ativo, instale o pacote `requests`, gere o arquivo `requirements.txt` com `pip freeze > requirements.txt` e inspecione o conteúdo gerado.
3. Crie um segundo ambiente virtual `.venv2`, ative-o, instale as dependências a partir do `requirements.txt` criado no exercício anterior e verifique com `pip list` que `requests` foi instalado na mesma versão.
4. Crie um arquivo `.gitignore` para um projeto Python garantindo que `.venv/`, `__pycache__/` e arquivos `*.pyc` não sejam enviados ao Git.

**Próximo capítulo veremos:** **Boas Práticas e Próximos Passos – Escrevendo Código Python Profissional**.
