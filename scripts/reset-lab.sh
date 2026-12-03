#!/usr/bin/env bash
set -euo pipefail

echo "============================================================"
echo " WARNING: NEXORA LAB DATABASE RESET"
echo "============================================================"
echo "This operation will stop the NEXORA lab containers and DELETE"
echo "the persistent lab database volume ('nexora_pgdata')."
echo "All profile edits, test sessions, and audit logs will be lost."
echo "Unrelated Docker containers and volumes will NOT be affected."
echo ""

read -r -p "Type 'RESET' to continue: " confirm
if [ "${confirm}" != "RESET" ]; then
    echo "Reset cancelled."
    exit 0
fi

echo ""
echo "[1/3] Stopping NEXORA lab services..."
docker compose down

echo "[2/3] Removing lab database volume (nexora_pgdata)..."
docker volume rm nexora_pgdata >/dev/null 2>&1 || true

echo "[3/3] Recreating and starting NEXORA lab services..."
docker compose up -d

echo ""
echo "Waiting for health checks..."
sleep 5
docker compose ps

echo ""
echo "NEXORA lab has been reset. Access http://localhost:8080"
