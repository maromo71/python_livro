# Curso Completo de Python: Do Zero Absoluto ao Nível Profissional

> **Autor:** Prof. Me. Marcos Roberto de Moraes (**Professor Maromo**)

Um livro técnico prático, progressivo e direto ao ponto para quem deseja aprender Python do zero absoluto até tópicos profissionais — incluindo **Estudos de Caso Guiados**, **80 Exercícios Propostos** e um **Apêndice completo com todas as respostas comentadas**.

---

## Propósito Social

Este projeto é aberto à colaboração da comunidade no GitHub. As edições compiladas (EPUB, MOBI, AZW3 e PDF) poderão ser distribuídas a valores módicos, e **todo o lucro líquido** (após impostos e taxas de distribuição) será **doado a uma instituição de caridade**.

---

## Estrutura do Livro

- **Introdução (`cap00.md`):** Apresentação do curso e mapa da jornada.
- **Capítulos 1 a 10 (Fundamentos):** Instalação, variáveis, tipos, entrada/saída, condicionais, loops, listas, tuplas, dicionários, conjuntos, funções, módulos, pacotes e tratamento de erros (`try`/`except`).
- **Capítulos 11 a 15 (Prática e Automação):** Arquivos (TXT, CSV, JSON), Programação Orientada a Objetos (POO), Pandas, Web Scraping (`requests` + `BeautifulSoup`) e Automação (arquivos, Selenium, e-mail, agendamento).
- **Capítulos 16 a 20 (Web e Engenharia de Software):** Flask, Django, Testes (`unittest` e `pytest`), Ambientes Virtuais (`venv` e `requirements.txt`), PEP 8, Type Hints e próximos passos.
- **Apêndice (`apendice.md`):** Respostas completas e comentadas dos 80 exercícios propostos.

---

## Como Compilar os E-books e o PDF

O repositório inclui o script `build-ebook.ps1` para Windows, que gera automaticamente os formatos `EPUB 3`, `AZW3`, `MOBI` e `PDF` (com capa e numeração de páginas a partir do conteúdo) na pasta `dist/`.

### Pré-requisitos
- [Pandoc](https://pandoc.org/) (`winget install JohnMacFarlane.Pandoc`)
- [Calibre](https://calibre-ebook.com/) (`winget install calibre.calibre`)

### Executando o build

```powershell
.\build-ebook.ps1
```

---

## Como Contribuir

Quer revisar um capítulo, propor um novo exemplo ou corrigir algum detalhe? Leia o [Guia de Contribuição](CONTRIBUTING.md) e abra um *Pull Request*!

## Licença

- **Conteúdo do livro (texto e exercícios):** [CC BY 4.0](LICENSE)
- **Códigos de exemplo:** [MIT License](LICENSE)
