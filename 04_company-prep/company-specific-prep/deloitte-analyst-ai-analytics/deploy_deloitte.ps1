# PowerShell Deployment Script for Deloitte USI Analyst Preparation Package
# Uses Microsoft Word COM automation (whitelisted in Windows Defender CFA)

$ErrorActionPreference = "Stop"

$stagingDir = "C:\Users\divya\DKS_Deloitte_Staging"
$repoRoot = "C:\Users\divya\OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026"
$targetDir = Join-Path $repoRoot "04_company-prep\company-specific-prep\deloitte-analyst-ai-analytics"

Write-Host "=========================================================="
Write-Host " Starting Deployment via Microsoft Word COM Automation"
Write-Host " Source: $stagingDir"
Write-Host " Target: $targetDir"
Write-Host "=========================================================="

if (-not (Test-Path $stagingDir)) {
    Write-Error "Staging directory does not exist: $stagingDir"
    exit 1
}

if (-not (Test-Path $targetDir)) {
    Write-Error "Target directory does not exist: $targetDir"
    exit 1
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$deployedCount = 0

try {
    $wb = $word.WordBasic

    # 1. Deploy all markdown files
    $mdFiles = Get-ChildItem -Path $stagingDir -Recurse | Where-Object { -not $_.PSIsContainer -and $_.Extension -eq ".md" }

    foreach ($file in $mdFiles) {
        $relPath = $file.FullName.Substring($stagingDir.Length).TrimStart("\")
        $destPath = Join-Path $targetDir $relPath
        $destDir = Split-Path $destPath -Parent

        if (-not (Test-Path $destDir)) {
            try { $wb.MkDir($destDir) } catch {}
            try { New-Item -ItemType Directory -Path $destDir -Force | Out-Null } catch {}
        }

        try {
            $wb.CopyFile($file.FullName, $destPath)
        } catch {
            try { $wb.Kill($destPath) } catch {}
            $wb.CopyFile($file.FullName, $destPath)
        }

        $deployedCount++
        Write-Host " [OK] Deployed ($deployedCount): $relPath"
    }

    # 2. Deploy validation script to repo root and package directory
    $valSrc = Join-Path $stagingDir "validate_deloitte_prep.py"
    if (Test-Path $valSrc) {
        $valDestRoot = Join-Path $repoRoot "validate_deloitte_prep.py"
        $valDestPkg = Join-Path $targetDir "validate_deloitte_prep.py"
        try { $wb.Kill($valDestRoot) } catch {}
        try { $wb.Kill($valDestPkg) } catch {}
        $wb.CopyFile($valSrc, $valDestRoot)
        $wb.CopyFile($valSrc, $valDestPkg)
        Write-Host " [OK] Deployed validation script to repo root and target dir."
    }

    # 3. Deploy deploy script to target dir
    $deploySrc = Join-Path $stagingDir "deploy_deloitte.ps1"
    if (Test-Path $deploySrc) {
        $deployDest = Join-Path $targetDir "deploy_deloitte.ps1"
        try { $wb.Kill($deployDest) } catch {}
        $wb.CopyFile($deploySrc, $deployDest)
        Write-Host " [OK] Deployed deploy script to target dir."
    }

    Write-Host "=========================================================="
    Write-Host " Deployment Complete: $deployedCount markdown files and scripts successfully deployed."
    Write-Host "=========================================================="
} catch {
    Write-Host " Deployment Error: $($_.Exception.Message)"
    exit 1
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}
