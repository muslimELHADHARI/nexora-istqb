# NEXORA — Enterprise Security Testing Lab

A custom-built, Dockerized enterprise web application and ISTQB-oriented Security Testing workshop environment.

**Application URL (when running):** `http://localhost:8080`  
**Release:** `v1` (Intentionally Vulnerable Pre-Production Build)

---

## Repository Layout

- `backend/` — Python Flask + Gunicorn application (`nexora-api:v1`)
- `infra/nginx/` — Nginx reverse proxy (`nexora-web:v1`, only published entry point at `127.0.0.1:8080`)
- `infra/postgres/init/` — PostgreSQL schema & least-privilege `nexora_app` role initialization (`postgres:16-alpine`)
- `docker-compose.yml` — Local build & run orchestration
- `docker-compose.participant.yml` — Participant orchestration using pre-built `v1` images
- `scripts/` — Verification, reset, release build, and automated smoke test scripts
- `docs/participant/` — Public participant materials (Client Brief, Security Requirements, Rules of Engagement, Deployment & ZAP Guides, Templates, Rubric, Hints)
- `instructor-private/` — **Private organizer materials** (Vulnerability Answer Key, Test Specification, Complete Accounts Reference, Delivery Guide). Exclude this directory and `backend/` source when publishing the public participant repository.

---

## Quick Start (Organizers / Local Build)

```bash
cp .env.example .env
docker compose up -d --build
python scripts/smoke_test.py
```

## Quick Links

- [Client Brief](file:///c:/Users/DELL/Desktop/test/docs/participant/01-client-brief.md)
- [Security Requirements (SR-01..SR-07)](file:///c:/Users/DELL/Desktop/test/docs/participant/02-security-requirements.md)
- [Rules of Engagement](file:///c:/Users/DELL/Desktop/test/docs/participant/03-rules-of-engagement.md)
- [Deployment & Reset Guide](file:///c:/Users/DELL/Desktop/test/docs/participant/04-deployment-guide.md)
- [Troubleshooting Guide](file:///c:/Users/DELL/Desktop/test/docs/participant/05-troubleshooting.md)
