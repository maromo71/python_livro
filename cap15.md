<div class="page-break"></div>

# Capítulo 15: Automação de Tarefas com Python – Controlando Arquivos, Navegadores, Emails e o Sistema Operacional

Se você executa a mesma tarefa repetitiva no computador toda semana — como organizar centenas de downloads, preencher formulários web ou enviar relatórios por e-mail —, o Python pode assumir esse trabalho por você. Neste capítulo, vamos ver como automatizar rotinas reais.

## 1. Automação de arquivos e pastas com `os` e `pathlib`

### Organizar arquivos por tipo

<p class="legenda"><strong>Listagem 15.1:</strong> Organizador automático de pasta por extensão</p>

```python
from pathlib import Path
import shutil

pasta_origem = Path("Downloads")

for arquivo in pasta_origem.iterdir():
    if arquivo.is_file():
        extensao = arquivo.suffix.lower().lstrip(".") or "sem_extensao"
        destino = pasta_origem / extensao
        destino.mkdir(exist_ok=True)
        shutil.move(str(arquivo), str(destino / arquivo.name))
```

## 2. Automatizando o navegador com **Selenium**

Quando você precisa clicar em botões, fazer login ou preencher formulários em sites, o **Selenium** controla um navegador real (Chrome, Firefox, Edge) via código.

### Instalação:

```bash
pip install selenium
```

### Exemplo: pesquisar no Google

<p class="legenda"><strong>Listagem 15.2:</strong> Automação básica de navegador com Selenium</p>

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.google.com")

caixa = driver.find_element(By.NAME, "q")
caixa.send_keys("Python automação")
caixa.send_keys(Keys.RETURN)
```

## 3. Enviando e-mails automaticamente

### Exemplo: e-mail simples via Gmail

<p class="legenda"><strong>Listagem 15.3:</strong> Envio de e-mail via SMTP com segurança</p>

```python
import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["Subject"] = "Relatório Diário"
msg["From"] = "seu_email@gmail.com"
msg["To"] = "destinatario@exemplo.com"
msg.set_content("Olá! Segue o resumo automático do dia.")

# Use uma Senha de App (nunca sua senha principal no código!)
# with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
#     smtp.login("seu_email@gmail.com", "SENHA_DE_APP")
#     smtp.send_message(msg)
```

<div class="callout callout-atencao"><strong>Atenção:</strong> Nunca deixe senhas ou tokens escritos diretamente no código-fonte. Use variáveis de ambiente (<code>os.getenv("EMAIL_SENHA")</code>) ou arquivos <code>.env</code> protegidos no <code>.gitignore</code>.</div>

## 4. Agendando tarefas

### No Windows: use **`schtasks`** via linha de comando.

```cmd
schtasks /create /tn "BackupPython" /tr "python C:\scripts\backup.py" /sc daily /st 18:00
```

### No macOS/Linux: use **`cron`**.

```bash
# Executa todo dia às 18h00
0 18 * * * /usr/bin/python3 /home/usuario/scripts/backup.py
```

## 5. Automatizando tarefas do sistema operacional

Com `subprocess.run()`, você pode disparar comandos do próprio sistema operacional de dentro do Python e capturar a saída.

## 6. Exemplo prático: Backup automático de pasta

<p class="legenda"><strong>Listagem 15.4:</strong> Script de backup compactado em ZIP com data</p>

```python
from datetime import datetime
import shutil

data_hoje = datetime.now().strftime("%Y-%m-%d")
nome_arquivo = f"backup_{data_hoje}"

# Compacta a pasta 'projetos' em backup_AAAA-MM-DD.zip
shutil.make_archive(nome_arquivo, "zip", "projetos")
print(f"Backup {nome_arquivo}.zip criado com sucesso!")
```

## Dicas de segurança e ética

- Teste scripts que movem ou apagam arquivos em uma **pasta de cópia** antes de rodar nos seus dados reais.
- Nunca automatize ações que violem termos de serviço ou enviem spam.

## Estudo de Caso Guiado: Limpeza e Relatório Automático de Pasta de Downloads

Imagine que você trabalha em um escritório onde diariamente são baixados dezenas de boletos, planilhas e comprovantes na pasta `Downloads`. Com o tempo, a pasta fica caótica e você precisa de um script que:
- **Passo 1:** Verifique todos os arquivos de uma pasta de origem usando `pathlib`.
- **Passo 2:** Mova arquivos com mais de 30 dias de modificação para uma subpasta `Arquivo_Morto/AAAA-MM` (ano e mês da última modificação).
- **Passo 3:** Gere um relatório resumido em texto (`relatorio_limpeza.txt`) com a quantidade de arquivos movidos e o espaço total liberado em megabytes (MB).

<p class="legenda"><strong>Listagem 15.5:</strong> Script de arquivamento automático por idade do arquivo</p>

```python
from pathlib import Path
from datetime import datetime, timedelta
import shutil

def arquivar_antigos(pasta_origem: str, dias_limite: int = 30) -> None:
    origem = Path(pasta_origem)
    if not origem.exists():
        print(f"Pasta '{origem}' não encontrada.")
        return

    limite = datetime.now() - timedelta(days=dias_limite)
    movidos = 0
    bytes_liberados = 0

    for item in origem.iterdir():
        # Ignora diretórios e o próprio relatório
        if not item.is_file() or item.name == "relatorio_limpeza.txt":
            continue

        data_mod = datetime.fromtimestamp(item.stat().st_mtime)
        if data_mod < limite:
            subpasta = origem / "Arquivo_Morto" / data_mod.strftime("%Y-%m")
            subpasta.mkdir(parents=True, exist_ok=True)

            destino = subpasta / item.name
            bytes_liberados += item.stat().st_size
            shutil.move(str(item), str(destino))
            movidos += 1

    mb_liberados = bytes_liberados / (1024 * 1024)
    resumo = (
        f"Relatório de Limpeza - {datetime.now():%d/%m/%Y %H:%M}\n"
        f"Arquivos movidos: {movidos}\n"
        f"Espaço organizado: {mb_liberados:.2f} MB\n"
    )
    (origem / "relatorio_limpeza.txt").write_text(resumo, encoding="utf-8")
    print(resumo)

# Exemplo de uso em pasta de teste:
# arquivar_antigos("Downloads_Teste", dias_limite=30)
```

**Saída esperada:**
```text
Relatório de Limpeza - 23/12/2026 14:30
Arquivos movidos: 14
Espaço organizado: 48.75 MB
```

## Exercícios Propostos

1. Crie um script que percorra uma pasta informada pelo usuário e liste apenas os arquivos maiores que 10 MB, exibindo o nome e o tamanho em MB formatado com duas casas decimais.
2. Adapte a Listagem 15.1 para que, além de organizar por extensão, o programa ignore arquivos ocultos (cujo nome começa com `.`) e exiba ao final quantos arquivos foram movidos para cada categoria.
3. Escreva uma função usando `subprocess` que execute o comando `python --version` (ou `ping` com 1 pacote) e salve a saída padrão em um arquivo `log_sistema.txt` com data e hora da execução.
4. Desenvolva um agendador simples com a biblioteca `schedule` que, a cada 10 segundos, verifique se existe um arquivo chamado `gatilho.txt` na pasta atual; caso exista, exiba `"Gatilho detectado!"` e renomeie o arquivo para `gatilho_processado.txt`.

**Próximo capítulo veremos:** **Desenvolvimento Web com Flask – Criando Aplicações Web Simples e APIs RESTful em Minutos**.
