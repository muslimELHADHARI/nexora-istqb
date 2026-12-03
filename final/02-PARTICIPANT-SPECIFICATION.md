# NEXORA Enterprise Security Testing Lab - Participant Specification

**Client:** NEXORA Technologies (Tunis, Tunisia)  
**Application:** NEXORA Corporate Portal (`v1` Pre-Production Release)  
**Target URL:** `http://localhost:8080`  
**Engagement Type:** Independent Pre-Production Security Assessment (ISTQB-Oriented Security Testing)

---

## 1. Introduction & Business Scenario

NEXORA Technologies is an enterprise technology and digital solutions company headquartered in Tunis, Tunisia, founded and led by **CEO Dr. Hela Lajmi**. The company employs 16 staff across Executive Leadership, Engineering, Operations, Finance, Human Resources, Security & IT, and Sales & Marketing.

Management has recently deployed an internal web platform - the **NEXORA Corporate Portal** - to centralize employee profiles, an internal employee directory, an internal document center, department coordination, and administrative user management. Before approving the platform for production use, management has contracted your team as external security testers to evaluate whether the application satisfies its defined security requirements.

---

## 2. Application Overview

The environment runs locally via Docker Compose:
- **Web Entry Point (`nexora-web`):** Nginx reverse proxy listening at `http://localhost:8080`.
- **Application Backend (`nexora-api`):** Python Flask web application serving HTML pages and a JSON REST API.
- **Database (`nexora-db`):** PostgreSQL database storing employee records, user accounts, sessions, and audit events.

### Functional Areas
- **Corporate Homepage (`/`, `/api/company`):** Public company overview, leadership spotlight, and department headcounts.
- **Authentication (`/login`, `/logout`, `/api/login`, `/api/logout`):** Username/password login and session management.
- **Employee Dashboard (`/dashboard`):** Authenticated landing page with account summary and navigation.
- **Employee Directory (`/directory`, `/employees/<id>`, `/api/employees`, `/api/employees/<id>`):** Internal directory listing, search, and profile viewing.
- **Profile Management (`/profile`, `/api/profile`):** Viewing and updating permitted personal profile fields.
- **Internal Document Center (`/documents`, `/documents/view/<file>`, `/api/documents`):** Uploading and previewing internal memos and supporting files.
- **Team Overview (`/manager`):** Department roster accessible to Managers and Administrators.
- **Administrator Console (`/admin`, `/api/admin`, `/api/admin/users`):** Administrative statistics, user listing, role/status management, and audit logs.

---

## 3. Business Assets

| Asset ID | Asset | Business Importance |
|---|---|---|
| A-01 | Employee account credentials | Prevent unauthorized account access |
| A-02 | Employee personal information | Protect employee privacy (e.g., personal phone numbers) |
| A-03 | Employee salary information | Protect confidential HR compensation data |
| A-04 | HR notes | Protect sensitive internal HR evaluations and remarks |
| A-05 | Employee role and permission data | Preserve authorization boundaries |
| A-06 | Administrator functionality | Protect privileged administrative operations |
| A-07 | Authentication and session data | Protect authenticated access and session integrity |
| A-08 | Application database | Preserve confidentiality and integrity of all stored records |
| A-09 | Application server & uploaded documents | Protect server runtime integrity and document storage |

---

## 4. User Roles & Role-Permission Matrix

The application supports three roles: **Employee**, **Manager**, and **Administrator**.

| Capability | Employee | Manager | Administrator |
|---|---|---|---|
| View corporate homepage & `/api/company` | Yes (Public) | Yes (Public) | Yes (Public) |
| View basic directory fields (`employee_id`, `first_name`, `last_name`, `corporate_email`, `department`, `position`) | Yes | Yes | Yes |
| View own full profile (`personal_phone`, `salary`, `hr_notes`, `bio`) | Yes | Yes | Yes |
| View another employee's `personal_phone` | No | Department team only | Yes |
| View another employee's `salary` and `hr_notes` | No | No | Yes |
| Edit own user-editable fields (`personal_phone`, `bio`) | Yes | Yes | Yes |
| Edit system/HR-managed fields (`department`, `position`, `salary`, `role`, `account_status`) | No | No | Yes |
| Access Manager team roster (`/manager`) | No | Yes | Yes |
| Access Administrator functionality (`/admin`, `/api/admin*`) | No | No | Yes |
| Modify user roles and account status | No | No | Yes |

### Provided Testing Accounts
Use only the fictional testing accounts below:

| Username | Password | Role | Department |
|---|---|---|---|
| `amine.benali` | `NexoraEmp1!2026` | `employee` | Engineering |
| `sarah.trabelsi` | `NexoraEmp2!2026` | `employee` | Engineering |
| `karim.mansouri` | `NexoraMgr1!2026` | `manager` | Engineering |

*(Administrator credentials are intentionally withheld from external testers.)*

---

## 5. Security Requirements & Chained Scenario

Your team must derive risk-prioritized test conditions and test cases to verify whether the application satisfies each requirement:

| ID | Security Requirement | Expected Behavior & Testing Focus |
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

### Chained Scenario (`SC-01`)
- **SC-01 - SQL Injection + Targeted Password Guessing (`SR-04` + `SR-06`):** Evaluate whether identity information disclosed through SQL injection can be combined with a small, bounded dictionary (~5-10 plausible candidates) against a designated weak laboratory account without triggering authentication protection.

---

## 6. Rules of Engagement (RoE)

- **Authorized Scope:** `http://localhost:8080` only.
- **Permitted Tools:** Web browser, Browser DevTools, OWASP ZAP, Wireshark, cURL, Git, Netcat, Postman/Bruno, Burp Suite Community.
- **Prohibited Actions:**
  1. Do **not** inspect container filesystems (`docker exec`), image layers (`docker history`), or extract application source code.
  2. Do **not** attempt container escape or target the host OS.
  3. Do **not** scan external websites or other participants' machines.
  4. Do **not** perform Denial-of-Service (DoS) or high-volume stress testing.

---

## 7. Deployment, Verification & Reset

### Setup
```bash
cp .env.example .env        # PowerShell: Copy-Item .env.example .env
docker compose up -d --build
```
Verify the environment:
- `docker compose ps` shows `nexora-db`, `nexora-api`, and `nexora-web` as `Up (healthy)`.
- `curl http://localhost:8080/api/health` returns `{"database":"connected","service":"nexora-api","status":"ok"}`.
- Open `http://localhost:8080`.

### Resetting the Lab Database
*(Warning: permanently deletes the `nexora_pgdata` volume and restores initial synthetic data.)*
- **Windows:** `./scripts/reset-lab.ps1`
- **Linux/macOS:** `bash scripts/reset-lab.sh`

---

## 8. Workshop Workflow, Deliverables & Evaluation Rubric

### 5-Phase Workflow
1. **Understand:** Review this brief, assets, roles, and Rules of Engagement.
2. **Plan:** Rank assets by risk and derive test cases (`TC-01`..`TC-09`, `TC-SC01`) using [asset-risk-assessment-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/asset-risk-assessment-template.md) and [test-case-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/test-case-template.md).
3. **Execute:** Run OWASP ZAP (Spider + Active Scan, excluding `/logout`), then perform manual API/browser/Wireshark tests for authorization, business logic, transport, and upload handling.
4. **Evaluate & Report:** Distinguish true positives from false positives, collect reproducible evidence, and write detailed reports for your **Top 3 Findings** using [finding-report-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/finding-report-template.md).
5. **Present & Debrief:** Present your top findings, severity justifications, and remediation recommendations.

### Evaluation Rubric (100%)
| Category | Weight |
|---|---:|
| Risk identification and test planning | 15% |
| Security test execution (ZAP + manual) | 20% |
| Vulnerability identification and requirement coverage | 20% |
| Validation and evidence quality | 20% |
| Impact assessment and remediation | 15% |
| Report quality (Top 3 Findings) | 10% |
| **Total** | **100%** |
