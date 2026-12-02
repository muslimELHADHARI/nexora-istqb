# NEXORA Lab Deployment & Management Guide

## Prerequisites
- **Docker Engine** (Linux) or **Docker Desktop** (Windows/macOS)
- **Docker Compose** (`docker compose version`)
- **Web Browser** (Firefox or Chrome)
- **OWASP ZAP** (for automated scanning)
- **Recommended:** `curl`, Browser DevTools, Git

---

## 1. Initial Setup

1. Clone or extract the workshop repository and enter the directory:
   ```bash
   cd nexora-workshop
   ```
2. Create your environment file from the template:
   ```bash
   cp .env.example .env
   ```
3. Start the environment:
   - **Using pre-built Docker Hub images (recommended for workshop):**
     ```bash
     docker compose -f docker-compose.participant.yml pull
     docker compose -f docker-compose.participant.yml up -d
     ```
   - **Or if building locally:**
     ```bash
     docker compose up -d --build
     ```
4. Verify all services are healthy:
   ```bash
   docker compose ps
   curl http://localhost:8080/api/health
   ```
   Expected response:
   ```json
   {"database":"connected","service":"nexora-api","status":"ok"}
   ```
5. Open `http://localhost:8080` in your browser.

---

## 2. Pre-Workshop Verification Checklist

- [ ] `docker --version` and `docker compose version` succeed.
- [ ] `docker compose ps` shows `nexora-db`, `nexora-api`, and `nexora-web` as `Up (healthy)`.
- [ ] Only `127.0.0.1:8080->8080/tcp` is published on `nexora-web` (backend & database ports are not published).
- [ ] `http://localhost:8080` loads the NEXORA Corporate Portal homepage.
- [ ] Signing in with `amine.benali` / `NexoraEmp1!2026` succeeds.

---

## 3. Daily Management Commands

```bash
# Check container status
docker compose ps

# View live logs
docker compose logs -f

# Restart services
docker compose restart

# Stop services (preserves database state)
docker compose down
```

---

## 4. Resetting the Lab Database

> [!WARNING]
> Resetting the lab **permanently deletes** the `nexora_pgdata` volume (all profile edits, sessions, and audit events) and restores the initial synthetic dataset. Unrelated Docker volumes are not touched.

Run the provided reset script:
- **Linux / macOS:**
  ```bash
  bash scripts/reset-lab.sh
  ```
- **Windows PowerShell:**
  ```powershell
  ./scripts/reset-lab.ps1
  ```

---

## 5. Offline Image Archive Fallback

If Docker Hub is unavailable or rate-limited during the workshop, load the provided offline archive:
```bash
docker load -i nexora-v1-images.tar
docker compose -f docker-compose.participant.yml up -d
```
