<#
  Exporta os modelos para PNG com o Edge (ou o Chrome) em modo headless.
  Uso (nesta pasta):
    powershell -ExecutionPolicy Bypass -File .\render.ps1                         # exemplos.json -> exemplos\
    powershell -ExecutionPolicy Bypass -File .\render.ps1 -Lista posts.json -Saida saida
  Cada entrada da lista: { "nome": "...", "modelo": "feed-postal.html", "campos": { "titulo": "...", "foto": "..." } }
  "foto" é relativa a esta pasta (ex.: ../../../assets/img/gallery/x.webp) ou um caminho absoluto (C:/...).
  A pasta saida\ está no .gitignore: fotos de clientes e originais nunca vão para o repositório.
#>
param(
  [string]$Lista = 'exemplos.json',
  [string]$Saida = 'exemplos'
)
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path

$browser = @(
  "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
  "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) { throw 'Não encontrei o Edge nem o Chrome.' }

$pastaSaida = Join-Path $aqui $Saida
New-Item -ItemType Directory -Force $pastaSaida | Out-Null
$perfil = Join-Path $env:TEMP 'lisbontuk4u-render'

$posts = Get-Content (Join-Path $aqui $Lista) -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($p in $posts) {
  $html = Join-Path $aqui $p.modelo
  if (-not (Test-Path $html)) { Write-Warning "Modelo em falta: $($p.modelo)"; continue }
  $tam = if ($p.modelo -like 'story-*') { '1080,1920' } else { '1080,1350' }
  $pares = @()
  if ($p.campos) {
    foreach ($c in $p.campos.PSObject.Properties) {
      $pares += [uri]::EscapeDataString($c.Name) + '=' + [uri]::EscapeDataString([string]$c.Value)
    }
  }
  $url = ([uri]$html).AbsoluteUri
  if ($pares.Count) { $url += '?' + ($pares -join '&') }
  $png = Join-Path $pastaSaida ($p.nome + '.png')
  $argumentos = @('--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
            "--user-data-dir=`"$perfil`"", '--force-device-scale-factor=1',
            "--window-size=$tam", '--virtual-time-budget=8000',
            "--screenshot=`"$png`"", "`"$url`"")
  Start-Process -FilePath $browser -ArgumentList $argumentos -Wait -WindowStyle Hidden
  if (Test-Path $png) { Write-Host "ok  $($p.nome).png" } else { Write-Warning "falhou  $($p.nome)" }
}
