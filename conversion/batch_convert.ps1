<#
.SYNOPSIS
    Recursively converts all Markdown (.md) files in a folder into PDF or DOCX,
    preserving the exact directory structure.

.EXAMPLE
    .\batch_convert.ps1 -SourceFolder "d:\Data\Github\course\sessions\.md\2"
    .\batch_convert.ps1 -SourceFolder ".\docs" -DestinationFolder ".\docs_pdf" -Template modern
    .\batch_convert.ps1 -SourceFolder ".\notes" -Format docx
#>
param (
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$SourceFolder,

    [Parameter(Position = 1)]
    [string]$DestinationFolder,

    [Parameter(Position = 2)]
    [ValidateSet("modern", "editorial")]
    [string]$Template = "modern",

    [Parameter(Position = 3)]
    [ValidateSet("pdf", "docx")]
    [string]$Format = "pdf",

    [Parameter(Position = 4)]
    [int]$StartPage = 1
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# 1. Resolve source folder
if (-not (Test-Path $SourceFolder)) {
    Write-Error "Source folder does not exist: $SourceFolder"
    exit 1
}
$resolvedSource = (Resolve-Path $SourceFolder).Path

# 2. Resolve destination folder
if (-not $DestinationFolder) {
    $parent = Split-Path -Parent $resolvedSource
    $baseName = Split-Path -Leaf $resolvedSource
    $DestinationFolder = Join-Path $parent "${baseName}_$Format"
} elseif (-not [System.IO.Path]::IsPathRooted($DestinationFolder)) {
    $DestinationFolder = Join-Path (Get-Location) $DestinationFolder
}

# 3. Locate Chrome or Edge if format is PDF
$browserPath = ""
if ($Format -eq "pdf") {
    $chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
    $edgePath = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if (Test-Path $chromePath) {
        $browserPath = $chromePath
    } elseif (Test-Path $edgePath) {
        $browserPath = $edgePath
    } else {
        Write-Error "Neither Chrome nor Edge was found for headless PDF printing."
        exit 1
    }
}

# 4. Locate CSS template
$cssTemplate = Join-Path $scriptDir "templates\$Template.css"
if ($Format -eq "pdf" -and -not (Test-Path $cssTemplate)) {
    Write-Error "Template CSS not found at: $cssTemplate"
    exit 1
}

# 5. Discover all .md files recursively
$mdFiles = Get-ChildItem -Path $resolvedSource -Filter "*.md" -Recurse -File
if ($mdFiles.Count -eq 0) {
    Write-Warning "No .md files found in: $resolvedSource"
    exit 0
}

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " Batch Markdown to $Format Converter" -ForegroundColor Cyan
Write-Host " Source:      $resolvedSource" -ForegroundColor Gray
Write-Host " Destination: $DestinationFolder" -ForegroundColor Gray
Write-Host " Template:    $Template" -ForegroundColor Gray
Write-Host " Total Files: $($mdFiles.Count)" -ForegroundColor Gray
Write-Host "==========================================================" -ForegroundColor Cyan

$successCount = 0
$failCount = 0
$totalCount = $mdFiles.Count
$counter = 0

foreach ($file in $mdFiles) {
    $counter++
    # Calculate relative path from source folder
    $relPath = [System.IO.Path]::GetRelativePath($resolvedSource, $file.FullName)
    $ext = if ($Format -eq "pdf") { ".pdf" } else { ".docx" }
    $relOutPath = [System.IO.Path]::ChangeExtension($relPath, $ext)
    $targetFile = [System.IO.Path]::Combine($DestinationFolder, $relOutPath)
    $targetDir = [System.IO.Path]::GetDirectoryName($targetFile)

    # Ensure target subdirectory exists
    if (-not (Test-Path $targetDir)) {
        New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
    }

    Write-Host "[$counter/$totalCount] Converting: $relPath" -NoNewline

    try {
        if ($Format -eq "pdf") {
            $tempHtml = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "batch_temp_$([System.Guid]::NewGuid().ToString('N')).html")
            $tempHtmlUri = [System.Uri]::new($tempHtml).AbsoluteUri

            # Compile Markdown to styled HTML
            pandoc "$($file.FullName)" -s -c "$cssTemplate" -o "$tempHtml"
            if ($LASTEXITCODE -ne 0) {
                throw "Pandoc HTML generation failed"
            }

            # Inject StartPage counter-reset if greater than 1
            if ($StartPage -gt 1) {
                $htmlContent = Get-Content $tempHtml -Raw -Encoding utf8
                $resetVal = $StartPage - 1
                $counterTag = "<style>:root { counter-reset: page $resetVal; }</style></head>"
                $htmlContent = $htmlContent -replace "</head>", $counterTag
                Set-Content -Path $tempHtml -Value $htmlContent -Encoding utf8
            }

            # Print to PDF using Headless Chrome/Edge
            $browserArgs = @(
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                "--print-to-pdf=$targetFile",
                $tempHtmlUri
            )
            Start-Process -FilePath $browserPath -ArgumentList $browserArgs -Wait

            if (Test-Path $tempHtml) {
                Remove-Item $tempHtml -Force -ErrorAction SilentlyContinue
            }

            if (-not (Test-Path $targetFile)) {
                throw "Output PDF file not generated"
            }
        } else {
            # Word DOCX conversion
            pandoc "$($file.FullName)" -o "$targetFile"
            if ($LASTEXITCODE -ne 0) {
                throw "Pandoc DOCX generation failed"
            }
        }

        Write-Host " -> Done!" -ForegroundColor Green
        $successCount++
    } catch {
        Write-Host " -> FAILED: $($_.Exception.Message)" -ForegroundColor Red
        $failCount++
    }
}

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "Batch Conversion Complete!" -ForegroundColor Cyan
Write-Host "Successfully converted: $successCount / $totalCount" -ForegroundColor Green
if ($failCount -gt 0) {
    Write-Host "Failed: $failCount" -ForegroundColor Red
}
Write-Host "Output saved to: $DestinationFolder" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan
