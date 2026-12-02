#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Resets the NEXORA Enterprise Security Testing Lab to its initial state.
.DESCRIPTION
    Stops lab containers, removes ONLY the nexora_pgdata volume, and recreates
    the environment so PostgreSQL reinitializes the schema and synthetic data.
#>

$ErrorActionPreference = "Stop"

Write-Host "============================================================" -ForegroundColor Yellow
Write-Host " WARNING: NEXORA LAB DATABASE RESET" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Yellow
Write-Host "This operation will stop the NEXORA lab containers and DELETE"
Write-Host "the persistent lab database volume ('nexora_pgdata')."
Write-Host "All profile edits, test sessions, and audit logs will be lost."
Write-Host "Unrelated Docker containers and volumes will NOT be affected."
Write-Host ""

$confirm = Read-Host "Type 'RESET' to continue"
if ($confirm -ne "RESET") {
    Write-Host "Reset cancelled." -ForegroundColor Cyan
    exit 0
}

Write-Host "`n[1/3] Stopping NEXORA lab services..." -ForegroundColor Cyan
docker compose down

Write-Host "[2/3] Removing lab database volume (nexora_pgdata)..." -ForegroundColor Cyan
docker volume rm nexora_pgdata 2>$null | Out-Null

Write-Host "[3/3] Recreating and starting NEXORA lab services..." -ForegroundColor Cyan
docker compose up -d

Write-Host "`nWaiting for health checks..." -ForegroundColor Cyan
Start-Sleep -Seconds 5
docker compose ps

Write-Host "`nNEXORA lab has been reset. Access http://localhost:8080" -ForegroundColor Green
