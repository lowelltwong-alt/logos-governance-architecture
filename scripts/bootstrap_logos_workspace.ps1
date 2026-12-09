<#
.SYNOPSIS
  Set up or check the local Logos workspace described in governance/LOGOS_WORKSPACE.yaml.

.DESCRIPTION
  Default run: clones any missing family repo into the workspace root and reports
  each checkout's branch, ahead/behind count against origin/main, and uncommitted
  changes. It never deletes, moves, resets or overwrites anything.

  -VaultManifest <repo>: prints a local-vault manifest (relative path, bytes, sha256)
  for <vault>\<repo> in the YAML shape the workspace standard expects. Paste it into
  that repo's .ai/control/local_vault_manifest.yaml on a branch and open a PR.
  File contents are never read into the output.

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File scripts\bootstrap_logos_workspace.ps1
.EXAMPLE
  powershell -File scripts\bootstrap_logos_workspace.ps1 -VaultManifest logos-scripture-graph
#>
param(
  [string]$Root = (Join-Path $env:USERPROFILE 'Logos'),
  [string]$Vault = $(if ($env:OneDrive) { Join-Path $env:OneDrive 'Logos-local-vault' } else { Join-Path $env:USERPROFILE 'Logos-local-vault' }),
  [string]$VaultManifest = ''
)
$ErrorActionPreference = 'Stop'

$Repos = @(
  'logos-governance-architecture',
  'logos-scripture-graph',
  'logos-boundary-literature',
  'logos-doctrine-genealogy',
  'airca-fractal-decision-architecture'
)
$Owner = 'https://github.com/lowelltwong-alt'

if ($VaultManifest) {
  $dir = Join-Path $Vault $VaultManifest
  if (-not (Test-Path $dir)) { Write-Error "No vault folder at $dir" }
  "schema_version: local_vault_manifest.v1"
  "repo: $VaultManifest"
  "generated_at: `"$((Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ'))`""
  "files:"
  Get-ChildItem -Path $dir -Recurse -File | Sort-Object FullName | ForEach-Object {
    $rel = $_.FullName.Substring($dir.Length).TrimStart('\', '/') -replace '\\', '/'
    $hash = (Get-FileHash -Algorithm SHA256 -Path $_.FullName).Hash.ToLower()
    "  - relative_path: `"$rel`""
    "    bytes: $($_.Length)"
    "    sha256: $hash"
    "    task_id: null"
    "    why_local_only: null"
  }
  exit 0
}

if ($env:OneDrive -and $Root.StartsWith($env:OneDrive, [System.StringComparison]::OrdinalIgnoreCase)) {
  Write-Warning "Workspace root $Root is inside OneDrive. The standard keeps git checkouts outside cloud sync."
}
New-Item -ItemType Directory -Force -Path $Root | Out-Null
New-Item -ItemType Directory -Force -Path $Vault | Out-Null

foreach ($r in $Repos) {
  $path = Join-Path $Root $r
  if (-not (Test-Path (Join-Path $path '.git'))) {
    if (Test-Path $path) { Write-Warning "$path exists but is not a git checkout; skipped."; continue }
    Write-Host "Cloning $r ..."
    git clone "$Owner/$r.git" $path
    continue
  }
  git -C $path fetch --quiet origin main
  $branch = git -C $path rev-parse --abbrev-ref HEAD
  $counts = (git -C $path rev-list --left-right --count "HEAD...origin/main") -split '\s+'
  $dirty = (git -C $path status --porcelain | Measure-Object).Count
  Write-Host ("{0,-38} branch={1} ahead={2} behind={3} uncommitted={4}" -f $r, $branch, $counts[0], $counts[1], $dirty)
}
Write-Host "Workspace: $Root"
Write-Host "Local-only vault: $Vault"
