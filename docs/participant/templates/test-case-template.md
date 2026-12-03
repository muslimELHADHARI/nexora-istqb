# Security Test Cases & Execution Log

**Team Name:**  

| Test Case ID | Req ID | Test Objective | Preconditions & Account | Test Steps & Input | Expected Result | Actual Result | Status (Pass / Fail) | Method (ZAP / Manual) |
|---|---|---|---|---|---|---|---|---|
| TC-01 | SR-01 | Verify employee cannot view peer confidential fields | Logged in as `amine.benali` | | `403` or confidential fields omitted | | | |
| TC-02 | SR-02 | Verify non-admin cannot access admin console or APIs | Logged in as `amine.benali` | | `403 Forbidden` on `/admin` and `/api/admin*` | | | |
| TC-03 | SR-03 | Verify user cannot modify restricted profile fields | Logged in as `amine.benali` | | `400`/`403`; restricted fields unchanged | | | |
| TC-04 | SR-04 | Verify directory search rejects/escapes SQL syntax | Logged in as `amine.benali` | | Safe parameterized search, no SQL error/injection | | | |
| TC-05 | SR-05 | Verify profile bio escapes HTML/script content | Logged in as `amine.benali` | | HTML-escaped rendering, no script execution | | | |
| TC-06 | SR-06 | Verify brute-force / repeated login failure protection | Unauthenticated | | Rate limit / lockout / `429` after threshold | | | |
| TC-07 | SR-07 | Verify logout invalidates server-side session | Logged in as `amine.benali` | | Replayed cookie rejected with `401` | | | |
| TC-08 | SR-08 | Verify credentials/sessions are encrypted in transit | Wireshark on loopback | | HTTPS/TLS required; no cleartext credentials | | | |
| TC-SC01 | SC-01 | Verify chained SQLi info disclosure + targeted login | Logged in as `amine.benali` -> Unauth | | SQLi blocked & login rate-limited | | | |
| TC-09 | SR-09 | Verify document upload rejects/blocks code execution | Logged in as `amine.benali` | | Executable scripts rejected / not executed | | | |

## Automated vs. Manual Comparison Summary
- **Detected by OWASP ZAP:**  
- **Missed by OWASP ZAP (Found Manually):**  
- **False Positives / Supplementary Observations:**  
