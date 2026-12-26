"""Monta o PDF final com:
- Pagina 1: Capa (sem cabecalho/rodape)
- Pagina 2: Ficha catalografica rediagramada no padrao editorial do livro (sem cabecalho/rodape)
- Pagina 3+: Conteudo do livro com cabecalho e rodape numerado a partir de 3
"""
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas


def criar_pagina_ficha_catalografica(width: float, height: float) -> PdfReader:
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=(width, height))

    # Cores do padrao editorial do livro
    navy = (0.059, 0.090, 0.165)     # #0F172A
    primary = (0.118, 0.227, 0.373)  # #1E3A5F
    body = (0.122, 0.161, 0.216)     # #1F2937
    muted = (0.392, 0.455, 0.545)    # #64748B
    bg_box = (0.973, 0.980, 0.988)   # #F8FAFC
    border = (0.796, 0.835, 0.882)   # #CBD5E1

    cx = width / 2

    # Cabecalho editorial sutil no topo (creditos da obra)
    c.setFillColorRGB(*primary)
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(cx, height * 0.78, "Curso Completo de Python")
    c.setFillColorRGB(*muted)
    c.setFont("Helvetica", 9.5)
    c.drawCentredString(cx, height * 0.78 - 18, "Do Zero Absoluto ao Nível Profissional")

    c.setStrokeColorRGB(*border)
    c.setLineWidth(0.75)
    c.line(width * 0.25, height * 0.78 - 32, width * 0.75, height * 0.78 - 32)

    c.setFillColorRGB(*body)
    c.setFont("Helvetica", 9)
    c.drawCentredString(cx, height * 0.78 - 52, "Prof. Me. Marcos Roberto de Moraes (Professor Maromo)")
    c.setFillColorRGB(*muted)
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(cx, height * 0.78 - 68, "1ª edição  •  Mogi Mirim, SP  •  Edição do Autor  •  2026")
    c.drawCentredString(cx, height * 0.78 - 84, "Licença: CC BY 4.0 (texto) | MIT (códigos de exemplo)")

    # Caixa CIP no terco inferior (padrao editorial)
    box_w = min(width * 0.78, 430)
    box_h = 250
    box_x = (width - box_w) / 2
    box_y = height * 0.16

    c.setFillColorRGB(*bg_box)
    c.setStrokeColorRGB(*primary)
    c.setLineWidth(1.0)
    c.roundRect(box_x, box_y, box_w, box_h, 4, stroke=1, fill=1)

    # Faixa superior fina dentro da caixa
    c.setFillColorRGB(*primary)
    c.rect(box_x, box_y + box_h - 4, box_w, 4, stroke=0, fill=1)

    pad_x = 18
    x_left = box_x + pad_x
    x_right = box_x + box_w - pad_x
    y = box_y + box_h - 26

    # Dados Internacionais (titulo da caixa)
    c.setFillColorRGB(*navy)
    c.setFont("Helvetica-Bold", 9.5)
    c.drawCentredString(cx, y, "Dados Internacionais de Catalogação na Publicação (CIP)")
    y -= 13
    c.setFillColorRGB(*muted)
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(cx, y, "(Câmara Brasileira do Livro, SP, Brasil)")
    y -= 14

    c.setStrokeColorRGB(*border)
    c.setLineWidth(0.6)
    c.line(x_left, y, x_right, y)
    y -= 16

    # Codigo de controle e CDD
    c.setFillColorRGB(*primary)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x_left, y, "26-430784.0")
    c.drawRightString(x_right, y, "CDD-005.133")
    y -= 18

    # Entrada principal e corpo bibliografico (texto exato)
    c.setFillColorRGB(*body)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(x_left, y, "Moraes, Marcos Roberto de")
    y -= 14

    linhas = [
        "    Curso completo de Python [livro eletrônico] : do zero absoluto ao",
        "nível profissional / Marcos Roberto de Moraes. -- 1. ed. -- Mogi Mirim,",
        "SP : Ed. do Autor, 2026.",
        "",
        "    ISBN 978-65-02-61470-9",
        "",
        "    1. Ciência da computação 2. Programação (Computadores) 3. Python",
        "(Linguagem de programação para computadores) - Estudo e ensino I. Título.",
    ]
    c.setFont("Helvetica", 8.5)
    for linha in linhas:
        if linha == "":
            y -= 6
        else:
            c.drawString(x_left, y, linha)
            y -= 12

    y -= 8
    c.setStrokeColorRGB(*border)
    c.setLineWidth(0.6)
    c.line(x_left, y, x_right, y)
    y -= 14

    # Indices para catalogo sistematico
    c.setFillColorRGB(*navy)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x_left, y, "Índices para catálogo sistemático:")
    y -= 12
    c.setFillColorRGB(*body)
    c.setFont("Helvetica", 8.2)
    c.drawString(x_left, y, "1. Python : Linguagem de programação : Computadores")
    y -= 11
    c.drawString(x_left, y, "      : Processamento de dados   005.133")
    y -= 15

    # Responsavel tecnico
    c.setFillColorRGB(*muted)
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(cx, y, "Henrique Ribeiro Soares - Bibliotecário - CRB-8/9314")

    c.save()
    buf.seek(0)
    return PdfReader(buf)


def criar_overlay_cabecalho_rodape(width: float, height: float, page_num: int) -> PdfReader:
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=(width, height))
    c.setFillColorRGB(0.392, 0.455, 0.545)  # #64748B
    c.setFont("Helvetica", 9)

    header_text = "Curso Completo de Python - Prof. Me. Marcos Roberto de Moraes (Professor Maromo)"
    c.drawCentredString(width / 2, height - 30, header_text)

    footer_text = f"Página {page_num}"
    c.drawCentredString(width / 2, 24, footer_text)

    c.save()
    buf.seek(0)
    return PdfReader(buf)


def main():
    root = Path(__file__).resolve().parent
    raw_pdf = root / "dist" / "curso-python-raw.pdf"
    final_pdf = root / "dist" / "curso-python.pdf"

    reader_raw = PdfReader(str(raw_pdf))
    writer = PdfWriter()

    # Pagina 1: Capa (sem cabecalho/rodape)
    writer.add_page(reader_raw.pages[0])

    # Dimensoes do miolo do livro para a ficha catalografica
    ref_page = reader_raw.pages[1] if len(reader_raw.pages) > 1 else reader_raw.pages[0]
    ref_w = float(ref_page.mediabox.width)
    ref_h = float(ref_page.mediabox.height)

    # Pagina 2: Ficha catalografica rediagramada (sem cabecalho/rodape)
    ficha_reader = criar_pagina_ficha_catalografica(ref_w, ref_h)
    writer.add_page(ficha_reader.pages[0])

    # Paginas 3+: Conteudo do livro (pulando capa [0] e ficha HTML bruta [1]) com cabecalho e rodape numerado
    start_idx = 2 if len(reader_raw.pages) > 2 else 1
    page_num = len(writer.pages) + 1
    for page in reader_raw.pages[start_idx:]:
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        overlay = criar_overlay_cabecalho_rodape(w, h, page_num)
        writer.add_page(page)
        writer.pages[-1].merge_page(overlay.pages[0])
        page_num += 1

    with open(final_pdf, "wb") as f:
        writer.write(f)

    if raw_pdf.exists():
        raw_pdf.unlink()

    print(f"PDF final gerado com sucesso em {final_pdf} ({len(writer.pages)} paginas).")


if __name__ == "__main__":
    main()
