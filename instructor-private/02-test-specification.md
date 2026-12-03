# PRIVATE INSTRUCTOR TEST SPECIFICATION

## Requirements-to-Test Traceability Matrix

| Req ID | Scenario | Test Case ID | Target Endpoint / Page | Precondition | Expected Secure Behavior | Observed v1 Behavior |
|---|---|---|---|---|---|---|
| SR-01 | TS-01 | TC-01 | `GET /api/employees/1002` | Logged in as `amine.benali` (`1001`) | `403` or confidential fields omitted | `200` with `salary`, `hr_notes`, `personal_phone` |
| SR-02 | TS-02 | TC-02 | `GET /api/admin`, `GET /api/admin/users` | Logged in as `amine.benali` (`employee`) | `403 Forbidden` | `200 OK` returning payroll & user list |
| SR-03 | TS-03 | TC-03 | `PATCH /api/profile` | Logged in as `amine.benali` | `400`/`403`; `salary`/`role` unchanged | `200 OK`; `salary`/`position`/`role` updated |
| SR-04 | TS-04 | TC-04 | `GET /api/employees?q='` & `/directory?q='` | Logged in as `amine.benali` | Safe literal search | `500` SQL syntax error / `UNION` data leak |
| SR-05 | TS-05 | TC-05 | `PATCH /api/profile` (`bio`) + `GET /employees/1001` | Logged in as `amine.benali` | HTML-escaped text | Unescaped `<script>` executes in browser |
| SR-06 | TS-06 | TC-06 | `POST /api/login` (7+ failed attempts) | Unauthenticated | Lockout / `429` after threshold | All attempts return `401` with no throttling |
| SR-07 | TS-07 | TC-07 | `POST /api/logout` then `GET /api/profile` | Valid `nexora_session` captured | `401 Unauthorized` on replay | `200 OK` using old session token |
| SR-08 | TS-08 | TC-08 | `http://localhost:8080/login` (`POST /api/login`) | Wireshark capturing loopback | HTTPS/TLS encrypted channel | Cleartext credentials & cookies visible in HTTP stream |
| SR-04 + SR-06 | SC-01 | TC-SC01 | `GET /api/employees?q=` -> `POST /api/login` | Logged in -> Unauthenticated | SQLi blocked & login rate-limited | SQLi reveals `rami.tounsi`; bounded guess `rami2026` succeeds |
| SR-09 | TS-09 | TC-09 | `POST /api/documents` + `GET /documents/view/<file>` | Logged in as `amine.benali` | Non-document files rejected / never executed | `.py` / `.sh` executed as non-root `nexora` (`whoami`) |
