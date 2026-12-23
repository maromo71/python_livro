import os
import markdown
from weasyprint import HTML, CSS
from pathlib import Path

def main():
    # Pasta atual
    pasta = Path.cwd()
    
    # Lista os capítulos em ordem
    capitulos = []
    for i in range(0, 21):
        nome_arq = f"cap{i:02d}.md"
        caminho = pasta / nome_arq
        if caminho.exists():
            capitulos.append(caminho)
        else:
            print(f"Aviso: {nome_arq} não encontrado.")
    
    if not capitulos:
        print("Nenhum arquivo de capítulo encontrado!")
        return

    # Estilo CSS opcional (melhora a aparência do PDF)
    css = CSS(string='''
        @page {
            margin: 2cm;
            @top-center {
                content: "Tutoral Python - By Maromo";
                font-size: 10pt;
                color: #666;
            }
            @bottom-center {
                content: "Página " counter(page);
                font-size: 10pt;
                color: #666;
            }
        }
        body {
            font-family: Arial, sans-serif;
            font-size: 11pt;
            text-align: justify;
            line-height: 1.3;
            color: #333;
        }
        h1, h2, h3 {
            color: #2c3e50;
            break-after: avoid;
        }
        code {
            background-color: #f4f4f4;
            padding: 2px 2px;
            font-family: Consolas, monospace;
            font-size: 9pt;
        }
        pre {
            border: 1px solid #ddd; 
            background-color: #f4f4f4;
            padding: 3px;
            border-radius: 5px;
            overflow-x: auto;
        }
        hr {
            page-break-after: always;
            visibility: hidden;
        }
    ''')

    # Converter cada capítulo para HTML
    html_completo = '<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>'
    
    for cap in capitulos:
        with open(cap, 'r', encoding='utf-8') as f:
            md_text = f.read()
        html = markdown.markdown(md_text, extensions=['fenced_code', 'codehilite', 'tables'])
        html_completo += f'<div class="capitulo">{html}</div><hr>'
    
    html_completo += '</body></html>'

    # Gerar PDF
    HTML(string=html_completo).write_pdf("book.pdf", stylesheets=[css])
    print("✅ PDF 'book.pdf' gerado com sucesso!")

if __name__ == "__main__":
    main()