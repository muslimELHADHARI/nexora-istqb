import datetime
import secrets
from functools import wraps
from flask import g, jsonify, redirect, render_template, request, url_for
from werkzeug.security import check_password_hash

from app.config import Config
from app.db import get_db_cursor


def record_audit_event(user_id, username, event_type, target_resource, details=""):
    """Write an application audit event to PostgreSQL."""
    with get_db_cursor(commit=True) as cur:
        cur.execute(
            """
            INSERT INTO audit_events (user_id, username, event_type, target_resource, details)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (user_id, username, event_type, target_resource, details),
        )


def authenticate_user(username, password):
    """Verify username and password against PostgreSQL password_hash."""
    with get_db_cursor() as cur:
        cur.execute(
            """
            SELECT u.user_id, u.employee_id, u.username, u.password_hash, u.role, u.account_status,
                   e.first_name, e.last_name, e.corporate_email, e.department, e.position
            FROM users u
            JOIN employees e ON e.employee_id = u.employee_id
            WHERE u.username = %s
            """,
            (username,),
        )
        user = cur.fetchone()

    if not user or user["account_status"] != "active":
        return None
    if not check_password_hash(user["password_hash"], password):
        return None
    return dict(user)


def create_session(user_id):
    """Create a persistent server-side session token in PostgreSQL."""
    session_id = secrets.token_urlsafe(32)
    expires_at = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(
        hours=Config.SESSION_TTL_HOURS
    )
    with get_db_cursor(commit=True) as cur:
        cur.execute(
            """
            INSERT INTO user_sessions (session_id, user_id, expires_at, is_active)
            VALUES (%s, %s, %s, TRUE)
            """,
            (session_id, user_id, expires_at),
        )
    return session_id


def set_session_cookie(response, session_id):
    """Attach the session cookie to the HTTP response."""
    response.set_cookie(
        Config.SESSION_COOKIE_NAME,
        session_id,
        max_age=Config.SESSION_TTL_HOURS * 3600,
        httponly=False,
        samesite="Lax",
        path="/",
    )
    return response


def clear_session_cookie(response):
    """Clear the client-side session cookie (NOTE: server-side revocation intentionally omitted for SR-07)."""
    response.delete_cookie(Config.SESSION_COOKIE_NAME, path="/")
    return response


def load_current_user():
    """Load the authenticated user from the nexora_session cookie if active in DB."""
    session_id = request.cookies.get(Config.SESSION_COOKIE_NAME)
    if not session_id:
        g.current_user = None
        return None

    with get_db_cursor() as cur:
        cur.execute(
            """
            SELECT u.user_id, u.employee_id, u.username, u.role, u.account_status,
                   e.first_name, e.last_name, e.corporate_email, e.department,
                   e.position, e.personal_phone, e.salary, e.hr_notes, e.bio
            FROM user_sessions s
            JOIN users u ON u.user_id = s.user_id
            JOIN employees e ON e.employee_id = u.employee_id
            WHERE s.session_id = %s
              AND s.is_active = TRUE
              AND s.expires_at > NOW()
              AND u.account_status = 'active'
            """,
            (session_id,),
        )
        row = cur.fetchone()

    g.current_user = dict(row) if row else None
    return g.current_user


def api_login_required(fn):
    """Require an active authenticated session for REST API endpoints."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not getattr(g, "current_user", None):
            return jsonify({"error": "Authentication required"}), 401
        return fn(*args, **kwargs)
    return wrapper


def page_login_required(fn):
    """Require an active authenticated session for HTML pages."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not getattr(g, "current_user", None):
            return redirect(url_for("pages.login_page"))
        return fn(*args, **kwargs)
    return wrapper


def page_role_required(*allowed_roles):
    """Enforce role authorization on server-rendered HTML pages."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            user = getattr(g, "current_user", None)
            if not user:
                return redirect(url_for("pages.login_page"))
            if user["role"] not in allowed_roles:
                return render_template("error.html", code=403, title="Access Denied", message="You do not have permission to access this resource."), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator
