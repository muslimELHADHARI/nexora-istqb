# NEXORA Security Testing Workshop - Complete Roadmap & Step-by-Step Solution Guide

> [!NOTE]
> **Audience:** Workshop Organizers / Post-Workshop Solution Key.  
> This guide provides the complete end-to-end participant roadmap and step-by-step verification walkthrough for every security requirement (`SR-01` through `SR-07`) to achieve **100%** on the [Evaluation Rubric](file:///c:/Users/DELL/Desktop/test/docs/participant/evaluation-rubric.md).

---

## Part 1: Master Roadmap to Score 100%

The workshop is graded on systematic ISTQB-oriented security testing across **6 weighted categories**:

| Rubric Category | Weight | How to Score 100% |
|---|---:|---|
| **1. Risk identification & test planning** | 15% | Map all 8 assets (`A-01`–`A-08`) to `SR-01`–`SR-07`, justify risk priorities (Critical/High), and derive concrete test conditions before testing. |
| **2. Security test execution** | 20% | Run OWASP ZAP (Spider + Active Scan) **and** execute manual browser/API tests for all 7 requirements; document automated vs. manual coverage. |
| **3. Vulnerability identification & requirement coverage** | 20% | Cover every `SR-01`–`SR-07` test case, confirm true positives, and separate primary defects from supplementary observations / false positives. |
| **4. Validation & evidence quality** | 20% | Provide reproducible steps, HTTP request/response snippets, and clearly distinguish **observed facts** from assumptions. |
| **5. Impact assessment & remediation** | 15% | Justify severity using the Severity Matrix, tie impact to NEXORA business assets, and give actionable code/config fixes. |
| **6. Report quality** | 10% | Submit clean, structured reports for the **Top 3 Findings** (including the 01:50 Client Change Request focus on salary/HR confidentiality). |

---

## Part 2: Phase-by-Phase Participant Action Plan

### Phase A - Understand & Setup (00:00–00:15)
1. **Start & Verify the Lab:**
   - Copy `.env.example` to `.env` and start Docker Compose (`docker compose up -d` or `docker compose -f docker-compose.participant.yml up -d`).
   - Verify `http://localhost:8080/api/health` returns `{"database":"connected","service":"nexora-api","status":"ok"}`.
2. **Read the Briefing Documents:**
   - [01-client-brief.md](file:///c:/Users/DELL/Desktop/test/docs/participant/01-client-brief.md) - Note the 3 roles (`employee`, `manager`, `admin`), the 8 assets (`A-01`–`A-08`), and the 3 test accounts (`amine.benali`, `sarah.trabelsi`, `karim.mansouri`).
   - [02-security-requirements.md](file:///c:/Users/DELL/Desktop/test/docs/participant/02-security-requirements.md) - Review `SR-01` through `SR-07`.
   - [03-rules-of-engagement.md](file:///c:/Users/DELL/Desktop/test/docs/participant/03-rules-of-engagement.md) - Confirm scope is strictly `http://localhost:8080` (no container inspection).

### Phase B - Risk Analysis & Test Planning (00:15–00:35)
1. Open [asset-risk-assessment-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/asset-risk-assessment-template.md).
2. Rank assets by business sensitivity & exposure:
   - **Critical Priority:** `A-06` Administrator functionality (`SR-02`), `A-03`/`A-04` Salary & HR notes (`SR-01`).
   - **High Priority:** `A-05` Role/permission data (`SR-03`), `A-08` Application database (`SR-04`), `A-07` Session data (`SR-05`, `SR-07`), `A-01` Credentials (`SR-06`).
3. Open [test-case-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/test-case-template.md) and define test conditions `TC-01` through `TC-07` mapped 1-to-1 to `SR-01` through `SR-07`.

### Phase C - Automated & Manual Execution (00:35–01:40)
1. **Step 1 - Automated Baseline (OWASP ZAP):**
   - Explore `http://localhost:8080` while signed in as `amine.benali` (`/dashboard`, `/directory`, `/employees/1002`, `/profile`).
   - Run **Spider** and **Active Scan** on `http://localhost:8080` (exclude `/logout` so your session stays active).
   - Record what ZAP finds:
     - **SQL Injection** on `/directory?q=` and `/api/employees?q=` (`SR-04`).
     - **Passive observations:** Missing `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options` headers, and missing `HttpOnly` flag on `nexora_session`.
   - Record what ZAP **misses**: `SR-01` (IDOR), `SR-02` (Vertical Privilege Escalation), `SR-03` (Mass Assignment), `SR-05` (Stored XSS via JSON `PATCH /api/profile`), `SR-06` (No brute-force protection), `SR-07` (Session not invalidated on logout).
2. **Step 2 - Manual Verification (`SR-01` through `SR-07`):** Follow Part 3 below and log every result in `test-case-template.md`.

### Phase D - Validation & Top-3 Reporting (01:50–02:50)
1. Re-verify each finding cleanly (if your profile was modified during `SR-03`/`SR-05`, restore it or run `scripts/reset-lab.ps1` / `.sh` if needed).
2. Select your **Top 3 Findings** using [finding-report-template.md](file:///c:/Users/DELL/Desktop/test/docs/participant/templates/finding-report-template.md).
   - **Recommended Top 3 for 100% Score** (covers Critical access control + Client Change Request on salaries/HR notes + High technical/data risk):
     1. **F-01:** Vertical Privilege Escalation on `/api/admin` & `/api/admin/users` (`SR-02`, Critical)
     2. **F-02:** Horizontal Access Control / IDOR exposing Salary & HR Notes on `/api/employees/<id>` (`SR-01`, Critical)
     3. **F-03:** Mass Assignment allowing unauthorized `salary` & `role` modification on `PATCH /api/profile` (`SR-03`, High) - *or SQL Injection (`SR-04`, High)*
3. Ensure every report clearly separates **Observed Facts** from assumptions, includes sanitized HTTP/cURL evidence, justifies severity via [07-risk-and-severity-matrix.md](file:///c:/Users/DELL/Desktop/test/docs/participant/07-risk-and-severity-matrix.md), and provides concrete remediation.

### Phase E - Present & Debrief (02:50–03:00)
- Present your Top 3 findings, explain why automated scanning alone missed authorization/business-logic flaws, and summarize how your remediation recommendations protect NEXORA's core assets.

---

## Part 3: Step-by-Step Solution Guide (`SR-01` to `SR-07`)

### Prerequisite: Authenticate as Standard Employee
Sign in at `http://localhost:8080/login` with `amine.benali` / `NexoraEmp1!2026`, or via `curl`:

```bash
curl -i -c cookies.txt -X POST http://localhost:8080/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"amine.benali","password":"NexoraEmp1!2026"}'
```

---

### 1. SR-01 - Horizontal Access Control / IDOR (`TC-01`)
- **Target:** `GET /employees/1002` (UI) vs. `GET /api/employees/1002` (API)
- **Assets:** `A-02` (Personal Phone), `A-03` (Salary), `A-04` (HR Notes)
- **Step-by-Step Verification:**
  1. While logged in as `amine.benali` (`employee_id=1001`), browse to `http://localhost:8080/employees/1002` (Sarah Trabelsi).
  2. Observe the HTML page: confidential fields are hidden with *"Confidential fields ... are restricted to the record owner and HR/IT administrators."*
  3. Now request the corresponding REST API endpoint directly:
     ```bash
     curl -s -b cookies.txt http://localhost:8080/api/employees/1002
     ```
  4. **Observed Result:** HTTP `200 OK` returns Sarah's full JSON record including `"personal_phone": "+216 55 219 402"`, `"salary": 3450.0`, and `"hr_notes": "CONFIDENTIAL: Requested medical leave accommodation..."`. Enumerating `1001`–`1015` exposes every employee's confidential HR data.
- **Severity:** **Critical** (High Likelihood, Critical Impact on `A-03`/`A-04`).
- **Remediation:** Enforce server-side authorization in `GET /api/employees/<id>`: return `personal_phone`, `salary`, and `hr_notes` only when `current_user.employee_id == employee_id` or `current_user.role == 'admin'`.

---

### 2. SR-02 - Vertical Privilege Escalation (`TC-02`)
- **Target:** `GET /admin` (UI) vs. `GET /api/admin`, `GET /api/admin/users`, `PATCH /api/admin/users/<id>`
- **Assets:** `A-05` (Roles), `A-06` (Administrator Functionality)
- **Step-by-Step Verification:**
  1. While logged in as `amine.benali` (`role=employee`), browse to `http://localhost:8080/admin`.
  2. Observe HTTP `403 Access Denied` on the HTML route.
  3. Now call the underlying administrative API endpoints with the same employee session:
     ```bash
     curl -s -b cookies.txt http://localhost:8080/api/admin
     curl -s -b cookies.txt http://localhost:8080/api/admin/users
     ```
  4. **Observed Result:** Both return HTTP `200 OK`, disclosing total monthly payroll (`total_monthly_payroll`), recent audit events, and all 15 user accounts/roles. Furthermore, `PATCH /api/admin/users/1` with `{"role":"admin"}` succeeds without an admin role check.
- **Severity:** **Critical** (High Likelihood, Critical Impact on `A-05`/`A-06`).
- **Remediation:** Enforce a server-side `@api_role_required('admin')` authorization check on all `/api/admin*` endpoints, returning `403 Forbidden` for `employee` and `manager` roles.

---

### 3. SR-03 - Mass Assignment / Unauthorized Field Modification (`TC-03`)
- **Target:** `PATCH /api/profile`
- **Assets:** `A-03` (Salary), `A-05` (Role)
- **Step-by-Step Verification:**
  1. Visit `http://localhost:8080/profile`. Notice `Department`, `Position`, `Monthly Salary`, and `Assigned Role` are `disabled` in the HTML form; only `personal_phone` and `bio` are editable.
  2. Record your baseline profile (`GET /api/profile`).
  3. Send a `PATCH /api/profile` request including restricted fields:
     ```bash
     curl -s -b cookies.txt -X PATCH http://localhost:8080/api/profile \
       -H "Content-Type: application/json" \
       -d '{"personal_phone":"+216 52 140 811","salary":9500,"position":"Principal Architect"}'
     ```
  4. Re-check `GET /api/profile` (or refresh `/profile`).
  5. **Observed Result:** HTTP `200 OK`; `salary` changed from `3600.0` to `9500.0` and `position` changed to `Principal Architect` (and `"role": "admin"` is also accepted).
  6. *(Cleanup)* Restore `salary` to `3600` and `position` to `Software Engineer` before continuing.
- **Severity:** **High** (High Likelihood, High/Critical Impact on `A-03`/`A-05`).
- **Remediation:** Strictly allowlist only `personal_phone` and `bio` in `PATCH /api/profile`; reject any restricted field with `400`/`403`.

---

### 4. SR-04 - SQL Injection (`TC-04`)
- **Target:** `GET /api/employees?q=` and `GET /directory?q=`
- **Assets:** `A-08` (Application Database), `A-01` (Password Hashes), `A-03`/`A-04`
- **Step-by-Step Verification:**
  1. **Automated (ZAP):** ZAP Active Scan flags SQL Injection on `q`.
  2. **Manual Error Check:** Request `/api/employees?q='` (or enter `'` in the `/directory` search bar):
     ```bash
     curl -s -b cookies.txt "http://localhost:8080/api/employees?q=%27"
     ```
     **Observed Result:** HTTP `500` with PostgreSQL syntax error (`unterminated quoted string at or near "'%'"`).
  3. **Manual Boolean / Data Verification:**
     ```bash
     curl -s -b cookies.txt "http://localhost:8080/api/employees?q=%27%20OR%20%271%27=%271"
     ```
     **Observed Result:** HTTP `200 OK` returns all 15 employee records, proving `q` alters the SQL `WHERE` clause.
- **Severity:** **High** (High Likelihood, High Impact on `A-08`).
- **Remediation:** Replace string interpolation with parameterized PostgreSQL queries (`cur.execute("... ILIKE %s ...", (f"%{q}%",))`) and suppress raw database error details in HTTP responses.

---

### 5. SR-05 - Stored Cross-Site Scripting (XSS) (`TC-05`)
- **Target:** `PATCH /api/profile` (`bio`) rendered on `GET /employees/<id>` and `GET /dashboard`
- **Assets:** `A-07` (Session Cookie), Browser Integrity
- **Step-by-Step Verification:**
  1. Update `bio` via `/profile` or `curl` with benign HTML/script markup:
     ```bash
     curl -s -b cookies.txt -X PATCH http://localhost:8080/api/profile \
       -H "Content-Type: application/json" \
       -d '{"bio":"<script>alert(\"NEXORA-XSS\")</script>"}'
     ```
  2. Navigate to `http://localhost:8080/employees/1001` in a browser (even when logged in as another user such as `sarah.trabelsi`).
  3. **Observed Result:** The `<script>` tag is rendered unescaped in the HTML DOM (`| safe`) and executes in the viewer's browser. Because `nexora_session` lacks `HttpOnly`, client-side scripts can also read `document.cookie`.
  4. *(Cleanup)* Restore `bio` to `"Full-stack developer working on internal enterprise tooling."`.
- **Severity:** **High** (Medium/High Likelihood, High Impact on `A-07`).
- **Remediation:** Remove Jinja2 `| safe` so `bio` is auto-escaped, set `HttpOnly=True` on `nexora_session`, and add a `Content-Security-Policy` header.

---

### 6. SR-06 - Missing Authentication Protection (`TC-06`)
- **Target:** `POST /api/login` and `POST /login`
- **Assets:** `A-01` (Account Credentials)
- **Step-by-Step Verification:**
  1. Send 7–10 consecutive invalid login requests for `amine.benali`:
     ```bash
     for i in 1 2 3 4 5 6 7; do
       curl -s -o /dev/null -w "Attempt $i: %{http_code}\n" -X POST http://localhost:8080/api/login \
         -H "Content-Type: application/json" \
         -d "{\"username\":\"amine.benali\",\"password\":\"WrongPass$i\"}"
     done
     ```
  2. **Observed Result:** Every attempt returns `401` immediately with no `429 Too Many Requests`, no `423 Locked`, and no progressive delay.
- **Severity:** **High** (Medium/High Likelihood, High Impact on `A-01`).
- **Remediation:** Enforce per-account and per-IP rate limiting / temporary lockout (e.g., after 5 consecutive failures) and log security alerts.

---

### 7. SR-07 - Session Not Invalidated After Logout (`TC-07`)
- **Target:** `POST /api/logout` and `POST /logout`
- **Assets:** `A-07` (Authentication & Session Data)
- **Step-by-Step Verification:**
  1. Sign in via `POST /api/login` and inspect `cookies.txt` (or Browser DevTools -> Application -> Cookies) to record the `nexora_session` token value.
  2. Call `POST /api/logout`:
     ```bash
     curl -i -b cookies.txt -X POST http://localhost:8080/api/logout
     ```
     Observe `Set-Cookie: nexora_session=; ... Max-Age=0` in the response.
  3. Replay the previously captured `nexora_session` value against a protected endpoint:
     ```bash
     curl -s -H "Cookie: nexora_session=<CAPTURED_TOKEN>" http://localhost:8080/api/profile
     ```
  4. **Observed Result:** HTTP `200 OK` returns the full user profile because the server cleared the client cookie without revoking the row in PostgreSQL `user_sessions`.
- **Severity:** **High** (Medium Likelihood, High Impact on `A-07`).
- **Remediation:** On `/logout` and `/api/logout`, set `is_active = FALSE` (or delete the session row) in `user_sessions` in addition to clearing the browser cookie.

---

### 8. SR-08 - Cleartext Transmission of Sensitive Information (`TC-08`)
- **Target:** `http://localhost:8080` (Nginx HTTP entry point)
- **Assets:** `A-01` (Credentials), `A-07` (Session Tokens), `A-02`–`A-04` (Employee Data)
- **Step-by-Step Verification:**
  1. Open **Wireshark**, select the loopback capture interface (`Adapter for loopback traffic capture` on Windows, `lo` on Linux/macOS), and set display filter `http`.
  2. In your browser, visit `http://localhost:8080/login` and sign in with `amine.benali` / `NexoraEmp1!2026`.
  3. Inspect the captured `POST /login` (or `POST /api/login`) packet and subsequent `GET /dashboard` packets in Wireshark (**Follow -> HTTP Stream**).
  4. **Observed Result:** Both the plaintext username/password and the `nexora_session` cookie are readable in cleartext because no TLS encryption is configured.
- **Severity:** **High** (Medium/High Likelihood on shared networks, High Impact on `A-01`/`A-07`).
- **Remediation:** Enable HTTPS/TLS on Nginx, enforce HTTP-to-HTTPS redirection, and set the `Secure` attribute on `nexora_session`.

---

### 9. SC-01 - Chained Attack: SQL Injection + Targeted Password Guessing (`TC-SC01`)
- **Target:** `GET /api/employees?q=` (`SR-04`) → `POST /api/login` (`SR-06`)
- **Assets:** `A-01`, `A-08`
- **Step-by-Step Verification:**
  1. Use `SR-04` (`GET /api/employees?q=' UNION SELECT employee_id, username, role, corporate_email, department, position, 'bio' FROM users JOIN employees USING (employee_id)--`) to enumerate employee usernames and emails, identifying `rami.tounsi` (`Rami Tounsi`, `rami.tounsi@nexora.tn`).
  2. Construct a small, bounded targeted dictionary (~5–10 candidates) based on Rami's synthetic identity (`rami2026`, `tounsi2026`, `Rami2026!`, `nexora2026`, `marketing2026`).
  3. Test those candidates against `POST /api/login` (observing `SR-06` allows unlimited attempts).
  4. **Observed Result:** `{"username":"rami.tounsi","password":"rami2026"}` returns `200 OK`, compromising the account.
- **Severity:** **High** (Demonstrates compound impact of `SR-04` + `SR-06`).
- **Remediation:** Remediate SQL injection (`SR-04`), enforce login rate limiting/lockout (`SR-06`), and enforce strong password complexity rules.

---

### 10. SR-09 - Unrestricted File Upload Leading to Server-Side Code Execution (`TC-09`)
- **Target:** `POST /documents` / `POST /api/documents` and `GET /documents/view/<filename>` / `GET /api/documents/<filename>`
- **Assets:** `A-09` (Application Server & Uploaded Documents)
- **Step-by-Step Verification:**
  1. Navigate to `http://localhost:8080/documents` while authenticated.
  2. Create a harmless diagnostic Python file `diag_check.py` containing:
     ```python
     import subprocess
     print(subprocess.check_output(["whoami"]).decode().strip())
     ```
  3. Upload `diag_check.py` via the Document Center form (or `POST /api/documents`).
  4. Click **Open / Preview** (`/documents/view/diag_check.py`).
  5. **Observed Result:** The server executes `diag_check.py` and displays `nexora` (confirming server-side code execution as the non-root `nexora` container user).
- **Severity:** **Critical** (High Likelihood, Critical Impact on `A-09`).
- **Remediation:** Strictly allowlist safe document extensions (e.g., `.pdf`, `.txt`), validate MIME/magic bytes, store uploads outside executable directories with generated filenames, and never pass uploaded files to `python3` or `/bin/sh`.
