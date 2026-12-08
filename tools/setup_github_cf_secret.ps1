#Requires -Version 5.1
<#
.SYNOPSIS
    Zero-leak interactive helper to configure CLOUDFLARE_API_TOKEN for GitHub Actions
    on wzs39/lut-study-site and trigger deploy-cloudflare.yml.

.DESCRIPTION
    Reads CLOUDFLARE_API_TOKEN via Read-Host -AsSecureString, converts it strictly
    in memory without echoing or writing to disk/history, pipes it via stdin to
    `gh secret set CLOUDFLARE_API_TOKEN`, ensures CLOUDFLARE_ACCOUNT_ID is set,
    and dispatches `.github/workflows/deploy-cloudflare.yml`.
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$Repo = "wzs39/lut-study-site"
$AccountId = "9fa91f44941cefd1b75100c91f63611d"

$GhCmd = Get-Command gh -ErrorAction SilentlyContinue
if ($null -ne $GhCmd) {
    $GhExe = $GhCmd.Source
} elseif (Test-Path "C:\Program Files\GitHub CLI\gh.exe") {
    $GhExe = "C:\Program Files\GitHub CLI\gh.exe"
} else {
    throw "GitHub CLI (gh) not found. Install from https://cli.github.com/ and run 'gh auth login'."
}

Write-Host "================================================================"
Write-Host " LUT Study Site v2 - Cloudflare GitHub Actions Secret Setup"
Write-Host "================================================================"
Write-Host ""
Write-Host "Step 1: Create a scoped Cloudflare API Token:"
Write-Host "  1. Open: https://dash.cloudflare.com/profile/api-tokens"
Write-Host "  2. Click 'Create Token' -> Use template 'Edit Cloudflare Workers'."
Write-Host "  3. Under 'Account Permissions', click '+ Add more' and add:"
Write-Host "       Account  |  D1  |  Edit"
Write-Host "  4. Under 'Account Resources', select:"
Write-Host "       Include  |  Specific account ($AccountId)"
Write-Host "  5. Under 'Zone Resources' (if shown by template), keep All zones or specific zone."
Write-Host "  6. Click 'Continue to summary' -> 'Create Token' and copy the token."
Write-Host ""

Write-Host "Step 2: Ensuring CLOUDFLARE_ACCOUNT_ID is configured on $Repo..."
& $GhExe secret set CLOUDFLARE_ACCOUNT_ID -R $Repo --body $AccountId
if ($LASTEXITCODE -ne 0) {
    throw "Failed to set CLOUDFLARE_ACCOUNT_ID via gh secret set."
}

$SecureToken = Read-Host -AsSecureString "Paste CLOUDFLARE_API_TOKEN (input is hidden)"
$Bstr = [System.IntPtr]::Zero
$PlainToken = $null

try {
    $Bstr = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($SecureToken)
    $PlainToken = [System.Runtime.InteropServices.Marshal]::PtrToStringBSTR($Bstr)

    if ([string]::IsNullOrWhiteSpace($PlainToken) -or $PlainToken.Trim().Length -lt 20) {
        throw "ABORT: Token appears empty or too short. No secret was modified."
    }

    Write-Host ""
    Write-Host "Step 3: Piping token securely via stdin to GitHub Actions secret CLOUDFLARE_API_TOKEN..."
    $PlainToken.Trim() | & $GhExe secret set CLOUDFLARE_API_TOKEN -R $Repo
    if ($LASTEXITCODE -ne 0) {
        throw "gh secret set CLOUDFLARE_API_TOKEN exited with non-zero status ($LASTEXITCODE)."
    }
} finally {
    if ($Bstr -ne [System.IntPtr]::Zero) {
        [System.Runtime.InteropServices.Marshal]::ZeroFreeBSTR($Bstr)
    }
    $PlainToken = $null
    $SecureToken = $null
}

Write-Host ""
Write-Host "Step 4: Verifying configured repository secrets (names & timestamps only):"
& $GhExe secret list -R $Repo

Write-Host ""
Write-Host "Step 5: Triggering deploy-cloudflare.yml on main..."
& $GhExe workflow run deploy-cloudflare.yml -R $Repo --ref main
if ($LASTEXITCODE -ne 0) {
    throw "Failed to dispatch deploy-cloudflare.yml."
}

Write-Host ""
Write-Host "[DONE] CLOUDFLARE_API_TOKEN configured and deploy-cloudflare.yml dispatched."
Write-Host "Watch status with: gh run list -R $Repo --workflow deploy-cloudflare.yml --limit 3"
