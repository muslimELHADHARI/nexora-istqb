# OWASP ZAP Testing Guide (Authorized Lab Scope)

## 1. Scope Configuration
- **Authorized Target:** `http://localhost:8080`
- **Excluded / Out of Scope:** Any host other than `localhost:8080` / `127.0.0.1:8080`.
- **Recommended Mode:** Standard Mode (never Attack Mode against external hosts).

## 2. Recommended Workflow

1. **Explore & Passive Scan:**
   - Open OWASP ZAP and launch the **Manual Explore** browser (or configure your browser proxy to `127.0.0.1:8080` -> ZAP `8090` / default).
   - Visit `http://localhost:8080`, sign in as `amine.benali`, and browse `/dashboard`, `/directory`, `/employees/1002`, and `/profile`.
   - Review the **Alerts** tab for passive observations (e.g., missing security headers, cookie flags).

2. **Spider & Active Scan:**
   - Right-click `http://localhost:8080` in the **Sites** tree -> **Attack -> Spider...**
   - Review discovered endpoints (both HTML routes and `/api/*` endpoints).
   - Run **Attack -> Active Scan...** on `http://localhost:8080` (do NOT include `/logout` in automated active scans if you want your authenticated session to stay active).

3. **Compare Automated vs. Manual Coverage:**
   - Record which requirements (`SR-01`..`SR-07`) ZAP detected automatically and which require **manual security test design** (e.g., cross-account authorization, mass assignment, business-logic checks, session invalidation).
