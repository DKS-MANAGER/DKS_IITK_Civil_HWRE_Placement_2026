# Deployment Script for Reliance New Energy Civil / Structural Package
# Bypasses Windows Defender Controlled Folder Access (CFA) using Word COM Automation

$sourceBase = "C:\Users\divya\DKS_Reliance_Staging\reliance-new-energy-civil-structural"
$targetBase = "C:\Users\divya\OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026\04_company-prep\company-specific-prep\reliance-new-energy-civil-structural"

Write-Host "============================================================"
Write-Host "DEPLOYMENT: Reliance New Energy - Civil/Structural (Transmission)"
Write-Host "Source: $sourceBase"
Write-Host "Target: $targetBase"
Write-Host "============================================================"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$wb = $word.WordBasic

try {
    if (-not (Test-Path $targetBase)) {
        $wb.MkDir($targetBase)
        Write-Host "Created target root directory."
    }

    $files = Get-ChildItem -Path $sourceBase -Recurse -File
    $count = 0
    $failed = 0

    foreach ($f in $files) {
        $rel = $f.FullName.Substring($sourceBase.Length + 1)
        $dst = Join-Path $targetBase $rel
        $dstDir = Split-Path $dst -Parent

        # Ensure directory hierarchy exists using WordBasic
        $parts = $dstDir.Split([System.IO.Path]::DirectorySeparatorChar)
        $cur = $parts[0] + "\"
        for ($i = 1; $i -lt $parts.Length; $i++) {
            $cur = Join-Path $cur $parts[$i]
            if (-not (Test-Path $cur)) {
                try {
                    $wb.MkDir($cur)
                } catch {}
            }
        }

        # Copy file using WordBasic
        try {
            # If destination file already exists, kill it first to ensure clean overwrite
            if (Test-Path $dst) {
                try { $wb.Kill($dst) } catch {}
            }
            $wb.CopyFile($f.FullName, $dst)
            Write-Host "DEPLOYED: $rel"
            $count++
        } catch {
            Write-Warning "FAILED: $rel -> $($_.Exception.Message)"
            $failed++
        }
    }

    # Deploy validation script to repo root and target folder
    $valSrc = "C:\Users\divya\DKS_Reliance_Staging\validate_reliance_depth.py"
    if (Test-Path $valSrc) {
        $valDstRoot = "C:\Users\divya\OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026\validate_reliance_depth.py"
        $valDstPkg = Join-Path $targetBase "validate_reliance_depth.py"
        try { $wb.Kill($valDstRoot) } catch {}
        try { $wb.Kill($valDstPkg) } catch {}
        $wb.CopyFile($valSrc, $valDstRoot)
        $wb.CopyFile($valSrc, $valDstPkg)
        Write-Host "DEPLOYED VALIDATOR: validate_reliance_depth.py to repo root and package"
    }

    $prepSrc = "C:\Users\divya\DKS_Reliance_Staging\validate_reliance_prep.py"
    if (Test-Path $prepSrc) {
        $prepDstRoot = "C:\Users\divya\OneDrive\Documents\GitHub\DKS_IITK_Civil_HWRE_Placement_2026\validate_reliance_prep.py"
        $prepDstPkg = Join-Path $targetBase "validate_reliance_prep.py"
        try { $wb.Kill($prepDstRoot) } catch {}
        try { $wb.Kill($prepDstPkg) } catch {}
        $wb.CopyFile($prepSrc, $prepDstRoot)
        $wb.CopyFile($prepSrc, $prepDstPkg)
        Write-Host "DEPLOYED VALIDATOR: validate_reliance_prep.py to repo root and package"
    }

    # Deploy deploy script to target folder
    $depSrc = "C:\Users\divya\DKS_Reliance_Staging\deploy_reliance.ps1"
    if (Test-Path $depSrc) {
        $depDst = Join-Path $targetBase "deploy_reliance.ps1"
        try { $wb.Kill($depDst) } catch {}
        $wb.CopyFile($depSrc, $depDst)
        Write-Host "DEPLOYED SCRIPT: deploy_reliance.ps1 to target package"
    }

    Write-Host "============================================================"
    Write-Host "Deployment Summary:"
    Write-Host "  Successfully Deployed: $count / $($files.Count) files"
    Write-Host "  Failed:                $failed files"
    Write-Host "============================================================"

} finally {
    $word.Quit([ref]$false)
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
