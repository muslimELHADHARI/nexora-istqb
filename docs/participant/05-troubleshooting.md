# Troubleshooting Guide

## Port `8080` Already in Use
**Symptom:** `Bind for 127.0.0.1:8080 failed: port is already allocated`  
**Fix:** Edit `.env` and set `NEXORA_PORT=8081` (or stop the conflicting process), then run `docker compose up -d`. Access the portal at `http://localhost:8081`.

## Windows Docker Desktop / WSL2 Issues
- Ensure **WSL2 backend** is enabled in Docker Desktop Settings.
- If `01-init.sh` fails with `\r` line-ending errors, ensure Git did not convert `.sh` files to CRLF (`git config --global core.autocrlf input`) or re-run `scripts/reset-lab.ps1`.

## Linux Docker Permission Denied
**Symptom:** `permission denied while trying to connect to the Docker daemon socket`  
**Fix:** Add your user to the `docker` group (`sudo usermod -aG docker $USER`) and start a new shell session.

## `nexora-api` Unhealthy or Waiting for Database
**Fix:** Check logs with `docker compose logs nexora-db nexora-api`. If the database volume was partially initialized, run `scripts/reset-lab.sh` (or `.ps1`) to cleanly reinitialize `nexora_pgdata`.

## OWASP ZAP Cannot Reach `localhost:8080`
- If running ZAP on the host OS, target `http://localhost:8080` or `http://127.0.0.1:8080`.
- If running ZAP inside a separate Docker container, `localhost` refers to ZAP's own container; either run ZAP on the host or use `host.docker.internal:8080` (with `NEXORA_BIND_IP=0.0.0.0` only if needed on Linux).
