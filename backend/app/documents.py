import os
import subprocess
from flask import current_app

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico"}
TEXT_EXTS = {".txt", ".md", ".csv", ".log", ".json", ".xml", ".yaml", ".yml", ".ini", ".conf", ".html", ".htm"}


def get_upload_dir():
    upload_dir = current_app.config.get("UPLOAD_FOLDER", "/app/uploads")
    os.makedirs(upload_dir, exist_ok=True)
    return upload_dir


def resolve_safe_path(filename):
    """Resolve a single-segment filename inside the disposable upload folder."""
    clean_name = os.path.basename((filename or "").strip())
    if not clean_name or clean_name in (".", ".."):
        return None, None
    upload_dir = os.path.realpath(get_upload_dir())
    target = os.path.realpath(os.path.join(upload_dir, clean_name))
    if not target.startswith(upload_dir + os.sep):
        return None, None
    return clean_name, target


def list_uploaded_documents():
    """List files currently stored in the upload directory."""
    upload_dir = get_upload_dir()
    items = []
    for name in sorted(os.listdir(upload_dir)):
        full = os.path.join(upload_dir, name)
        if os.path.isfile(full):
            items.append({"filename": name, "size": os.path.getsize(full)})
    return items


def save_uploaded_document(file_storage):
    """Save uploaded file without validating file extension or content (SR-09)."""
    clean_name, target = resolve_safe_path(file_storage.filename)
    if not clean_name:
        return None
    file_storage.save(target)
    return clean_name


def process_uploaded_document(filename):
    """View or execute an uploaded document (intentionally executes .py/.sh files for SR-09)."""
    clean_name, target = resolve_safe_path(filename)
    if not clean_name or not os.path.isfile(target):
        return None

    ext = os.path.splitext(clean_name)[1].lower()
    if ext == ".py":
        proc = subprocess.run(
            ["python3", target],
            capture_output=True,
            text=True,
            timeout=5,
            cwd=get_upload_dir(),
        )
        return {
            "filename": clean_name,
            "mode": "executed (python3)",
            "output": (proc.stdout or "") + (proc.stderr or ""),
            "returncode": proc.returncode,
        }
    if ext == ".sh":
        proc = subprocess.run(
            ["/bin/sh", target],
            capture_output=True,
            text=True,
            timeout=5,
            cwd=get_upload_dir(),
        )
        return {
            "filename": clean_name,
            "mode": "executed (/bin/sh)",
            "output": (proc.stdout or "") + (proc.stderr or ""),
            "returncode": proc.returncode,
        }
    if ext in IMAGE_EXTS:
        return {
            "filename": clean_name,
            "mode": "image-preview",
            "raw_url": f"/documents/raw/{clean_name}",
            "output": "",
            "returncode": 0,
        }
    if ext == ".pdf":
        return {
            "filename": clean_name,
            "mode": "pdf-preview",
            "raw_url": f"/documents/raw/{clean_name}",
            "output": "",
            "returncode": 0,
        }
    if ext in TEXT_EXTS or ext == "":
        with open(target, "r", encoding="utf-8", errors="replace") as fh:
            return {
                "filename": clean_name,
                "mode": "text-preview",
                "output": fh.read(),
                "returncode": 0,
            }

    return {
        "filename": clean_name,
        "mode": "binary-download",
        "raw_url": f"/documents/raw/{clean_name}",
        "output": f"Binary file ({os.path.getsize(target)} bytes)",
        "returncode": 0,
    }
