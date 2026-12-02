# Rules of Engagement (RoE)

**Authorized Target:** `http://localhost:8080` (your local NEXORA Docker Compose environment only).

## Permitted Activities
- Navigating and interacting with the NEXORA Corporate Portal via browser, Developer Tools, cURL, Postman/Bruno, Burp Suite Community, or OWASP ZAP.
- Running OWASP ZAP spider and active/passive scans against `http://localhost:8080`.
- Designing and executing manual test cases against web pages and REST API endpoints (`/api/*`) using the provided fictional test accounts.
- Collecting HTTP requests, responses, and screenshots as evidence for your team report.

## Prohibited Activities
1. **No Container Inspection or Source Extraction:** Do not inspect container filesystems (`docker exec`), image layers (`docker history`, `docker inspect` for secrets), or attempt to extract application source code. Treat the application as a black-box/grey-box web target at `http://localhost:8080`.
2. **No Container Escape or Host Attacks:** Do not attempt to escape Docker isolation or target the host operating system.
3. **No External Targets:** Do not scan or test any public websites, university networks, or other participants' machines.
4. **No Denial-of-Service (DoS):** Do not run high-volume stress tests or resource exhaustion attacks against your local containers.
5. **Preserve Lab Integrity:** If your testing modifies data in a way that disrupts further testing, use the documented reset procedure (`scripts/reset-lab.sh` or `scripts/reset-lab.ps1`).
