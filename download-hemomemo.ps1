# Hemomemo Ultra-People v5.3.0 - one-click downloader / extractor
# Usage:
#   powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1
#   powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1 -Mode 7z
#   powershell -ExecutionPolicy Bypass -File .\download-hemomemo.ps1 -Mode rar
#
# The script downloads the official GitHub Release assets, verifies SHA-256
# against the published checksum list, and extracts them into one folder.
# It downloads BOTH parts into the same folder, then extracts only .7z.001 or
# part1.rar; 7-Zip/WinRAR combines the parts automatically.

[CmdletBinding()]
param(
    [ValidateSet('menu', '7z', 'rar')]
    [string]$Mode = 'menu',
    [string]$Dest = '',
    [switch]$RemoveArchive
)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$Release = 'https://github.com/noity0/hemomemo-ai/releases/download/v5.3.0-people'
$SumsUrl = 'https://raw.githubusercontent.com/noity0/hemomemo-ai/main/SHA256SUMS-v5.3.0.txt'
$SevenZ1Name = 'HemomemoUltra-People-v5.3.0.7z.001'
$SevenZ2Name = 'HemomemoUltra-People-v5.3.0.7z.002'
$Rar1Name = 'HemomemoUltra-People-v5.3.0.part1.rar'
$Rar2Name = 'HemomemoUltra-People-v5.3.0.part2.rar'

# Minimum sane sizes (bytes) - protects against an HTML error page saved as
# a "download". Exact sizes are on the release page.
$MinSizes = @{
    $SevenZ1Name = 1500000000
    $SevenZ2Name = 300000000
    $Rar1Name    = 1500000000
    $Rar2Name    = 300000000
}

$BaseDir = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
if (-not $Dest) { $Dest = Join-Path $BaseDir 'HemomemoUltra-People' }
$ArchiveDir = Join-Path $BaseDir 'Hemomemo-Archives'

$script:ExpectedHashes = @{}

function Write-Step([string]$Text) {
    Write-Host ''
    Write-Host "==> $Text" -ForegroundColor Cyan
}

function Get-ExpectedHashes {
    param([string]$Url)
    try {
        $resp = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 30
        $map = @{}
        foreach ($line in (($resp.Content -as [string]) -split "`n")) {
            if ($line -match '^\s*([0-9A-Fa-f]{64})\s+\*?(.+?)\s*$') {
                $map[$matches[2].Trim()] = $matches[1].ToUpperInvariant()
            }
        }
        if ($map.Count -gt 0) {
            Write-Host "Loaded $($map.Count) SHA-256 checksum(s) from the official list." -ForegroundColor DarkGray
            return $map
        }
        Write-Warning "Checksum list was empty: $Url"
        return @{}
    } catch {
        Write-Warning "Could not fetch the SHA-256 list ($Url). Continuing with size checks only."
        return @{}
    }
}

function Get-Sha256([string]$Path) {
    return (Get-FileHash -Path $Path -Algorithm SHA256).Hash.ToUpperInvariant()
}

function Find-SevenZip {
    $candidates = @(
        (Join-Path $env:ProgramFiles '7-Zip\7z.exe'),
        (Join-Path ${env:ProgramFiles(x86)} '7-Zip\7z.exe'),
        'C:\Program Files\7-Zip\7z.exe',
        'C:\Program Files (x86)\7-Zip\7z.exe'
    )
    foreach ($c in $candidates) {
        if ($c -and (Test-Path $c)) { return $c }
    }
    $cmd = Get-Command 7z.exe -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

function Find-WinRar {
    $candidates = @(
        (Join-Path $env:ProgramFiles 'WinRAR\WinRAR.exe'),
        (Join-Path ${env:ProgramFiles(x86)} 'WinRAR\WinRAR.exe'),
        'C:\Program Files\WinRAR\WinRAR.exe',
        'C:\Program Files (x86)\WinRAR\WinRAR.exe'
    )
    foreach ($c in $candidates) {
        if ($c -and (Test-Path $c)) { return $c }
    }
    $cmd = Get-Command winrar.exe -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

function Assert-DiskSpace([string]$Path) {
    $root = [System.IO.Path]::GetPathRoot((Resolve-Path -LiteralPath (Split-Path -Parent $Path)).Path)
    $drive = Get-PSDrive -Name $root.TrimEnd(':\') -ErrorAction SilentlyContinue
    if ($drive) {
        $freeGb = [math]::Round($drive.Free / 1GB, 2)
        if ($freeGb -lt 10) {
            throw "Only $freeGb GB free on $root. At least 10 GB is required (archive + extracted files + temporary space)."
        }
        Write-Host "Free space on $root : $freeGb GB" -ForegroundColor DarkGray
    }
}

function Download-File([string]$Url, [string]$OutFile, [string]$Label) {
    $name = Split-Path $OutFile -Leaf
    $expected = $script:ExpectedHashes[$name]
    $min = $MinSizes[$name]

    if (Test-Path $OutFile) {
        $size = (Get-Item $OutFile).Length
        Write-Host "Found existing $Label : $OutFile ($('{0:N0}' -f $size) bytes)" -ForegroundColor DarkGray
        if ($expected) {
            if ((Get-Sha256 $OutFile) -eq $expected) {
                Write-Host "$Label already downloaded and SHA-256 matches." -ForegroundColor Green
                return
            }
            Write-Host "$Label exists but its SHA-256 does not match; re-downloading." -ForegroundColor Yellow
        } elseif ($min -and $size -ge $min) {
            Write-Host "$Label exists with a plausible size (checksum list unavailable)." -ForegroundColor Yellow
            return
        } else {
            Write-Host "$Label looks incomplete; re-downloading." -ForegroundColor Yellow
        }
        Remove-Item $OutFile -Force
    }

    Write-Step "Downloading $Label"
    Write-Host $Url -ForegroundColor DarkGray
    $curl = Get-Command curl.exe -ErrorAction SilentlyContinue
    if ($curl) {
        & $curl.Source -L --fail --retry 3 --retry-delay 2 -C - -o $OutFile $Url
        if ($LASTEXITCODE -ne 0) { throw "curl failed with exit code $LASTEXITCODE for $Url" }
    } else {
        Invoke-WebRequest -Uri $Url -OutFile $OutFile -UseBasicParsing
    }

    if (-not (Test-Path $OutFile)) { throw "Download did not create $OutFile" }
    $size = (Get-Item $OutFile).Length
    Write-Host ("Downloaded {0:N0} bytes" -f $size) -ForegroundColor DarkGray

    if ($min -and $size -lt $min) {
        Remove-Item $OutFile -Force -ErrorAction SilentlyContinue
        throw "$Label is only $size bytes - this looks like an error page or a partial download. File deleted; check the release page and try again."
    }

    if ($expected) {
        Write-Step "Verifying $Label SHA-256"
        $actual = Get-Sha256 $OutFile
        if ($actual -ne $expected) {
            Remove-Item $OutFile -Force -ErrorAction SilentlyContinue
            throw "$Label SHA-256 mismatch. Expected $expected, got $actual. File deleted; download again."
        }
        Write-Host "SHA-256 OK: $actual" -ForegroundColor Green
    } else {
        Write-Host "SHA-256 list unavailable; size check passed ($('{0:N0}' -f $size) bytes)." -ForegroundColor Yellow
    }
}

function Extract-SevenZ([string]$Part1, [string]$Part2, [string]$Target) {
    if (-not (Test-Path $Part1)) { throw "Missing $Part1" }
    if (-not (Test-Path $Part2)) { throw "Missing $Part2 - both 7z parts are required." }
    if ((Split-Path $Part1 -Parent) -ne (Split-Path $Part2 -Parent)) {
        throw "Both 7z parts must be in the same folder."
    }

    New-Item -ItemType Directory -Force -Path $Target | Out-Null
    $sevenZip = Find-SevenZip
    $winRar = Find-WinRar
    if ($sevenZip) {
        Write-Step "Extracting both 7z parts with 7-Zip (part2 is read automatically)"
        & $sevenZip x -y "-o$Target" $Part1
        if ($LASTEXITCODE -ne 0) { throw "7-Zip extraction failed (exit $LASTEXITCODE)." }
        return
    }
    if ($winRar) {
        Write-Step "Extracting both 7z parts with WinRAR (7z is supported)"
        & $winRar x -y $Part1 "$Target\"
        if ($LASTEXITCODE -ne 0) { throw "WinRAR extraction failed (exit $LASTEXITCODE)." }
        return
    }
    throw "Neither 7-Zip nor WinRAR was found. Install 7-Zip (https://www.7-zip.org/) and run again."
}

function Extract-Rar([string]$Part1, [string]$Part2, [string]$Target) {
    if (-not (Test-Path $Part1)) { throw "Missing $Part1" }
    if (-not (Test-Path $Part2)) { throw "Missing $Part2 - both parts are required." }
    if ((Split-Path $Part1 -Parent) -ne (Split-Path $Part2 -Parent)) {
        throw "Both RAR parts must be in the same folder."
    }

    New-Item -ItemType Directory -Force -Path $Target | Out-Null
    $winRar = Find-WinRar
    $sevenZip = Find-SevenZip
    if ($winRar) {
        Write-Step "Extracting both RAR parts with WinRAR (part2 is read automatically)"
        & $winRar x -y $Part1 "$Target\"
        if ($LASTEXITCODE -ne 0) { throw "WinRAR extraction failed (exit $LASTEXITCODE)." }
        return
    }
    if ($sevenZip) {
        Write-Step "Extracting both RAR parts with 7-Zip (part2 is read automatically)"
        & $sevenZip x -y "-o$Target" $Part1
        if ($LASTEXITCODE -ne 0) { throw "7-Zip extraction failed (exit $LASTEXITCODE)." }
        return
    }
    throw "Neither WinRAR nor 7-Zip was found. Install WinRAR or 7-Zip and run again."
}

function Show-Result([string]$Target) {
    $exe = Get-ChildItem -Path $Target -Recurse -Filter 'Hemomemo-Ultra-People.exe' -ErrorAction SilentlyContinue |
        Select-Object -First 1
    Write-Host ''
    if ($exe) {
        Write-Host "DONE. App EXE: $($exe.FullName)" -ForegroundColor Green
        Write-Host "Double-click the EXE. Start is fast; the local brain loads when you send your first message." -ForegroundColor Green
        Write-Host "SmartScreen: More info -> Run anyway (the app is not store-signed)." -ForegroundColor DarkGray
    } else {
        Write-Host "Extraction finished, but Hemomemo-Ultra-People.exe was not found under $Target." -ForegroundColor Yellow
        Write-Host "Open the folder and check the extraction result." -ForegroundColor Yellow
    }
    Write-Host "Folder: $Target" -ForegroundColor Cyan
}

# --- main ---------------------------------------------------------------
Write-Host ''
Write-Host 'Hemomemo Ultra-People v5.3.0' -ForegroundColor White
Write-Host '100% local AI - official downloader' -ForegroundColor DarkGray
Write-Host ''

if ($Mode -eq 'menu') {
    Write-Host 'Choose a package format:' -ForegroundColor White
    Write-Host '  1) 7z Ultra  - 2 parts, both required (recommended, smallest)'
    Write-Host '  2) WinRAR    - 2 parts, both required (auto-combined on extract)'
    $choice = Read-Host 'Enter 1 or 2'
    switch ($choice.Trim()) {
        '1' { $Mode = '7z' }
        '2' { $Mode = 'rar' }
        default { throw 'Please enter 1 or 2.' }
    }
}

$script:ExpectedHashes = Get-ExpectedHashes $SumsUrl
New-Item -ItemType Directory -Force -Path $ArchiveDir | Out-Null
Assert-DiskSpace (Join-Path $ArchiveDir 'x')

if ($Mode -eq '7z') {
    $part1 = Join-Path $ArchiveDir $SevenZ1Name
    $part2 = Join-Path $ArchiveDir $SevenZ2Name
    Download-File "$Release/$SevenZ1Name" $part1 '7z part 1'
    Download-File "$Release/$SevenZ2Name" $part2 '7z part 2'
    Extract-SevenZ $part1 $part2 $Dest
    if ($RemoveArchive) {
        Remove-Item $part1 -Force -ErrorAction SilentlyContinue
        Remove-Item $part2 -Force -ErrorAction SilentlyContinue
    }
} else {
    $part1 = Join-Path $ArchiveDir $Rar1Name
    $part2 = Join-Path $ArchiveDir $Rar2Name
    Download-File "$Release/$Rar1Name" $part1 'WinRAR part 1'
    Download-File "$Release/$Rar2Name" $part2 'WinRAR part 2'
    Extract-Rar $part1 $part2 $Dest
    if ($RemoveArchive) {
        Remove-Item $part1 -Force -ErrorAction SilentlyContinue
        Remove-Item $part2 -Force -ErrorAction SilentlyContinue
    }
}

Show-Result $Dest
