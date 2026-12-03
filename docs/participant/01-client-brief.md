# NEXORA Technologies - Client Engagement Brief

**Client:** NEXORA Technologies (Tunis, Tunisia)  
**Application:** NEXORA Corporate Portal (`v1` Pre-Production Release)  
**Target URL:** `http://localhost:8080`  
**Engagement Type:** Independent Pre-Production Security Assessment (ISTQB-Oriented Security Testing)

---

## 1. Company Background

NEXORA Technologies is an enterprise technology and digital solutions company headquartered in Tunis, Tunisia, founded and led by **CEO Dr. Hela Lajmi** (Ph.D. in Computer Engineering, ENIS; ISTQB-certified Agile Tester; Associate Professor of Software Testing at ISIMG; REGIM-Lab researcher; and IEEE Region 8 leader). The company employs 16 staff across Executive Leadership, Engineering, Operations, Finance, Human Resources, Security & IT, and Sales & Marketing.

Management has recently deployed an internal web platform-the **NEXORA Corporate Portal**-to centralize employee profiles, an internal employee directory, department coordination, and administrative user management. Before approving the platform for production use, management has contracted your team as external security testers to evaluate whether the application satisfies its defined security requirements.

---

## 2. Application Overview

The portal consists of:
- **Web Entry Point (`nexora-web`):** Nginx reverse proxy serving static assets and forwarding requests to the backend.
- **Application Backend (`nexora-api`):** Python Flask web application providing server-rendered HTML pages and a JSON REST API.
- **Database (`nexora-db`):** PostgreSQL database storing employee records, user accounts, sessions, and audit events.

### Key Functional Areas
- **Corporate Homepage (`/`, `/api/company`):** Publicly accessible company overview and department headcounts.
- **Authentication (`/login`, `/logout`, `/api/login`, `/api/logout`):** Username/password login and session management.
- **Employee Dashboard (`/dashboard`):** Authenticated landing page displaying the user's account summary and navigation.
- **Employee Directory (`/directory`, `/employees/<id>`, `/api/employees`, `/api/employees/<id>`):** Internal directory listing, search, and profile viewing.
- **Profile Management (`/profile`, `/api/profile`):** Viewing and updating permitted personal profile fields.
- **Internal Document Center (`/documents`, `/api/documents`):** Uploading and previewing internal memos and supporting files.
- **Team Overview (`/manager`):** Department roster accessible to Managers and Administrators.
- **Administrator Console (`/admin`, `/api/admin`, `/api/admin/users`):** Administrative statistics, user listing, role/status management, and audit event review.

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

## 4. User Roles and Expected Permissions

The platform defines three roles:
- **Employee:** Standard company employee.
- **Manager:** Employee with department management responsibilities.
- **Administrator:** HR/IT administrator with full user-management privileges.

### Role-Permission Matrix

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

---

## 5. Provided Testing Accounts

Use only the fictional testing accounts below for your assessment:

| Username | Password | Role | Department |
|---|---|---|---|
| `amine.benali` | `NexoraEmp1!2026` | `employee` | Engineering |
| `sarah.trabelsi` | `NexoraEmp2!2026` | `employee` | Engineering |
| `karim.mansouri` | `NexoraMgr1!2026` | `manager` | Engineering |

> [!NOTE]
> Administrator credentials are intentionally withheld from external testers. Your assessment should verify whether standard Employee or Manager accounts can access restricted data or administrative functions.

---

## 6. Deliverables Expected from Your Team

1. **Asset and Risk Assessment** (prioritized test conditions).
2. **Security Test Cases** derived from `SR-01` through `SR-07`.
3. **Test Execution Results** (automated ZAP scan + manual tests).
4. **Reproducible Evidence** for confirmed findings.
5. **Detailed Finding Reports** for your **three most important findings**.
6. **Remediation Recommendations** aligned with business impact.
