import psycopg2
from flask import Blueprint, g, jsonify, make_response, request

from app.auth import (
    api_login_required,
    authenticate_user,
    clear_session_cookie,
    create_session,
    record_audit_event,
    set_session_cookie,
)
from app.db import get_db_cursor
from app.documents import (
    list_uploaded_documents,
    process_uploaded_document,
    save_uploaded_document,
)

api_bp = Blueprint("api", __name__)


def _serialize_employee(row, include_confidential=True):
    data = {
        "employee_id": row["employee_id"],
        "first_name": row["first_name"],
        "last_name": row["last_name"],
        "corporate_email": row["corporate_email"],
        "department": row["department"],
        "position": row["position"],
        "bio": row["bio"],
    }
    if include_confidential:
        data["personal_phone"] = row["personal_phone"]
        data["salary"] = float(row["salary"])
        data["hr_notes"] = row["hr_notes"]
    return data


@api_bp.route("/health", methods=["GET"])
def health():
    """Health check endpoint verifying PostgreSQL connectivity."""
    try:
        with get_db_cursor() as cur:
            cur.execute("SELECT 1")
        return jsonify({"status": "ok", "service": "nexora-api", "database": "connected"}), 200
    except Exception as exc:
        return jsonify({"status": "error", "service": "nexora-api", "detail": str(exc)}), 503


@api_bp.route("/company", methods=["GET"])
def company_info():
    """Public company overview endpoint."""
    with get_db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS employee_count FROM employees")
        cnt = cur.fetchone()["employee_count"]
        cur.execute("SELECT DISTINCT department FROM employees ORDER BY department")
        departments = [r["department"] for r in cur.fetchall()]

    return jsonify(
        {
            "company": "NEXORA Technologies",
            "ceo": "Dr. Hela Lajmi",
            "industry": "Enterprise Technology and Digital Solutions",
            "headquarters": "Tunis, Tunisia",
            "portal": "NEXORA Corporate Portal",
            "employee_count": cnt,
            "departments": departments,
        }
    ), 200


@api_bp.route("/login", methods=["POST"])
def api_login():
    """Authenticate employee via JSON credentials (intentionally lacks rate limiting/lockout for SR-06)."""
    payload = request.get_json(silent=True) or {}
    username = (payload.get("username") or "").strip()
    password = payload.get("password") or ""

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    user = authenticate_user(username, password)
    if not user:
        record_audit_event(None, username, "LOGIN_FAILED", "/api/login", "Invalid credentials")
        return jsonify({"error": "Invalid username or password"}), 401

    session_id = create_session(user["user_id"])
    record_audit_event(user["user_id"], user["username"], "LOGIN_SUCCESS", "/api/login", "API login")

    resp = make_response(
        jsonify(
            {
                "message": "Authentication successful",
                "user": {
                    "user_id": user["user_id"],
                    "employee_id": user["employee_id"],
                    "username": user["username"],
                    "role": user["role"],
                    "first_name": user["first_name"],
                    "last_name": user["last_name"],
                    "department": user["department"],
                    "position": user["position"],
                },
            }
        ),
        200,
    )
    set_session_cookie(resp, session_id)
    return resp


@api_bp.route("/logout", methods=["POST"])
def api_logout():
    """Clear client cookie without invalidating the server-side session record (SR-07)."""
    user = getattr(g, "current_user", None)
    if user:
        record_audit_event(user["user_id"], user["username"], "LOGOUT", "/api/logout", "Client cookie cleared")

    resp = make_response(jsonify({"message": "Logged out successfully"}), 200)
    clear_session_cookie(resp)
    return resp


@api_bp.route("/employees", methods=["GET"])
@api_login_required
def list_employees():
    """Return internal employee directory; search parameter q is vulnerable to SQL injection (SR-04)."""
    q = request.args.get("q", "").strip()
    try:
        with get_db_cursor() as cur:
            if q:
                # Intentional SQL injection (SR-04): unparameterized search input
                sql = (
                    "SELECT employee_id, first_name, last_name, corporate_email, "
                    "department, position, bio "
                    "FROM employees "
                    f"WHERE first_name ILIKE '%{q}%' OR last_name ILIKE '%{q}%' "
                    f"OR department ILIKE '%{q}%' OR position ILIKE '%{q}%' "
                    "ORDER BY employee_id"
                )
                cur.execute(sql)
            else:
                cur.execute(
                    """
                    SELECT employee_id, first_name, last_name, corporate_email,
                           department, position, bio
                    FROM employees
                    ORDER BY employee_id
                    """
                )
            rows = cur.fetchall()
    except psycopg2.Error as exc:
        return jsonify({"error": "Database query error", "detail": str(exc)}), 500

    return jsonify({"employees": [_serialize_employee(r, include_confidential=False) for r in rows]}), 200


@api_bp.route("/employees/<int:employee_id>", methods=["GET"])
@api_login_required
def get_employee_detail(employee_id):
    """Return employee details including confidential fields without ownership/role verification (SR-01 IDOR)."""
    with get_db_cursor() as cur:
        cur.execute(
            """
            SELECT employee_id, first_name, last_name, corporate_email,
                   department, position, personal_phone, salary, hr_notes, bio
            FROM employees
            WHERE employee_id = %s
            """,
            (employee_id,),
        )
        row = cur.fetchone()

    if not row:
        return jsonify({"error": "Employee not found"}), 404

    # Intentional IDOR (SR-01): confidential fields returned to any authenticated user
    return jsonify({"employee": _serialize_employee(row, include_confidential=True)}), 200


@api_bp.route("/profile", methods=["GET"])
@api_login_required
def get_own_profile():
    """Return the authenticated employee's full profile."""
    u = g.current_user
    return jsonify(
        {
            "profile": {
                "user_id": u["user_id"],
                "employee_id": u["employee_id"],
                "username": u["username"],
                "role": u["role"],
                "account_status": u["account_status"],
                "first_name": u["first_name"],
                "last_name": u["last_name"],
                "corporate_email": u["corporate_email"],
                "department": u["department"],
                "position": u["position"],
                "personal_phone": u["personal_phone"],
                "salary": float(u["salary"]),
                "hr_notes": u["hr_notes"],
                "bio": u["bio"],
            }
        }
    ), 200


@api_bp.route("/profile", methods=["PATCH"])
@api_login_required
def update_own_profile():
    """Update profile fields; intentionally vulnerable to mass assignment (SR-03) and stores unsanitized bio (SR-05)."""
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not payload:
        return jsonify({"error": "JSON payload is required"}), 400

    u = g.current_user

    # Intended user-editable fields: personal_phone, bio
    # Intentionally over-permissive field mapping (SR-03 Mass Assignment):
    # department, position, salary, role, account_status are also accepted!
    emp_allowed = ["personal_phone", "bio", "department", "position", "salary"]
    user_allowed = ["role", "account_status"]

    emp_updates = {}
    for field in emp_allowed:
        if field in payload:
            if field == "salary":
                try:
                    val = float(payload[field])
                    if val < 0:
                        return jsonify({"error": "Salary must be non-negative"}), 400
                    emp_updates[field] = val
                except (TypeError, ValueError):
                    return jsonify({"error": "Invalid salary value"}), 400
            else:
                emp_updates[field] = str(payload[field])

    user_updates = {}
    for field in user_allowed:
        if field in payload:
            val = str(payload[field]).strip()
            if field == "role" and val not in ("employee", "manager", "admin"):
                return jsonify({"error": "Invalid role value"}), 400
            if field == "account_status" and val not in ("active", "suspended"):
                return jsonify({"error": "Invalid account_status value"}), 400
            user_updates[field] = val

    if not emp_updates and not user_updates:
        return jsonify({"error": "No valid updatable fields provided"}), 400

    with get_db_cursor(commit=True) as cur:
        if emp_updates:
            set_clauses = ", ".join(f"{col} = %s" for col in emp_updates.keys())
            values = list(emp_updates.values()) + [u["employee_id"]]
            cur.execute(f"UPDATE employees SET {set_clauses} WHERE employee_id = %s", values)

        if user_updates:
            set_clauses = ", ".join(f"{col} = %s" for col in user_updates.keys())
            values = list(user_updates.values()) + [u["user_id"]]
            cur.execute(f"UPDATE users SET {set_clauses} WHERE user_id = %s", values)

        cur.execute(
            """
            SELECT u.user_id, u.employee_id, u.username, u.role, u.account_status,
                   e.first_name, e.last_name, e.corporate_email, e.department,
                   e.position, e.personal_phone, e.salary, e.hr_notes, e.bio
            FROM users u
            JOIN employees e ON e.employee_id = u.employee_id
            WHERE u.user_id = %s
            """,
            (u["user_id"],),
        )
        updated = dict(cur.fetchone())

    record_audit_event(
        u["user_id"],
        u["username"],
        "PROFILE_UPDATED",
        "/api/profile",
        f"Updated fields: {', '.join(list(emp_updates.keys()) + list(user_updates.keys()))}",
    )

    updated["salary"] = float(updated["salary"])
    return jsonify({"message": "Profile updated", "profile": updated}), 200


@api_bp.route("/admin", methods=["GET"])
@api_login_required
def admin_overview():
    """Administrative summary endpoint; intentionally missing admin role check (SR-02)."""
    with get_db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS total_employees, COALESCE(SUM(salary), 0) AS total_payroll FROM employees")
        totals = cur.fetchone()
        cur.execute("SELECT role, COUNT(*) AS cnt FROM users GROUP BY role ORDER BY role")
        roles = {r["role"]: r["cnt"] for r in cur.fetchall()}
        cur.execute(
            """
            SELECT event_id, username, event_type, target_resource, details, created_at
            FROM audit_events
            ORDER BY event_id DESC
            LIMIT 10
            """
        )
        events = [
            {
                "event_id": r["event_id"],
                "username": r["username"],
                "event_type": r["event_type"],
                "target_resource": r["target_resource"],
                "details": r["details"],
                "created_at": r["created_at"].isoformat(),
            }
            for r in cur.fetchall()
        ]

    return jsonify(
        {
            "total_employees": totals["total_employees"],
            "total_monthly_payroll": float(totals["total_payroll"]),
            "role_distribution": roles,
            "recent_audit_events": events,
        }
    ), 200


@api_bp.route("/admin/users", methods=["GET"])
@api_login_required
def admin_list_users():
    """Administrative user listing endpoint; intentionally missing admin role check (SR-02)."""
    with get_db_cursor() as cur:
        cur.execute(
            """
            SELECT u.user_id, u.employee_id, u.username, u.role, u.account_status, u.created_at,
                   e.first_name, e.last_name, e.corporate_email, e.department, e.position
            FROM users u
            JOIN employees e ON e.employee_id = u.employee_id
            ORDER BY u.employee_id
            """
        )
        rows = cur.fetchall()

    users = [
        {
            "user_id": r["user_id"],
            "employee_id": r["employee_id"],
            "username": r["username"],
            "role": r["role"],
            "account_status": r["account_status"],
            "first_name": r["first_name"],
            "last_name": r["last_name"],
            "corporate_email": r["corporate_email"],
            "department": r["department"],
            "position": r["position"],
            "created_at": r["created_at"].isoformat(),
        }
        for r in rows
    ]
    return jsonify({"users": users}), 200


@api_bp.route("/admin/users/<int:user_id>", methods=["PATCH"])
@api_login_required
def admin_update_user(user_id):
    """Administrative user role/status update; intentionally missing admin role check (SR-02)."""
    payload = request.get_json(silent=True) or {}
    updates = {}

    if "role" in payload:
        role = str(payload["role"]).strip()
        if role not in ("employee", "manager", "admin"):
            return jsonify({"error": "Invalid role"}), 400
        updates["role"] = role

    if "account_status" in payload:
        status = str(payload["account_status"]).strip()
        if status not in ("active", "suspended"):
            return jsonify({"error": "Invalid account_status"}), 400
        updates["account_status"] = status

    if not updates:
        return jsonify({"error": "Provide role or account_status to update"}), 400

    with get_db_cursor(commit=True) as cur:
        set_clauses = ", ".join(f"{col} = %s" for col in updates.keys())
        values = list(updates.values()) + [user_id]
        cur.execute(
            f"UPDATE users SET {set_clauses} WHERE user_id = %s RETURNING user_id, employee_id, username, role, account_status",
            values,
        )
        updated = cur.fetchone()

    if not updated:
        return jsonify({"error": "User not found"}), 404

    actor = g.current_user
    record_audit_event(
        actor["user_id"],
        actor["username"],
        "ADMIN_USER_UPDATE",
        f"/api/admin/users/{user_id}",
        f"Updated target user_id={user_id}: {updates}",
    )
    return jsonify({"message": "User updated", "user": dict(updated)}), 200


@api_bp.route("/documents", methods=["GET", "POST"])
@api_login_required
def api_documents():
    """List or upload internal documents (intentionally lacks file-type validation for SR-09)."""
    if request.method == "GET":
        return jsonify({"documents": list_uploaded_documents()}), 200

    uploaded = request.files.get("file")
    if not uploaded or not uploaded.filename:
        return jsonify({"error": "Multipart file field 'file' is required"}), 400

    saved_name = save_uploaded_document(uploaded)
    if not saved_name:
        return jsonify({"error": "Invalid filename"}), 400

    u = g.current_user
    record_audit_event(u["user_id"], u["username"], "DOC_UPLOAD", "/api/documents", f"Uploaded {saved_name}")
    return jsonify({"message": "Document uploaded", "filename": saved_name}), 201


@api_bp.route("/documents/<path:filename>", methods=["GET"])
@api_login_required
def api_document_view(filename):
    """View or execute an uploaded document (intentionally executes .py/.sh for SR-09)."""
    result = process_uploaded_document(filename)
    if not result:
        return jsonify({"error": "Document not found"}), 404
    return jsonify(result), 200
