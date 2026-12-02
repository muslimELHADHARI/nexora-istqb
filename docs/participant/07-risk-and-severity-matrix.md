# Risk Prioritization & Severity Matrix

## 1. Risk-Based Test Prioritization
Before executing manual tests, prioritize your test conditions based on:
- **Asset Sensitivity** (e.g., `A-03` salaries, `A-04` HR notes, `A-06` admin functions)
- **Exposure** (unauthenticated vs. authenticated standard employee)
- **Likelihood of Exploitation** (trivial parameter change vs. complex chaining)
- **Potential Impact** (confidentiality breach, privilege escalation, data tampering)

| Priority | Risk Criteria |
|---|---|
| **Critical** | Unauthenticated or standard-user access to privileged admin functions or bulk confidential HR/salary data |
| **High** | Cross-account data exposure, SQL injection, stored XSS, unauthorized field tampering, broken session/auth controls |
| **Medium** | Limited information disclosure, missing defense-in-depth headers |
| **Low** | Minor hardening improvements with negligible direct impact |

---

## 2. Simplified Severity Matrix (for Finding Reports)

| Likelihood \ Impact | Low | Medium | High | Critical |
|---|---|---|---|---|
| **High** | Medium | High | Critical | Critical |
| **Medium** | Low | Medium | High | Critical |
| **Low** | Low | Low | Medium | High |

> [!TIP]
> In your finding report, **justify** why you chose a severity level by referencing the affected asset (`A-01`..`A-08`), exploitation preconditions, and business impact on NEXORA Technologies.
