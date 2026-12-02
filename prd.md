# NEXORA — Enterprise Security Testing Lab
## Product Requirements Document (PRD)

**Project Name:** NEXORA Enterprise Security Testing Lab  
**Project Type:** Custom-Built Dockerized Web Application and Security Testing Workshop Environment  
**Document Version:** 4.0  
**Status:** Planning — Consolidated Scope  
**Difficulty:** Beginner to Intermediate  
**Distribution:** Docker Hub + GitHub  
**Workshop Duration:** 3 hours  
**Expected Participants:** 10–20 students  
**Organizing Team:** 2 students  
**Primary Database:** PostgreSQL  

---

# 1. Project Overview

## 1.1 Introduction

NEXORA is a fictional enterprise technology company whose newly deployed internal web platform requires an independent security assessment.

The NEXORA Enterprise Security Testing Lab is a custom-built, intentionally vulnerable web application and supporting Docker environment designed for a practical, ISTQB-oriented Security Testing workshop.

Participants act as external security testers contracted to assess the security of NEXORA's enterprise platform before its approval for production use.

The workshop simulates a structured security testing engagement rather than an unrestricted penetration-testing exercise or a traditional Capture The Flag (CTF).

Participants will follow a structured testing workflow:

1. Understand the business scenario, application scope, and important assets.
2. Identify security requirements and potential risks.
3. Prioritize testing activities using a risk-based approach.
4. Design security test conditions and test cases.
5. Execute automated and manually designed security tests.
6. Validate potential vulnerabilities and collect evidence.
7. Evaluate findings, business impact, and severity.
8. Prepare structured vulnerability reports.
9. Recommend appropriate remediation measures.

The organizing team will develop the application and testing environment specifically for this workshop.

The environment will be distributed through Docker Hub and GitHub. Participants will deploy it locally using Docker Compose.

## 1.2 Project Vision

Create a portable, reproducible, and realistic enterprise application security testing environment that allows students to experience a structured security testing engagement.

The project should combine:

- Practical web application security testing.
- Risk-based testing.
- Security requirements analysis.
- Test design and execution.
- Evidence-based defect evaluation.
- Professional security reporting.
- Remediation recommendations.

## 1.3 Main Objectives

- Develop a functional fictional enterprise web application.
- Implement a reproducible Dockerized infrastructure using PostgreSQL.
- Define explicit business assets, user roles, and security requirements.
- Introduce controlled and reproducible vulnerabilities in the application.
- Teach participants to derive test conditions from security requirements.
- Demonstrate the limitations of automated security scanning.
- Allow participants to collect evidence and produce structured findings.
- Teach participants to evaluate security risks and recommend remediation.
- Distribute the lab in a manner accessible to students using Windows, Linux, and macOS.

## 1.4 Educational Positioning

NEXORA is an ISTQB-oriented Security Testing practical exercise.

It is not intended to teach unrestricted offensive security techniques or to measure participants solely by the number of vulnerabilities they discover.

The workshop emphasizes the systematic testing process:

- Understanding the security context.
- Identifying assets and security objectives.
- Analyzing risks.
- Designing security tests.
- Testing security mechanisms.
- Evaluating observed behavior against requirements.
- Validating defects and risks.
- Reporting findings and recommending remediation.

Participants act as security testers. They are not responsible for implementing corrective changes to the application.

The exact ISTQB syllabus and version expected by the professor must be confirmed before finalizing the official learning-objective mapping.

OWASP resources, including the Web Security Testing Guide (WSTG), OWASP Top 10, and Application Security Verification Standard (ASVS), will be used as supplementary technical references. They must not be presented as official ISTQB syllabus content.

---

# 2. Fictional Company and Business Scenario

## 2.1 Company Identity

| Attribute | Description |
|---|---|
| Company | NEXORA Technologies |
| Industry | Enterprise Technology and Digital Solutions |
| Headquarters | Tunis, Tunisia |
| Employees | 15 fictional employees |
| Infrastructure | Self-hosted enterprise web platform |
| Application | NEXORA Corporate Portal |

## 2.2 Business Scenario

NEXORA Technologies recently deployed a corporate web platform intended to centralize employee information and internal administrative operations.

The platform provides employee authentication, employee profiles, an internal employee directory, and administrative functionality.

The company stores employee information that must only be accessible to authorized users.

Management has requested an independent security assessment before approving the platform for production use.

Participants will act as an external security testing team.

They receive a client brief containing:

- Company background.
- Application overview.
- Business assets.
- User roles and expected permissions.
- Security requirements.
- Authorized testing scope.
- Rules of engagement.
- Reporting expectations.

The client brief must communicate the expected security behavior without disclosing the intentionally implemented vulnerabilities.

## 2.3 Business Assets

The following assets are within the simulated application:

| Asset ID | Asset | Business importance |
|---|---|---|
| A-01 | Employee account credentials | Prevent unauthorized account access |
| A-02 | Employee personal information | Protect employee privacy |
| A-03 | Employee salary information | Protect confidential HR information |
| A-04 | HR notes | Protect sensitive internal information |
| A-05 | Employee role and permission data | Preserve authorization boundaries |
| A-06 | Administrator functionality | Protect privileged operations |
| A-07 | Authentication and session data | Protect authenticated access |
| A-08 | Application database | Preserve confidentiality and integrity |

All records, credentials, and business information must be fictional and created specifically for the lab.

## 2.4 Business Impact Context

The application must contain enough realistic synthetic information to make authorization and confidentiality failures meaningful.

For example, employee records may include:

- Name.
- Corporate email.
- Department.
- Position.
- Employee identifier.
- Personal phone number.
- Salary.
- HR notes.

Not every role should be able to access every field.

The business context should allow participants to explain why a security weakness matters, rather than merely demonstrating that an endpoint returns unexpected data.

---

# 3. Target Users and Responsibilities

## 3.1 Workshop Participants

Participants act as external security testers.

Their responsibilities include:

- Understanding the application and its scope.
- Identifying important assets.
- Interpreting security requirements.
- Identifying potential security risks.
- Prioritizing testing activities.
- Designing test cases.
- Executing authorized security tests.
- Validating potential findings.
- Collecting reproducible evidence.
- Assessing business impact and severity.
- Preparing structured vulnerability reports.
- Recommending remediation.

Participants are not expected to modify the application source code or implement fixes.

Participants will work in teams of approximately 3–4 students.

For 10–20 participants, this should produce approximately 3–5 teams.

## 3.2 Organizing Team

The two organizers are responsible for:

- Designing and implementing the application.
- Defining security requirements and intended test coverage.
- Developing the intentionally vulnerable application release.
- Maintaining the Docker infrastructure.
- Preparing participant and instructor documentation.
- Validating deployment compatibility.
- Preparing the testing scenarios and private answer key.
- Delivering the workshop.
- Evaluating participant submissions.

## 3.3 Supervising Instructor

The professor or supervising instructor may:

- Validate the intended ISTQB alignment.
- Confirm the expected syllabus and version.
- Review the workshop learning objectives.
- Review the proposed practical activities.
- Evaluate the final workshop deliverables.

---

# 4. Application Scope and Functional Requirements

## 4.1 MVP Scope

The application should provide sufficient functionality to support meaningful security testing without becoming a complete enterprise management system.

The MVP will include:

| Feature | Priority |
|---|---|
| Corporate homepage | Required |
| Employee login and logout | Required |
| Employee dashboard | Required |
| Employee profile viewing | Required |
| Employee profile editing | Required |
| Employee directory and search | Required |
| Administrator dashboard | Required |
| Role-based access control | Required |
| Backend REST API | Required |
| Synthetic employee records | Required |
| PostgreSQL persistence | Required |
| Basic application error handling | Required |

The MVP will not include:

- File uploads.
- Document management.
- Customer management.
- Financial transactions.
- Email delivery.
- External identity providers.
- Complex enterprise workflows.
- Multiple independent business services.

These features are outside the initial workshop scope.

## 4.2 User Roles

The application will support three roles.

| Role | Description | Intended permissions |
|---|---|---|
| Employee | Standard company employee | Access own profile and permitted directory information |
| Manager | Employee with management responsibilities | Access permitted management and team information |
| Administrator | Application administrator | Access administrative functionality and user-management operations |

The exact permissions must be documented in a role-permission matrix before implementation.

The matrix must distinguish between:

- Viewing an employee's basic directory information.
- Viewing confidential employee information.
- Modifying profile information.
- Accessing management functionality.
- Accessing administrator functionality.
- Modifying roles and account status.

The presence of a role in the user interface must never be treated as sufficient authorization. Access restrictions must be enforced by the backend.

## 4.3 Authentication

The application must provide:

- Login interface.
- Username and password authentication.
- Secure password storage using password hashing.
- Session-based authentication.
- Logout functionality.
- Authentication checks for protected resources.
- Role-aware access to protected functionality.

The application should use a consistent session mechanism across its web interface and API.

## 4.4 Employee Dashboard

The employee dashboard should provide:

- Basic employee information.
- Account details.
- Access to permitted employee functionality.
- Navigation to the employee directory.
- Access to the employee's own profile.

Sensitive information must only be returned to authorized users.

## 4.5 Employee Directory

The directory should provide:

- Employee listing.
- Employee search.
- Employee profile viewing.
- Stable employee record identifiers.
- Appropriate separation between public internal directory fields and confidential HR fields.

The application must contain multiple synthetic employee records to support cross-account authorization tests.

## 4.6 Profile Management

Users should be able to view and modify the profile fields they are authorized to manage.

The application must distinguish between:

- User-editable profile fields.
- System-managed account fields.
- Administrator-controlled fields.
- Confidential HR fields.

This functionality is important for testing whether the backend correctly validates which fields a user may modify.

## 4.7 Administrator Dashboard

The administrator dashboard should provide:

- Employee overview.
- Account and role information.
- Basic user-management functionality.
- Administrative statistics.
- Access to designated administrative operations.

All administrative operations must be protected by server-side authorization checks.

## 4.8 REST API

The backend must expose REST API endpoints supporting the application functionality.

Initial endpoint candidates:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Application health |
| GET | `/api/company` | Company information |
| POST | `/api/login` | User authentication |
| POST | `/api/logout` | Session termination |
| GET | `/api/employees` | Employee directory |
| GET | `/api/employees/{id}` | Employee details |
| GET | `/api/profile` | Current employee profile |
| PATCH | `/api/profile` | Update permitted profile fields |
| GET | `/api/admin` | Administrative functionality |
| GET | `/api/admin/users` | Administrative user listing |

The final endpoint structure may be adjusted during implementation.

Each endpoint must have documented:

- Authentication requirements.
- Required role or authorization conditions.
- Permitted request fields.
- Expected response structure.
- Expected HTTP status codes.

The API must not rely on frontend restrictions as an authorization mechanism.

---

# 5. Security Requirements and Traceability

## 5.1 Purpose

Security requirements are the foundation of the NEXORA testing exercise.

Participants must be able to derive test conditions and test cases from explicit requirements.

The intended vulnerabilities must not simply be presented as a list of attacks to attempt.

Instead, participants should receive the expected security behavior and determine whether the application satisfies it.

## 5.2 Security Requirements

The initial security requirement baseline is:

| Requirement ID | Security requirement | Primary testing objective |
|---|---|---|
| SR-01 | An employee may only access confidential profile information belonging to their own account, unless explicitly authorized by their role | Horizontal authorization / IDOR |
| SR-02 | An employee must not access administrator functionality or perform administrator-only operations | Vertical privilege escalation |
| SR-03 | A user may only modify fields they are explicitly authorized to change | Mass assignment / unauthorized modification |
| SR-04 | User-controlled input must not be interpreted as executable SQL | SQL injection |
| SR-05 | User-generated content must be handled and rendered safely | Cross-site scripting |
| SR-06 | Repeated failed authentication attempts must trigger appropriate protection | Authentication controls |
| SR-07 | Logout must invalidate the active authenticated session | Session management |

These requirements describe expected security behavior. They do not disclose the implementation weaknesses to participants.

## 5.3 Requirements-to-Test Traceability

Every primary vulnerability scenario must map to at least one security requirement.

Every security requirement must have corresponding test conditions and test cases.

The initial traceability baseline is:

| Requirement | Test area | Example test condition | Evidence expected |
|---|---|---|---|
| SR-01 | Horizontal access control | An authenticated employee attempts to access another employee's confidential profile | Response content and authorization result |
| SR-02 | Vertical access control | A standard employee attempts to access an administrator-only resource | HTTP response and resulting application behavior |
| SR-03 | Field-level authorization | A user attempts to modify fields outside their permitted profile attributes | Before-and-after record comparison |
| SR-04 | Input handling | Database-backed functionality receives specially crafted user input | Response behavior and database integrity |
| SR-05 | Output handling | User-controlled content is submitted and later rendered | Rendered browser behavior and response evidence |
| SR-06 | Authentication controls | Repeated unsuccessful authentication attempts are performed | Authentication response and subsequent account behavior |
| SR-07 | Session management | A user logs out and attempts to reuse the previous session | Response and access behavior after logout |

The final test case identifiers, preconditions, test data, and expected results must be maintained in the instructor test specification.

## 5.4 Risk-Based Prioritization

Participants should prioritize test conditions according to:

- Business impact.
- Likelihood of exploitation.
- Exposure of the affected functionality.
- Sensitivity of the affected asset.
- Difficulty of detection.
- Potential consequences for confidentiality and integrity.

The organizers should provide a simple risk matrix or risk-ranking template.

The workshop should reward justified prioritization rather than treating every test condition as equally important.

---

# 6. Technical Architecture

## 6.1 Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Web server / reverse proxy | Nginx | Application entry point and request forwarding |
| Backend | Python Flask | Business logic and REST API |
| Frontend | Flask templates, HTML, CSS, vanilla JavaScript | User interface |
| Database | PostgreSQL | Persistent application data |
| Containerization | Docker | Application packaging |
| Orchestration | Docker Compose | Local infrastructure |
| Main security testing tool | OWASP ZAP | Automated web security scanning |
| Manual testing tools | Browser DevTools, cURL | Request inspection and manual testing |
| Distribution | Docker Hub | Versioned container images |
| Source control and documentation | GitHub | Project resources and deployment configuration |

The frontend should use server-rendered Flask templates or lightweight vanilla JavaScript.

A separate React or Vue application and frontend build pipeline are not required for the MVP.

The team should prioritize implementation reliability, portability, and workshop functionality over additional framework complexity.

Python container images should use a compatible slim base image. Alpine is not a mandatory requirement.

## 6.2 Container Architecture

The environment will contain three primary services.

### Web Container — `nexora-web`

Technology: Nginx.

Responsibilities:

- Serve static frontend assets where appropriate.
- Act as the only published application entry point.
- Forward application and API requests to Flask.
- Apply basic reverse-proxy configuration.
- Avoid exposing internal service details.

### Backend Container — `nexora-api`

Technology: Python Flask.

Responsibilities:

- Handle authentication.
- Manage user sessions.
- Enforce role and resource authorization.
- Process application business logic.
- Expose REST API endpoints.
- Validate input.
- Communicate with PostgreSQL.
- Return structured application responses.

### Database Container — `nexora-db`

Technology: PostgreSQL.

Responsibilities:

- Store employee records.
- Store user accounts and password hashes.
- Store role and permission information.
- Store application data.
- Maintain persistent lab state.

Database initialization must occur automatically when the environment is first deployed.

## 6.3 Network Architecture

The Docker environment must use separated application and database communication networks.

**Frontend / application network:**

- Connects Nginx and Flask.
- Allows Nginx to forward requests to the backend.
- Does not expose the backend directly to the host.

**Database network:**

- Connects Flask and PostgreSQL.
- Must not publish PostgreSQL to the host.
- Should be configured as an internal Docker network where compatible with the final deployment design.

Only Nginx should publish the application port.

Default application address:

`http://localhost:8080`

Default port binding:

`127.0.0.1:8080:8080`

The backend and database must not be directly published to the host or public internet.

## 6.4 Database Access and Privileges

PostgreSQL must not be accessed by the Flask application using the database superuser account.

The application should use a dedicated database role with only the permissions required by the application.

Administrative database operations, such as initial schema creation, should be separated from the normal runtime application account where practical.

The database must use synthetic data only.

## 6.5 Infrastructure Isolation

The environment must:

- Avoid privileged containers.
- Avoid Docker socket mounts.
- Avoid unnecessary host filesystem mounts.
- Avoid production credentials and real employee data.
- Avoid exposing unnecessary services.
- Publish only the intended Nginx entry point.
- Restrict unnecessary outbound network access where practical.
- Keep the vulnerable application isolated from production infrastructure.

The lab must not rely on vulnerabilities in the host operating system or Docker Engine.

---

# 7. Database Requirements

## 7.1 Database Technology

PostgreSQL is a required component of the initial architecture.

It provides a realistic relational database environment and allows the workshop to examine application-to-database interactions, data confidentiality, and input handling.

The database will run in its own Docker container.

## 7.2 Core Data Entities

The initial schema should include the following entities.

### Users

Suggested fields:

- user_id
- employee_id
- username
- password_hash
- role
- account_status
- created_at

### Employees

Suggested fields:

- employee_id
- first_name
- last_name
- corporate_email
- department
- position
- personal_phone
- salary
- hr_notes

### Additional Entities

Additional tables may be introduced for:

- Session-related data, if server-side persistence is selected.
- Application audit events.
- Other minimum application functionality.

The schema should remain small and understandable.

## 7.3 Synthetic Testing Data

The application must initialize a predefined set of synthetic records.

The initial dataset should include:

- Multiple employee accounts.
- At least one manager account.
- At least one administrator account.
- Multiple departments.
- Different employee records.
- Confidential fields suitable for authorization testing.

Participant documentation must provide the necessary testing accounts and explain their intended roles.

The private instructor reference must contain the complete account and data mapping.

Passwords must be set specifically for the lab and must never be reused in real environments.

## 7.4 Database Initialization and Reset

The environment must support:

- Automatic initial schema creation.
- Automatic synthetic data initialization.
- Persistent database storage during normal use.
- A documented reset procedure.
- Reproducible initial state for workshop testing.

The reset operation must clearly warn users that it deletes the current lab database state.

---

# 8. Security Vulnerability and Testing Scenario Strategy

## 8.1 General Requirements

The application must contain deliberately introduced, controlled, and reproducible security weaknesses.

Each primary scenario must:

- Be associated with a defined security requirement.
- Have a clear testing objective.
- Be connected to implemented application functionality.
- Produce observable and reproducible behavior.
- Be safe to demonstrate in the local lab.
- Have a corresponding remediation recommendation.

The vulnerable implementation must never be presented as a production-ready application.

## 8.2 Primary Testing Areas

The MVP will focus on the following testing areas:

| ID | Testing area | Associated requirements | Priority |
|---|---|---|---|
| TS-01 | Horizontal access control / IDOR | SR-01 | Critical |
| TS-02 | Vertical privilege escalation | SR-02 | Critical |
| TS-03 | Mass assignment / unauthorized field modification | SR-03 | High |
| TS-04 | SQL injection | SR-04 | High |
| TS-05 | Cross-site scripting | SR-05 | High |
| TS-06 | Authentication protection | SR-06 | High |
| TS-07 | Session invalidation after logout | SR-07 | High |

These are testing objectives, not necessarily seven independent vulnerability findings.

For example, horizontal authorization failures and vertical privilege escalation are related forms of broken access control, but they test different authorization boundaries and should have distinct test objectives.

The final implementation must avoid duplicate findings that merely describe the same underlying behavior using different vulnerability names.

## 8.3 Automated and Manual Testing

The workshop will demonstrate both automated and manually designed testing.

The recommended sequence is:

1. Participants deploy and understand the application.
2. Participants run OWASP ZAP against the authorized application.
3. Teams review and classify scanner observations.
4. Participants identify requirements that require additional testing.
5. Teams design and execute manual test cases.
6. Teams compare automated scanner coverage with manually discovered behavior.

The exercise should demonstrate that automated scanning can identify useful technical issues but cannot replace requirement analysis, authorization reasoning, and business-logic testing.

The organizers must validate the ZAP configuration and scan scope before workshop delivery.

## 8.4 Secondary Observations

The following may be treated as supplementary observations:

- Missing or incorrect security headers.
- Information disclosure.
- Debug information exposure.
- Security misconfiguration.
- Insufficient security event logging.
- Inconsistent error handling.

These should not displace the primary testing objectives.

## 8.5 Private Instructor Specification

The organizing team must maintain a private vulnerability specification and answer key.

It must include:

- Intended vulnerable behavior.
- Affected application components.
- Associated security requirements.
- Expected test cases.
- Reproduction guidance.
- Expected evidence.
- Intended business impact.
- Expected remediation recommendations.
- Known limitations and potential false positives.
- Expected findings and evaluation guidance.

This document must not be distributed through the public participant repository before or during the workshop.

---

# 9. Application Release Strategy

## 9.1 Version 1 — Vulnerable Release

**Release identifier:** `v1`

Version 1 is the only application release required for the workshop.

It contains the intentionally introduced security weaknesses.

Participants use this release to:

- Understand the application's behavior.
- Execute automated scans.
- Design manual security tests.
- Identify and validate findings.
- Collect evidence.
- Evaluate business impact and severity.
- Prepare vulnerability reports.
- Recommend remediation measures.

The release must be frozen and validated before workshop delivery.

## 9.2 Release Reproducibility

The application must be distributed through a versioned Docker image.

Example naming convention:

- `yourusername/nexora-web:v1`
- `yourusername/nexora-api:v1`

The PostgreSQL image should use a fixed, compatible official release.

The Compose configuration must identify the intended application image tags.

The organizers should avoid mutable deployment references and record the exact image references used during the workshop.

The final deployment package should pin image digests where practical to prevent mutable tags from silently changing the delivered environment.

---

# 10. Source Code and Distribution Strategy

## 10.1 Public Repository

The public GitHub repository should contain participant-facing resources and deployment configuration, including:

- Docker Compose configuration.
- Environment templates.
- Deployment instructions.
- Participant documentation.
- Client brief.
- Rules of engagement.
- Security requirements.
- Test case templates.
- Finding report templates.
- Reset procedures.
- Workshop resources.

The vulnerable application source code and private instructor answer key must not be included in the public repository before the workshop.

## 10.2 Docker Hub

Docker Hub will host the vulnerable application images.

The public participant package should provide the necessary image references and deployment instructions.

Only the intended vulnerable release needs to be distributed.

## 10.3 Source Inspection Limitations

Docker images are not a strong source-code confidentiality mechanism.

A participant with access to a local image may be able to inspect container contents or image history.

Therefore:

- The workshop must define application URL testing as the authorized scope.
- Container inspection and source-code extraction must be prohibited by the Rules of Engagement.
- The source repository and private answer key must remain restricted.
- The organizers must not claim that local Docker images are technically tamper-proof or impossible to inspect.

This is a controlled educational environment based on clear scope and participant cooperation, not a hardened anti-tampering system.

## 10.4 Offline Distribution

The organizers should prepare an offline Docker image archive using Docker image save/load functionality.

This archive should contain the exact required image versions.

Participants should be encouraged to download images before the workshop to reduce delays caused by network conditions or Docker Hub rate limits.

---

# 11. Security Testing Tools and Student Prerequisites

## 11.1 Required Software

| Software | Requirement | Purpose |
|---|---|---|
| Docker Engine or Docker Desktop | Required | Run the lab |
| Docker Compose | Required | Orchestrate containers |
| OWASP ZAP | Required | Automated web security testing |
| Firefox or Chrome | Required | Access and test the application |

Docker and Docker Compose are expected to be familiar to most participants through existing coursework.

The organizers must provide a short verification procedure rather than requiring students to learn Docker from the beginning.

## 11.2 Recommended Tools

- Git.
- cURL.
- Browser Developer Tools.

## 11.3 Optional Tools

- Burp Suite Community Edition.
- Postman or Bruno.
- Additional browser inspection tools.

Kali Linux is not mandatory.

Participants should be able to complete the workshop using their existing operating systems.

## 11.4 Pre-Workshop Preparation

Participants should:

1. Verify Docker availability.
2. Verify Docker Compose availability.
3. Install OWASP ZAP.
4. Obtain the NEXORA deployment configuration.
5. Pull the required v1 images before the workshop, if instructed.
6. Verify that the application starts successfully.

The organizers should provide:

- A deployment guide.
- A short environment verification checklist.
- A troubleshooting guide.
- An offline image archive fallback.

## 11.5 Supported Operating Systems

The environment should support:

- Windows with Docker Desktop and an appropriate Linux container environment.
- Linux with Docker Engine and Docker Compose.
- macOS with Docker Desktop.

The organizing team must validate deployment on representative environments.

Special attention should be given to:

- Port conflicts.
- Docker Desktop and WSL2 configuration.
- Linux Docker permissions.
- Filesystem permissions.
- AMD64 and ARM64 compatibility.
- Resource consumption.

The application images should support AMD64 and ARM64 where practical.

---

# 12. Workshop Structure and Delivery

## 12.1 Workshop Parameters

| Attribute | Target |
|---|---|
| Duration | 3 hours |
| Participants | 10–20 students |
| Organizers | 2 students |
| Team size | 3–4 students |
| Expected teams | 3–5 |
| Application release | v1 — Vulnerable |
| Main testing tool | OWASP ZAP |
| Testing approach | Automated and manual |

The workshop should alternate between short theory explanations and practical activities.

It should not begin with a long lecture that leaves insufficient time for testing.

## 12.2 Workshop Schedule

| Time | Activity | Objective |
|---|---|---|
| 00:00–00:15 | Introduction and client briefing | Introduce security testing, NEXORA, scope, and objectives |
| 00:15–00:35 | Asset identification and test planning | Understand assets, security requirements, and risks |
| 00:35–01:40 | Practical testing | Run ZAP, design manual tests, execute tests, and collect evidence |
| 01:40–01:50 | Break | — |
| 01:50–02:25 | Finding validation and reporting | Validate findings, assess impact, and prepare reports |
| 02:25–02:50 | Report finalization | Complete findings, severity assessments, and remediation recommendations |
| 02:50–03:00 | Results and debrief | Compare findings and discuss lessons learned |

The schedule may be adjusted after the complete workshop is rehearsed.

## 12.3 Workshop Learning Flow

### Phase A — Understand

Participants receive the client brief and identify:

- Business assets.
- Application components.
- User roles.
- Security requirements.
- Testing scope.
- Important business risks.

### Phase B — Plan

Teams:

- Identify potential security risks.
- Prioritize test conditions.
- Derive test cases from security requirements.
- Identify necessary accounts and test data.

### Phase C — Execute

Teams:

- Access the application.
- Run the approved ZAP scan.
- Review scanner observations.
- Perform manually designed tests.
- Collect evidence.
- Record actual results.

### Phase D — Evaluate and Report

Teams:

- Validate findings.
- Distinguish confirmed issues from false positives.
- Evaluate impact and severity.
- Recommend corrective actions.
- Prepare reports for their most important findings.

### Phase E — Present and Debrief

Teams:

- Present their most important findings.
- Explain their testing approach.
- Justify severity and business impact.
- Discuss remediation recommendations.
- Compare automated and manual testing results.

## 12.4 Workshop Engagement

To make the activity more engaging without turning it into a CTF, the organizers may introduce:

- A short client change request during the exercise.
- Progressive hint cards for teams that need assistance.
- A final comparison of automated and manual findings.
- Recognition for the best-supported security report.

Hints must guide participants toward the testing objective without simply revealing the answer.

## 12.5 Participant Deliverables

Each team should submit:

1. Asset and risk assessment.
2. Security test cases.
3. Test execution results.
4. Evidence for confirmed findings.
5. Detailed reports for the three most important findings.
6. Remediation recommendations.

The organizers should use pre-filled templates and avoid requiring multiple lengthy reports from every individual participant.

---

# 13. Finding Reports and Evaluation

## 13.1 Finding Report Structure

Each detailed finding should contain:

- Finding ID.
- Vulnerability title.
- Affected component or endpoint.
- Associated security requirement.
- Description.
- Preconditions.
- Reproduction steps.
- Expected behavior.
- Actual behavior.
- Supporting evidence.
- Severity.
- Business impact.
- Remediation recommendation.

The report must distinguish between observed facts and assumptions.

## 13.2 Severity Assessment

The organizers should provide a simplified severity matrix based on:

- Likelihood.
- Impact.
- Asset sensitivity.
- Exploitation conditions.

CVSS may be introduced as supplementary material if time permits.

Participants should explain why they selected a severity level rather than simply assigning a label.

## 13.3 Evaluation Rubric

Suggested evaluation distribution:

| Category | Weight |
|---|---:|
| Risk identification and test planning | 15% |
| Security test execution | 20% |
| Vulnerability identification and requirement coverage | 20% |
| Validation and evidence quality | 20% |
| Impact assessment and remediation | 15% |
| Report quality | 10% |
| **Total** | **100%** |

Evaluation should reward:

- Correct interpretation of requirements.
- Justified test prioritization.
- Appropriate test design.
- Reproducible evidence.
- Accurate evaluation of results.
- Meaningful remediation recommendations.
- Clear and professional reporting.

The number of reported vulnerabilities must not be the primary measure of performance.

---

# 14. Non-Functional Requirements

## 14.1 Portability

The environment must support representative Windows, Linux, and macOS Docker environments.

The application should not require a specific Linux distribution on the participant's host machine.

## 14.2 Performance and Resource Consumption

The environment should remain lightweight enough to run on a typical student laptop.

Initial planning targets:

- 8 GB RAM recommended.
- 2 CPU cores recommended.
- 5 GB available disk space recommended.

These are provisional targets and must be validated against the final images and workload.

## 14.3 Reliability

- Containers must start reliably.
- Health checks must be implemented.
- Service dependencies must be handled.
- Application logs must be accessible.
- PostgreSQL initialization must be reproducible.
- Reset procedures must work reliably.
- The intended vulnerable behaviors must remain reproducible.

## 14.4 Maintainability

- Maintain a clear project structure.
- Separate application, infrastructure, and documentation concerns.
- Keep configuration outside application source code where appropriate.
- Use version control.
- Document deployment and reset procedures.
- Maintain a private instructor reference.
- Keep the public participant resources separate from confidential workshop materials.

## 14.5 Security Isolation

- Publish only the Nginx application entry point.
- Bind the host application port to loopback by default.
- Do not publish backend or database ports.
- Avoid privileged containers.
- Avoid Docker socket mounts.
- Use synthetic data only.
- Keep testing within the authorized local lab.
- Never expose the vulnerable release as a public production service.

---

# 15. Deployment and Lab Management

## 15.1 Participant Deployment

The public repository should provide a simple deployment procedure similar to:

```bash
git clone https://github.com/yourusername/nexora-workshop.git

cd nexora-workshop

cp .env.example .env

docker compose pull

docker compose up -d
```

The final deployment instructions must specify:

- Which Compose configuration to use.
- Which image release to deploy.
- Required environment variables.
- How to verify service health.
- How to access the application.

Default application address:

`http://localhost:8080`

## 15.2 Management Commands

Participants should receive documented commands for:

```bash
docker compose ps

docker compose logs -f

docker compose restart

docker compose down
```

The reset procedure should be documented separately.

## 15.3 Reset Procedure

The reset procedure must:

- Stop the lab services.
- Remove the intended lab database volume.
- Recreate the environment.
- Reinitialize the schema and synthetic data.
- Restore the initial vulnerable application state.

It must clearly warn participants before deleting persistent lab data.

The procedure must not remove unrelated Docker resources or volumes.

---

# 16. Safety and Rules of Engagement

The workshop is restricted to the NEXORA lab application.

Participants must:

- Test only the designated NEXORA application URL.
- Use only supplied fictional accounts.
- Avoid targeting other participants' machines.
- Avoid testing public websites or external infrastructure.
- Avoid denial-of-service activities.
- Avoid destructive actions outside designated disposable lab data.
- Avoid attempts to escape container isolation.
- Avoid inspecting or extracting application containers or source code.
- Follow the defined testing scope.

The organizers must:

- Validate all intentional vulnerabilities before delivery.
- Use fictional data and credentials.
- Avoid real production infrastructure.
- Ensure the vulnerable application is not exposed as a public production service.
- Verify that the lab does not require privileged container execution.
- Clearly communicate the permitted testing scope.

The lab is a controlled educational environment. Its security depends on both technical isolation and compliance with the Rules of Engagement.

---

# 17. Development Roadmap

The project should be developed through the following ordered phases. Each phase establishes the necessary foundation for the next one.

## Phase 1 — Workshop and Security Test Design

**Objective:** Finalize the educational and security testing scope before implementation.

Tasks:

- Confirm the expected ISTQB syllabus and version with the professor.
- Finalize workshop learning objectives.
- Approve the NEXORA business scenario.
- Identify application assets and roles.
- Define the role-permission matrix.
- Define security requirements SR-01 to SR-07.
- Select the primary testing scenarios.
- Prepare initial test conditions.
- Define the participant team structure and deliverables.
- Confirm whether submissions will be evaluated individually or by team.

**Deliverable:** Approved workshop design, security requirements, and initial test specification.

## Phase 2 — Infrastructure Development

**Objective:** Establish the Dockerized infrastructure.

Tasks:

- Create the project repository.
- Establish the project structure.
- Configure Docker Compose.
- Develop the Nginx container.
- Develop the Flask backend container.
- Configure PostgreSQL.
- Create dedicated database credentials and privileges.
- Establish Docker networks.
- Implement health checks.
- Verify service connectivity.
- Verify exposed ports and network isolation.

**Deliverable:** Functional Dockerized infrastructure.

## Phase 3 — Enterprise Application Development

**Objective:** Implement the NEXORA MVP.

Tasks:

- Develop the corporate homepage.
- Implement authentication and sessions.
- Implement employee dashboard.
- Implement employee directory.
- Implement profile viewing and editing.
- Implement role-based functionality.
- Implement administrator dashboard.
- Develop REST API endpoints.
- Integrate PostgreSQL.
- Implement synthetic testing accounts and data.
- Verify expected application functionality.

**Deliverable:** Functional NEXORA enterprise application.

## Phase 4 — Vulnerability Development and Test Specification

**Objective:** Implement and document the intentionally vulnerable application scenarios.

Tasks:

- Implement the selected vulnerabilities in v1.
- Validate every security testing objective.
- Map each scenario to its security requirement.
- Prepare expected test cases and evidence.
- Verify that each intended weakness is reproducible.
- Assess potential false positives and overlapping findings.
- Define appropriate remediation recommendations.
- Prepare the private instructor answer key.

**Deliverable:** Validated vulnerable v1 application and private instructor test specification.

## Phase 5 — Security and Infrastructure Validation

**Objective:** Verify that the lab is reliable and suitable for workshop delivery.

Tasks:

- Test all selected scenarios.
- Verify the expected behavior of each security requirement.
- Validate v1 reproducibility.
- Test ZAP configuration and scan scope.
- Test Docker network isolation.
- Verify exposed ports.
- Test PostgreSQL initialization.
- Test reset procedures.
- Validate application stability.
- Test image architecture compatibility.
- Test deployment on representative operating systems.
- Verify that the Rules of Engagement accurately describe the technical environment.

**Deliverable:** Validated NEXORA testing environment.

## Phase 6 — Distribution and Workshop Preparation

**Objective:** Prepare the complete workshop package.

Tasks:

- Build and tag application images.
- Pin and record final image references.
- Publish the v1 images.
- Prepare the public GitHub repository.
- Write participant deployment instructions.
- Prepare the client brief.
- Prepare the Rules of Engagement.
- Prepare security test case templates.
- Prepare finding report templates.
- Prepare the evaluation rubric.
- Prepare the private instructor answer key.
- Prepare the offline image archive.
- Validate clean-machine deployment.
- Prepare troubleshooting documentation.
- Rehearse the complete three-hour workshop.

**Deliverable:** Complete workshop package ready for delivery.

---

# 18. Project Deliverables

The final project must include:

## Application and Infrastructure

1. Custom-built NEXORA enterprise web application.
2. Nginx web container.
3. Flask backend container.
4. PostgreSQL database container.
5. Docker Compose configuration.
6. Synthetic testing accounts and data.
7. Vulnerable application release (v1).

## Distribution

8. Public GitHub participant repository.
9. Versioned Docker Hub application images.
10. Environment configuration template.
11. Deployment guide.
12. Offline Docker image archive.
13. Infrastructure reset procedure.

## Participant Materials

14. Fictional company client brief.
15. Application overview and asset list.
16. Security requirements.
17. Testing scope and Rules of Engagement.
18. Test case template.
19. Finding report template.
20. Evaluation rubric.
21. Troubleshooting guide.

## Private Instructor Materials

22. Complete test specification.
23. Vulnerability answer key.
24. Expected evidence and outcomes.
25. Test account and data reference.
26. Workshop delivery notes.
27. Instructor scoring guidance.

---

# 19. Acceptance Criteria

The project is ready for workshop delivery when the following criteria are satisfied.

## 19.1 Application

- [ ] The corporate homepage is accessible.
- [ ] Employee authentication works.
- [ ] The three supported roles are implemented.
- [ ] Role permissions are documented.
- [ ] Employee dashboard and directory functionality work.
- [ ] Profile viewing and editing work.
- [ ] The REST API responds correctly.
- [ ] PostgreSQL connectivity works.
- [ ] The application uses a dedicated database role.
- [ ] Synthetic data is initialized automatically.

## 19.2 Security Requirements and Scenarios

- [ ] SR-01 through SR-07 are defined and documented.
- [ ] Every security requirement has corresponding test cases.
- [ ] Every primary testing scenario maps to one or more requirements.
- [ ] Every selected v1 weakness is reproducible.
- [ ] Evidence can be collected safely.
- [ ] ZAP can be used within the authorized testing scope.
- [ ] Manual tests cover meaningful behavior beyond scanner findings.
- [ ] The private instructor answer key is complete.
- [ ] Remediation recommendations are documented for intended findings.

## 19.3 Infrastructure

- [ ] Docker Compose starts the complete environment.
- [ ] Only the intended Nginx application entry point is published.
- [ ] The backend and database ports are not published.
- [ ] Containers do not require privileged execution.
- [ ] No Docker socket mount is required.
- [ ] PostgreSQL initialization works.
- [ ] Reset procedures restore the initial lab state.
- [ ] Images use explicit version tags.
- [ ] Final image references are recorded.
- [ ] Deployment is validated on representative operating systems.
- [ ] A clean-machine deployment has been tested.
- [ ] An offline image archive is available.

## 19.4 Workshop

- [ ] The client brief is complete.
- [ ] The ISTQB learning-objective mapping is reviewed.
- [ ] Participants can deploy and access the application.
- [ ] Participant instructions are complete.
- [ ] Testing and reporting templates are available.
- [ ] The private instructor answer key is prepared.
- [ ] The evaluation rubric is ready.
- [ ] The complete three-hour workshop has been rehearsed.

---

# 20. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Application scope becomes too large | Keep the MVP limited to authentication, profiles, directory, administration, and the REST API |
| PostgreSQL increases setup complexity | Automate initialization, health checks, and reset procedures |
| Vulnerabilities are difficult to reproduce | Maintain controlled accounts, data, and private test specifications |
| Automated scanning misses important behavior | Include manually designed authorization and business-logic tests |
| Students struggle with Docker | Provide pre-workshop verification and an offline image archive |
| Docker Hub downloads are delayed | Ask participants to pull images beforehand and provide an offline fallback |
| Source code reveals intended vulnerabilities | Keep source and answer key private; establish container-inspection restrictions |
| Vulnerabilities are too easy or too difficult to discover | Rehearse the test scenarios and adjust the client brief, requirements, and hints |
| Database reset causes unexpected state | Validate initialization and reset procedures |
| Limited preparation capacity | Prioritize a reliable MVP and avoid unnecessary features |
| Workshop reporting takes too long | Require detailed reports for the three most important findings only |
| ISTQB alignment is inaccurate | Confirm the expected syllabus and version with the professor before finalizing learning objectives |

---

# 21. Future Enhancements

The following features may be considered after the initial workshop:

- Additional enterprise services.
- More advanced API security scenarios.
- Additional authentication mechanisms.
- Controlled SSRF scenarios.
- Vulnerability chaining.
- Centralized security logging.
- Security event visualization.
- Additional application releases.
- Instructor-controlled vulnerability profiles.
- Automated workshop scoring.
- Optional CTF-style challenges.
- A separate remediation and retesting workshop.

These enhancements are outside the initial MVP unless the core application and workshop are already stable.

---

# 22. Open Decisions and Dependencies

The following items must be finalized before implementation or delivery:

| ID | Decision | Dependency |
|---|---|---|
| OD-01 | Confirm the expected ISTQB syllabus and version | Workshop design |
| OD-02 | Confirm the final workshop date | Workshop planning |
| OD-03 | Approve the role-permission matrix | Application and security design |
| OD-04 | Finalize test cases for SR-01 to SR-07 | Security test specification |
| OD-05 | Select the exact v1 vulnerability implementations | Vulnerability implementation |
| OD-06 | Confirm Flask frontend implementation approach | Application architecture |
| OD-07 | Confirm image naming and publication strategy | Distribution |
| OD-08 | Confirm representative deployment platforms and architectures | Infrastructure validation |
| OD-09 | Confirm whether the professor expects individual or team submissions | Workshop planning |

The following decisions are already established for the MVP:

- PostgreSQL will be retained.
- File upload and document management are excluded.
- The frontend will use Flask templates and lightweight JavaScript rather than a separate SPA framework.
- The primary application roles are Employee, Manager, and Administrator.
- The application will have one intentionally vulnerable release: v1.
- Participants will identify, validate, document, and report vulnerabilities.
- Participants are not required to implement fixes or perform retesting.
- Remediation recommendations remain part of the participant deliverables.
- The public participant repository will not contain the private application source or instructor answer key.
- Participants will work in teams of approximately 3–4.
- The workshop will combine automated and manual security testing.

---

# 23. Final Project Definition

NEXORA is a custom-built, Dockerized enterprise web application and practical security testing environment developed to support a university ISTQB-oriented Security Testing workshop.

Participants act as external security testers evaluating a fictional company's internal platform.

They identify assets, interpret security requirements, assess risks, design test cases, execute automated and manual security tests, validate findings, collect evidence, evaluate business impact, prepare vulnerability reports, and recommend remediation.

The environment uses Nginx, Flask, PostgreSQL, Docker, and Docker Compose to provide a reproducible local testing environment.

The workshop emphasizes the responsibilities of a security tester: systematically evaluating an application against defined security requirements and communicating validated findings to the client.

**Project Motto:** Build. Test. Discover. Secure.