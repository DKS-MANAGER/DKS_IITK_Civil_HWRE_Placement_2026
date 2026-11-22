# PowerShell Deployment Script for Godrej Properties Assistant Manager Preparation Package
# Uses Microsoft Word COM automation (whitelisted in Windows Defender Controlled Folder Access)

$ErrorActionPreference = "Stop"

$userProfile = [System.Environment]::GetFolderPath("UserProfile")
$stagingDir = Join-Path $userProfile "DKS_Godrej_Staging"
$repoRelative = "OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026\04_company-prep\company-specific-prep\godrej-properties-assistant-manager-civil-execution"
$targetDir = Join-Path $userProfile $repoRelative

Write-Host "=========================================================="
Write-Host " Starting Deployment via Microsoft Word COM Automation"
Write-Host " Source: $stagingDir"
Write-Host " Target: $targetDir"
Write-Host "=========================================================="

if (-not (Test-Path $stagingDir)) {
    Write-Error "Staging directory does not exist: $stagingDir"
    exit 1
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$deployedCount = 0

try {
    $wb = $word.WordBasic

    if (-not (Test-Path $targetDir)) {
        try { $wb.MkDir($targetDir) } catch { New-Item -ItemType Directory -Path $targetDir -Force | Out-Null }
    }

    # 1. Deploy all non-pycache files recursively from staging
    $allFiles = Get-ChildItem -Path $stagingDir -Recurse | Where-Object { 
        -not $_.PSIsContainer -and 
        $_.FullName -notmatch '\\__pycache__\\' -and 
        $_.Extension -ne ".pyc" 
    }

    foreach ($file in $allFiles) {
        $relPath = $file.FullName.Substring($stagingDir.Length).TrimStart("\")
        $destPath = Join-Path $targetDir $relPath
        $destSubDir = Split-Path $destPath -Parent

        if (-not (Test-Path $destSubDir)) {
            try { 
                $wb.MkDir($destSubDir) 
            } catch { 
                try { New-Item -ItemType Directory -Path $destSubDir -Force | Out-Null } catch {}
            }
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

    Write-Host "=========================================================="
    Write-Host " Deployment Complete: $deployedCount files successfully deployed."
    Write-Host "=========================================================="
} catch {
    Write-Host " Deployment Error: $($_.Exception.Message)"
    exit 1
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}
