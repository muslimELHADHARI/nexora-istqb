# PRIVATE INSTRUCTOR WORKSHOP DELIVERY GUIDE (3 HOURS)

## Runbook & Timing

| Time | Activity | Facilitator Notes |
|---|---|---|
| 00:00–00:15 | Introduction & Client Briefing | Present NEXORA scenario, Rules of Engagement, and verify all teams can reach `http://localhost:8080`. |
| 00:15–00:35 | Asset Identification & Test Planning | Teams complete `asset-risk-assessment-template.md` and derive test conditions from `SR-01`..`SR-07`. |
| 00:35–01:40 | Practical Testing (ZAP + Manual) | Teams run ZAP spider/active scan first (note SQLi + headers), then execute manual tests for access control, mass assignment, XSS, auth, and session. |
| 01:40–01:50 | Break | - |
| 01:50–02:25 | Finding Validation & Reporting | Issue the **Client Change Request** below at 01:50; teams validate evidence and start top-3 finding reports. |
| 02:25–02:50 | Report Finalization | Teams complete severity justification, business impact, and remediation recommendations. |
| 02:50–03:00 | Results & Debrief | Compare automated ZAP findings vs. manual findings; highlight why requirement-based testing matters. |

---

## Optional Client Change Request (Inject at 01:50)
> *"NEXORA HR management just notified us that salary figures and HR notes are strictly confidential under internal compliance policy. Please ensure your top-3 findings explicitly evaluate whether standard employees can view or alter compensation data, and include concrete remediation advice."*

---

## Scoring Guidance
- Reward **requirement traceability** (`SR-01`..`SR-07`), **clean reproducible evidence**, and **accurate severity/impact reasoning** over raw alert counts.
- Penalize copy-pasting unverified ZAP passive alerts (e.g., informational headers) as top-3 critical findings.
