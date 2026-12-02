import psycopg2
from flask import Blueprint, g, make_response, redirect, render_template, request, url_for

from app.auth import (
    authenticate_user,
    clear_session_cookie,
    create_session,
    page_login_required,
    page_role_required,
    record_audit_event,
    set_session_cookie,
)
from app.db import get_db_cursor

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/", methods=["GET"])
def index():
    """Corporate homepage."""
    with get_db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS employee_count FROM employees")
        emp_count = cur.fetchone()["employee_count"]
        cur.execute("SELECT department, COUNT(*) AS cnt FROM employees GROUP BY department ORDER BY department")
        departments = cur.fetchall()
    return render_template("index.html", emp_count=emp_count, departments=departments)


@pages_bp.route("/login", methods=["GET", "POST"])
def login_page():
    """Employee login page (intentionally lacks rate limiting/lockout for SR-06)."""
    if getattr(g, "current_user", None):
        return redirect(url_for("pages.dashboard"))

    error = None
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        password = request.form.get("password") or ""
        user = authenticate_user(username, password)
        if not user:
            record_audit_event(None, username, "LOGIN_FAILED", "/login", "Invalid credentials")
            error = "Invalid username or password."
            return render_template("login.html", error=error, username=username), 401

        session_id = create_session(user["user_id"])
        record_audit_event(user["user_id"], user["username"], "LOGIN_SUCCESS", "/login", "Web login")
        resp = make_response(redirect(url_for("pages.dashboard")))
        set_session_cookie(resp, session_id)
        return resp

    return render_template("login.html", error=error, username="")


@pages_bp.route("/logout", methods=["POST"])
def logout_page():
    """Logout handler clearing browser cookie without invalidating server-side session (SR-07)."""
    user = getattr(g, "current_user", None)
    if user:
        record_audit_event(user["user_id"], user["username"], "LOGOUT", "/logout", "Client cookie cleared")

    resp = make_response(redirect(url_for("pages.login_page")))
    clear_session_cookie(resp)
    return resp


@pages_bp.route("/dashboard", methods=["GET"])
@page_login_required
def dashboard():
    """Authenticated employee dashboard."""
    with get_db_cursor() as cur:
        cur.execute(
            "SELECT COUNT(*) AS dept_count FROM employees WHERE department = %s",
            (g.current_user["department"],),
        )
        dept_count = cur.fetchone()["dept_count"]
        cur.execute("SELECT COUNT(*) AS total_count FROM employees")
        total_count = cur.fetchone()["total_count"]
    return render_template("dashboard.html", dept_count=dept_count, total_count=total_count)


@pages_bp.route("/directory", methods=["GET"])
@page_login_required
def directory():
    """Internal employee directory and search (search query q vulnerable to SQLi for SR-04)."""
    q = request.args.get("q", "").strip()
    db_error = None
    employees = []
    try:
        with get_db_cursor() as cur:
            if q:
                # Intentional SQL injection (SR-04) matching /api/employees?q=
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
            employees = cur.fetchall()
    except psycopg2.Error as exc:
        db_error = str(exc)

    return render_template("directory.html", employees=employees, q=q, db_error=db_error)


@pages_bp.route("/employees/<int:employee_id>", methods=["GET"])
@page_login_required
def employee_detail(employee_id):
    """Employee profile view; hides confidential fields in UI for non-owners while bio is rendered unescaped (SR-05)."""
    with get_db_cursor() as cur:
        cur.execute(
            """
            SELECT e.employee_id, e.first_name, e.last_name, e.corporate_email,
                   e.department, e.position, e.personal_phone, e.salary, e.hr_notes, e.bio,
                   u.role, u.account_status
            FROM employees e
            JOIN users u ON u.employee_id = e.employee_id
            WHERE e.employee_id = %s
            """,
            (employee_id,),
        )
        emp = cur.fetchone()

    if not emp:
        return render_template("error.html", code=404, title="Employee Not Found", message="No employee record matches that ID."), 404

    can_view_confidential = (
        g.current_user["employee_id"] == emp["employee_id"]
        or g.current_user["role"] == "admin"
    )
    return render_template("employee_detail.html", emp=emp, can_view_confidential=can_view_confidential)


@pages_bp.route("/profile", methods=["GET"])
@page_login_required
def profile_page():
    """Current employee profile viewing and editing page."""
    return render_template("profile.html")


@pages_bp.route("/manager", methods=["GET"])
@page_login_required
@page_role_required("manager", "admin")
def manager_page():
    """Manager overview showing department roster."""
    u = g.current_user
    with get_db_cursor() as cur:
        if u["role"] == "admin":
            cur.execute(
                """
                SELECT employee_id, first_name, last_name, corporate_email, department, position, personal_phone
                FROM employees
                ORDER BY department, employee_id
                """
            )
        else:
            cur.execute(
                """
                SELECT employee_id, first_name, last_name, corporate_email, department, position, personal_phone
                FROM employees
                WHERE department = %s
                ORDER BY employee_id
                """,
                (u["department"],),
            )
        team = cur.fetchall()
    return render_template("manager.html", team=team)


@pages_bp.route("/admin", methods=["GET"])
@page_login_required
@page_role_required("admin")
def admin_page():
    """Administrator dashboard (HTML route protected by server-side role check; underlying API lacks check for SR-02)."""
    return render_template("admin.html")
