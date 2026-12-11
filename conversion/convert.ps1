<#
.SYNOPSIS
    Converts Markdown to styled PDF using Pandoc and the project's CSS templates.
.EXAMPLE
    .\convert.ps1 "notes.md"
    .\convert.ps1 "notes.md" -Template editorial
    .\convert.ps1 "notes.md" -Template modern -OutputPath "custom.pdf"
#>
param (
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$InputFile,

    [Parameter(Position = 1)]
    [ValidateSet("modern", "editorial")]
    [string]$Template = "modern",

    [Parameter(Position = 2)]
    [string]$OutputFile,

    [Parameter(Position = 3)]
    [int]$StartPage = 1
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Resolve absolute input file path
$resolvedInput = Resolve-Path $InputFile -ErrorAction Stop
$inputBase = [System.IO.Path]::GetFileNameWithoutExtension($resolvedInput)
$inputDir = [System.IO.Path]::GetDirectoryName($resolvedInput)

# Resolve output path
if (-not $OutputFile) {
    $OutputFile = Join-Path $inputDir "$inputBase.pdf"
} else {
    if (-not [System.IO.Path]::IsPathRooted($OutputFile)) {
        $OutputFile = Join-Path (Get-Location) $OutputFile
    }
}

# Resolve CSS template
$cssTemplate = Join-Path $scriptDir "templates\$Template.css"
if (-not (Test-Path $cssTemplate)) {
    Write-Error "Template CSS not found at: $cssTemplate"
    exit 1
}

# Locate Chrome or Edge
$chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$edgePath = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$browserPath = ""
if (Test-Path $chromePath) {
    $browserPath = $chromePath
} elseif (Test-Path $edgePath) {
    $browserPath = $edgePath
} else {
    Write-Error "Neither Chrome nor Edge was found for headless PDF printing."
    exit 1
}

$tempHtml = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "pandoc_temp_$([System.Guid]::NewGuid().ToString('N')).html")
$tempHtmlUri = [System.Uri]::new($tempHtml).AbsoluteUri

try {
    Write-Host "Converting '$($resolvedInput.Path)' with '$Template' template..." -ForegroundColor Cyan
    
    # Step 1: Pandoc Markdown -> Standalone HTML with CSS
    pandoc "$($resolvedInput.Path)" -s -c "$cssTemplate" -o "$tempHtml"
    if ($LASTEXITCODE -ne 0) {
        throw "Pandoc compilation failed with exit code $LASTEXITCODE"
    }

    # Inject StartPage counter-reset if greater than 1
    if ($StartPage -gt 1) {
        $htmlContent = Get-Content $tempHtml -Raw -Encoding utf8
        $resetVal = $StartPage - 1
        $counterTag = "<style>:root { counter-reset: page $resetVal; }</style></head>"
        $htmlContent = $htmlContent -replace "</head>", $counterTag
        Set-Content -Path $tempHtml -Value $htmlContent -Encoding utf8
    }

    # Step 2: Headless Browser HTML -> PDF
    $browserArgs = @(
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf=$OutputFile",
        $tempHtmlUri
    )
    Start-Process -FilePath $browserPath -ArgumentList $browserArgs -Wait

    if (Test-Path $OutputFile) {
        $size = (Get-Item $OutputFile).Length
        Write-Host "Success! Created PDF: $OutputFile ($size bytes)" -ForegroundColor Green
    } else {
        throw "PDF creation failed: output file not found."
    }
} finally {
    if (Test-Path $tempHtml) {
        Remove-Item $tempHtml -Force -ErrorAction SilentlyContinue
    }
}
