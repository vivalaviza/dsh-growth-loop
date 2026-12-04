# Creates the repo (if missing) and uploads every file via GitHub REST API.
# No git required. ASCII-only on purpose: Windows PowerShell 5.1 misreads
# UTF-8 .ps1 files without a BOM and fails to parse them.
#
# Usage (ExecutionPolicy bypass needed on default Windows):
#   $env:GH_TOKEN = (read it from a secret store, never type it inline)
#   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\publish.ps1
#       [-Repo 'dsh-growth-loop'] [-Private]
#
# Token comes from $env:GH_TOKEN by default so it never lands in the
# PowerShell history file. -Token still works for one-off runs.
# The token is used only for this run; it is never written to disk.

param(
    [string]$Token = $env:GH_TOKEN,
    [string]$Repo = 'dsh-growth-loop',
    [switch]$Private,
    [string]$Description = 'Daily GitHub curation digest for DSH / ComfyUI / token-saving / agent autonomy / academic PPT'
)

if ([string]::IsNullOrWhiteSpace($Token)) {
    throw 'No token. Set $env:GH_TOKEN first, or pass -Token (avoid typing it into an interactive shell).'
}

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Api = 'https://api.github.com'
$TmpDir = Join-Path $env:TEMP ('dsh-publish-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $TmpDir | Out-Null

function Invoke-GH {
    param([string]$Method = 'GET', [string]$Url, [object]$Body = $null)
    $curlArgs = @(
        '-sS', '-X', $Method,
        '-H', "Authorization: Bearer $Token",
        '-H', 'Accept: application/vnd.github+json',
        '-H', 'X-GitHub-Api-Version: 2022-11-28',
        '-H', 'User-Agent: dsh-publish'
    )
    if ($null -ne $Body) {
        $json = $Body | ConvertTo-Json -Depth 8 -Compress
        $bodyFile = Join-Path $TmpDir ('body-' + [guid]::NewGuid().ToString('N') + '.json')
        [System.IO.File]::WriteAllText($bodyFile, $json, (New-Object System.Text.UTF8Encoding($false)))
        $curlArgs += @('--data-binary', "@$bodyFile", '-H', 'Content-Type: application/json; charset=utf-8')
    }
    $curlArgs += $Url
    $raw = & curl.exe @curlArgs
    if ($LASTEXITCODE -ne 0) { throw "curl failed ($LASTEXITCODE) for $Method $Url" }
    if ([string]::IsNullOrWhiteSpace($raw)) { return $null }
    return $raw | ConvertFrom-Json
}

try {
    Write-Host '[1/4] checking token ...'
    $me = Invoke-GH -Url "$Api/user"
    if (-not $me.login) { throw 'token invalid or missing scopes' }
    $owner = $me.login
    Write-Host "      -> $owner"

    Write-Host '[2/4] creating repo (skip if exists) ...'
    try {
        $created = Invoke-GH -Method 'POST' -Url "$Api/user/repos" -Body @{
            name        = $Repo
            private     = [bool]$Private
            description = $Description
            auto_init   = $false
        }
        Write-Host "      -> created $($created.html_url)"
    }
    catch {
        Write-Host "      -> create skipped: $($_.Exception.Message)"
    }

    Write-Host '[3/4] uploading files ...'
    $files = Get-ChildItem -Path $RepoRoot -Recurse -File | Where-Object {
        $_.Name -ne 'publish.local.json' -and
        $_.FullName -notmatch '\\(\.git|__pycache__|\.pytest_cache)\\'
    }
    $count = 0
    foreach ($f in $files) {
        $rel = $f.FullName.Substring($RepoRoot.Length + 1).Replace('\', '/')
        $sha = $null
        try {
            $existing = Invoke-GH -Url "$Api/repos/$owner/$Repo/contents/$rel"
            if ($existing -and $existing.sha) { $sha = $existing.sha }
        }
        catch { }
        $payload = @{
            message = "seed: $rel"
            content = [Convert]::ToBase64String([System.IO.File]::ReadAllBytes($f.FullName))
        }
        if ($sha) { $payload.sha = $sha }
        Invoke-GH -Method 'PUT' -Url "$Api/repos/$owner/$Repo/contents/$rel" -Body $payload | Out-Null
        $count++
        Write-Host "      + $rel"
    }

    Write-Host '[4/4] done'
    Write-Host ''
    Write-Host "repo:    https://github.com/$owner/$Repo"
    Write-Host "actions: https://github.com/$owner/$Repo/actions/workflows/daily.yml"
    Write-Host "raw:     https://raw.githubusercontent.com/$owner/$Repo/main/digest/latest.md"
    Write-Host ''
    Write-Host 'next: Actions -> daily-digest -> Run workflow (first manual run).'
    Write-Host "uploaded $count files."
}
finally {
    Remove-Item -Recurse -Force $TmpDir -ErrorAction SilentlyContinue
}
