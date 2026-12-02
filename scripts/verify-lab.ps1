#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"

Write-Host "=== NEXORA Lab Pre-Workshop Verification ===" -ForegroundColor Cyan

Write-Host "1. Checking Docker Engine..."
docker --version
docker compose version

Write-Host "`n2. Checking running containers..."
docker compose ps

Write-Host "`n3. Checking published ports (only 127.0.0.1:8080 should be exposed)..."
docker compose ps --format "table {{.Name}}\t{{.Status}}\t{{.Ports}}"

Write-Host "`n4. Testing /api/health endpoint..."
$health = Invoke-RestMethod -Uri "http://127.0.0.1:8080/api/health" -Method Get
$health | ConvertTo-Json -Compress

Write-Host "`n5. Testing /api/company endpoint..."
$company = Invoke-RestMethod -Uri "http://127.0.0.1:8080/api/company" -Method Get
$company | ConvertTo-Json -Compress

Write-Host "`nVerification completed successfully." -ForegroundColor Green
