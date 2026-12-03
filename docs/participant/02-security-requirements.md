# NEXORA Security Requirements Baseline

These security requirements define the **expected security behavior** of the NEXORA Corporate Portal. Your team should derive risk-prioritized test conditions and test cases to verify whether the pre-production release satisfies each requirement.

| Requirement ID | Security Requirement | Expected Behavior & Testing Focus |
|---|---|---|
| **SR-01** | An employee may only access confidential profile information belonging to their own account, unless explicitly authorized by their role. | Confidential fields (`personal_phone`, `salary`, `hr_notes`) must not be accessible to unauthorized peer accounts via either the web interface or the REST API. |
| **SR-02** | An employee must not access administrator functionality or perform administrator-only operations. | Non-administrator roles (`employee`, `manager`) must be denied access to administrative pages, APIs, user listings, and role/status management operations. |
| **SR-03** | A user may only modify fields they are explicitly authorized to change. | Self-service profile updates must restrict modifications to `personal_phone` and `bio`. Attempts to alter `department`, `position`, `salary`, `role`, or `account_status` must be rejected by the backend. |
| **SR-04** | User-controlled input must not be interpreted as executable SQL. | Search and query inputs backed by PostgreSQL must handle special characters and SQL syntax safely without altering query structure or exposing database errors/records. |
| **SR-05** | User-generated content must be handled and rendered safely. | User-supplied text stored in profiles or submitted in forms must be encoded or sanitized so that browser-executable scripts are never rendered or executed. |
| **SR-06** | Repeated failed authentication attempts must trigger appropriate protection. | Authentication endpoints (`/login`, `/api/login`) must enforce rate limiting, progressive delays, or temporary account lockout after repeated unsuccessful login attempts. |
| **SR-07** | Logout must invalidate the active authenticated session. | Logging out via `/logout` or `/api/logout` must revoke the server-side session token so that replaying a previously captured session cookie fails with `401 Unauthorized` / redirect to login. |
| **SR-08** | Sensitive information must be protected in transit using transport encryption. | Login credentials, session cookies, and confidential employee data must not be transmitted over unencrypted HTTP where network traffic can be observed (verify with Wireshark / DevTools). |
| **SR-09** | Document upload functionality must validate file types and prevent server-side execution of uploaded content. | The Document Center (`/documents`, `/api/documents`) must restrict uploads to safe document types and must never execute uploaded files on the application server. |

---

## Chained Risk Scenario

| Scenario ID | Title | Related Requirements | Expected Verification Focus |
|---|---|---|---|
| **SC-01** | SQL Injection + Targeted Password Guessing | `SR-04`, `SR-06` | Evaluate whether identity data disclosed via SQL injection can be combined with a small, bounded password-guessing test against a designated weak laboratory account without triggering authentication protection. |
