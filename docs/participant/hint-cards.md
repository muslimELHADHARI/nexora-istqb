# Progressive Hint Cards

Use these hints only if your team is stuck on a specific security requirement. Each hint points toward a testing technique without revealing the answer.

- **Hint - SR-01 (Data Access Boundaries):**  
  *What the browser hides is not always what the server withholds.* Inspect the network requests made when viewing another employee's directory profile, or check the REST API endpoints listed in the application overview.

- **Hint - SR-02 (Privileged Operations):**  
  An HTML page may return `403 Forbidden` when accessed directly, while the underlying JSON API used to populate that page enforces different checks.

- **Hint - SR-03 (Profile Updates):**  
  Compare the fields displayed as read-only on `/profile` with the JSON payload sent when saving your editable fields. What happens if you include additional attribute names in the `PATCH` request?

- **Hint - SR-04 (Search Input Handling):**  
  Test how the directory search behaves when given SQL meta-characters such as `'`, `"`, or boolean expressions.

- **Hint - SR-05 (User-Generated Content):**  
  Where can an employee store free-form text that is later viewed by other employees in the directory? Check how that text is rendered in the HTML DOM.

- **Hint - SR-06 (Authentication Controls):**  
  Try submitting 6–10 consecutive invalid passwords for a test account. Observe whether response codes, response times, or account status change.

- **Hint - SR-07 (Session Lifecycle):**  
  Copy your `nexora_session` cookie value before clicking **Logout**. After logging out, replay that exact cookie against an authenticated API endpoint using `curl` or DevTools.

- **Hint - SR-08 (Transport Security):**  
  Capture traffic on the loopback interface with **Wireshark** (display filter `http`) while signing in. Check whether credentials and `Cookie:` headers are readable in cleartext.

- **Hint - SC-01 (Chained Attack):**  
  Use `SR-04` (SQL injection) to inspect employee names and `users.username`, then construct a small, bounded list of ~5–10 plausible passwords (e.g., `<firstname>2026`) and test `POST /api/login` (`SR-06`).

- **Hint - SR-09 (Document Upload Handling):**  
  Upload a harmless `.txt` file vs. a `.py` or `.sh` diagnostic script (e.g., running `whoami`) in `/documents` and observe what happens when you open/preview it.
