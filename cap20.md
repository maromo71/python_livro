<div class="page-break"></div>

# Capítulo 20: Boas Práticas e Próximos Passos – Escrevendo Código Python Profissional

Parabéns por chegar até aqui! Você percorreu uma jornada completa — do primeiro `print("Olá, mundo!")` até APIs web, automação, testes e isolamento de ambientes. Neste capítulo final, vamos consolidar os hábitos que diferenciam quem apenas "faz o código rodar" de quem escreve **Python profissional**.

## A Zen do Python (`import this`)

Abra um terminal Python e execute `import this`. Você verá os 19 aforismos de Tim Peters que guiam a filosofia da linguagem, incluindo:
- *"Bonito é melhor que feio."*
- *"Explícito é melhor que implícito."*
- *"Simples é melhor que complexo."*
- *"Legibilidade conta."*

## 1. Siga a PEP 8 – o guia de estilo oficial

### Principais regras:

- Use **4 espaços** por nível de indentação.
- Limite linhas a **79–88 caracteres** para facilitar a leitura lado a lado.
- Use `snake_case` para funções e variáveis, `PascalCase` para classes e `MAIUSCULAS` para constantes.
- Deixe duas linhas em branco antes de funções e classes de nível superior.

## 2. Use Type Hints (dicas de tipo)

### Exemplo:

<p class="legenda"><strong>Listagem 20.1:</strong> Função anotada com Type Hints</p>

```python
def saudar(nome: str, idade: int) -> str:
    return f"Olá, {nome}! Você tem {idade} anos."
```

Type Hints não alteram a execução, mas permitem que editores como o VS Code detectem erros antes mesmo de você rodar o código.

## 3. Documente seu código

### Docstrings

Explique o propósito, parâmetros e retorno de módulos, classes e funções públicas usando aspas triplas `"""..."""`.

### Comentários

Use `#` para explicar **por que** uma decisão foi tomada, nunca para repetir o que o código já diz claramente.

## 4. Estruture seus projetos corretamente

Separe código-fonte, testes, configurações e documentação em pastas claras (`src/`, `tests/`, `requirements.txt`, `README.md`).

## 5. Use `.gitignore` e controle de versão

Aprenda o básico de **Git** (`git init`, `git add`, `git commit`, `git push`) e sempre ignore `.venv/`, `__pycache__/` e `.env`.

## 6. Teste, mas com propósito

Foque em testar regras de negócio críticas, cálculos e casos de borda com `pytest`.

## 7. Segurança: nunca exponha segredos

Jamais faça commit de senhas, chaves de API ou tokens. Use variáveis de ambiente com `os.getenv()` ou `python-dotenv`.

## 8. Próximos passos: para onde ir agora?

| Área | O que aprender |
| :--- | :--- |
| **Web** | Django REST Framework, FastAPI, Vue/React + Python |
| **Dados** | Pandas avançado, NumPy, Matplotlib, Seaborn, Scikit-learn |
| **Automação** | Selenium, Playwright, PyAutoGUI, Airflow |
| **DevOps** | Docker, GitHub Actions, AWS/GCP, APIs |
| **IA/ML** | TensorFlow, PyTorch, LangChain, LLMs |
| **Jogos** | Pygame, Arcade |

## Recursos recomendados

- Documentação oficial: [https://docs.python.org/pt-br/3/](https://docs.python.org/pt-br/3/)
- Real Python: [https://realpython.com/](https://realpython.com/)
- PEP 8: [https://peps.python.org/pep-0008/](https://peps.python.org/pep-0008/)

## Estudo de Caso Guiado: Refatorando um Script Legado para Padrão Profissional

Imagine que você herdou uma função sem tipagem, sem docstring, com nomes genéricos e uma chave de API escrita diretamente no código. Vamos refatorá-la aplicando as boas práticas deste capítulo:
- **Passo 1:** Remover segredos do código-fonte e lê-los via `os.environ.get()`.
- **Passo 2:** Adicionar *Type Hints* nos parâmetros e no retorno, além de nomes descritivos seguindo a PEP 8.
- **Passo 3:** Escrever uma *docstring* clara explicando propósito, parâmetros e retorno.

<p class="legenda"><strong>Listagem 20.2:</strong> Função refatorada com Type Hints, docstring e leitura segura de variável de ambiente</p>

```python
import os
from typing import Optional

def buscar_token_servico(nome_variavel: str = "API_TOKEN") -> Optional[str]:
    """Obtém o token de autenticação a partir das variáveis de ambiente.

    Args:
        nome_variavel: Nome da variável de ambiente que armazena o token.

    Returns:
        O token como string se encontrado e não vazio; caso contrário, None.
    """
    token = os.environ.get(nome_variavel, "").strip()
    return token if token else None

if __name__ == "__main__":
    token = buscar_token_servico()
    if token:
        print("Token carregado com segurança.")
    else:
        print("Aviso: variável API_TOKEN não configurada.")
```

**Saída esperada (sem a variável definida):**
```text
Aviso: variável API_TOKEN não configurada.
```

## Exercícios Propostos

1. Reescreva a função `def calc(x,y): return x*y*0.9` aplicando a PEP 8 (espaçamento e nomes claros), *Type Hints* (`float`) e uma *docstring* explicando que se trata de um cálculo de preço com 10% de desconto.
2. Crie um módulo `config.py` que leia duas configurações (`APP_ENV` e `DEBUG_MODE`) de variáveis de ambiente com valores padrão seguros (`"producao"` e `False`), sem expor nenhuma senha no código.
3. Organize a estrutura de pastas de um projeto chamado `meu_sistema` contendo diretório principal do pacote, pasta `tests/`, arquivo `README.md`, `requirements.txt` e `.gitignore`.
4. Escolha um projeto pessoal ou problema do seu trabalho (ex.: organizador de arquivos, API Flask ou analisador de CSV) e escreva um `README.md` profissional com: título, descrição, instruções de instalação com `venv` e exemplo de uso.

## Conclusão

A melhor forma de consolidar tudo o que você aprendeu é **construir projetos reais**. Escolha um problema do seu dia a dia, abra o editor e comece a programar. Boa jornada!
