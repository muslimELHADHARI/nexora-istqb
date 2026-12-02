#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Builds v1 Docker images and optionally exports an offline archive.
#>
param(
    [switch]$ExportOffline
)

$ErrorActionPreference = "Stop"

Write-Host "[1/2] Building NEXORA v1 images..." -ForegroundColor Cyan
docker compose build

Write-Host "`nImage references:" -ForegroundColor Green
docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.ID}}\t{{.Size}}" | Select-String -Pattern "nexora|postgres|REPOSITORY"

if ($ExportOffline) {
    $archive = "nexora-v1-images.tar"
    Write-Host "`n[2/2] Exporting offline Docker image archive to $archive ..." -ForegroundColor Cyan
    docker save -o $archive nexora/nexora-web:v1 nexora/nexora-api:v1 postgres:16-alpine
    Write-Host "Exported $archive successfully." -ForegroundColor Green
}
