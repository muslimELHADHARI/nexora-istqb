#!/usr/bin/env bash
set -euo pipefail

echo "=== NEXORA Lab Pre-Workshop Verification ==="

echo "1. Checking Docker Engine..."
docker --version
docker compose version

echo ""
echo "2. Checking running containers..."
docker compose ps

echo ""
echo "3. Testing /api/health endpoint..."
curl -fsS http://127.0.0.1:8080/api/health
echo ""

echo ""
echo "4. Testing /api/company endpoint..."
curl -fsS http://127.0.0.1:8080/api/company
echo ""

echo ""
echo "Verification completed successfully."
