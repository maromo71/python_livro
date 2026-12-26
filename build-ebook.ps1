# build-ebook.ps1 — Compila cap00.md..cap20.md para EPUB 3, AZW3 e MOBI
$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $RootDir

if (-not (Get-Command pandoc -ErrorAction SilentlyContinue)) {
    Write-Error "Pandoc nao encontrado. Instale com: winget install JohnMacFarlane.Pandoc"
    exit 1
}

$HasCalibre = [bool](Get-Command ebook-convert -ErrorAction SilentlyContinue)
if (-not $HasCalibre) {
    Write-Warning "Calibre (ebook-convert) nao encontrado. Sera gerado apenas o EPUB 3. Para AZW3/MOBI, instale com: winget install calibre.calibre"
}

$DistDir = Join-Path $RootDir "dist"
if (-not (Test-Path $DistDir)) {
    New-Item -ItemType Directory -Path $DistDir | Out-Null
}

$Chapters = @()
$FichaMd = Join-Path $RootDir "ficha-catalografica.md"
if (Test-Path $FichaMd) {
    $Chapters += $FichaMd
}
$Chapters += Get-ChildItem -Path $RootDir -Filter "cap*.md" | Sort-Object Name | ForEach-Object { $_.FullName }
$Apendice = Join-Path $RootDir "apendice.md"
if (Test-Path $Apendice) {
    $Chapters += $Apendice
}
if ($Chapters.Count -eq 0) {
    Write-Error "Nenhum arquivo cap*.md encontrado em $RootDir"
    exit 1
}

$EpubOut = Join-Path $DistDir "curso-python.epub"
$Azw3Out = Join-Path $DistDir "curso-python.azw3"
$MobiOut = Join-Path $DistDir "curso-python.mobi"

$PandocArgs = @(
    "--to=epub3",
    "--metadata-file=config/metadata.yaml",
    "--css=config/estilo-ebook.css",
    "--toc",
    "--toc-depth=2",
    "-o", $EpubOut
)

$CoverPng = Join-Path $RootDir "assets\capa.png"
$CoverJpg = Join-Path $RootDir "assets\capa.jpg"
if (Test-Path $CoverPng) {
    $PandocArgs += "--epub-cover-image=$CoverPng"
} elseif (Test-Path $CoverJpg) {
    $PandocArgs += "--epub-cover-image=$CoverJpg"
}

Write-Host "Gerando EPUB 3 em $EpubOut..."
& pandoc @PandocArgs @Chapters
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "EPUB 3 gerado com sucesso."

if ($HasCalibre) {
    Write-Host "Convertendo para AZW3 em $Azw3Out..."
    & ebook-convert $EpubOut $Azw3Out
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "Convertendo para MOBI em $MobiOut..."
    & ebook-convert $EpubOut $MobiOut
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    $PdfRaw = Join-Path $DistDir "curso-python-raw.pdf"
    $PdfOut = Join-Path $DistDir "curso-python.pdf"
    $MergeScript = Join-Path $RootDir "merge_pdf_cover_ficha.py"
    $FichaPdf = Join-Path $RootDir "assets\ficha-430784.pdf"

    Write-Host "Convertendo para PDF em $PdfOut..."
    & ebook-convert $EpubOut $PdfRaw `
        --pdf-page-margin-top=54 `
        --pdf-page-margin-bottom=54
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    if ((Test-Path $FichaPdf) -and (Test-Path $MergeScript)) {
        Write-Host "Inserindo ficha catalografica e numeracao a partir da pagina 3..."
        & python $MergeScript
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    } else {
        Move-Item -Path $PdfRaw -Destination $PdfOut -Force
    }

    Write-Host "Todos os formatos gerados com sucesso em $DistDir!"
}
