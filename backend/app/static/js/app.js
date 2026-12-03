function showToast(message, type = "success") {
    let container = document.getElementById("toastContainer");
    if (!container) {
        container = document.createElement("div");
        container.id = "toastContainer";
        container.className = "toast-container";
        document.body.appendChild(container);
    }
    const toast = document.createElement("div");
    toast.className = `toast toast-${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => {
        toast.remove();
    }, 3400);
}

function animateCountUp(el, target) {
    const duration = 650;
    const start = performance.now();
    const step = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.round(target * eased);
        if (progress < 1) {
            requestAnimationFrame(step);
        } else {
            el.textContent = target;
        }
    };
    requestAnimationFrame(step);
}

document.addEventListener("DOMContentLoaded", () => {
    // Cursor spotlight glow on stat cards
    document.querySelectorAll(".stat-card").forEach((card) => {
        card.addEventListener("mousemove", (e) => {
            const rect = card.getBoundingClientRect();
            card.style.setProperty("--mx", `${e.clientX - rect.left}px`);
            card.style.setProperty("--my", `${e.clientY - rect.top}px`);
        });
    });

    // Animated KPI count-ups
    document.querySelectorAll("[data-countup]").forEach((el) => {
        const val = parseInt(el.getAttribute("data-countup"), 10);
        if (!Number.isNaN(val)) {
            animateCountUp(el, val);
        }
    });

    // Staggered reveal for cards & table rows
    document.querySelectorAll(".card, .hero-banner, .ceo-bento").forEach((el, idx) => {
        if (!el.classList.contains("reveal")) {
            el.classList.add("reveal");
            el.style.animationDelay = `${Math.min(idx * 0.05, 0.25)}s`;
        }
    });

    // Mobile sidebar toggle
    const menuBtn = document.getElementById("mobileMenuBtn");
    const sidebar = document.getElementById("appSidebar");
    if (menuBtn && sidebar) {
        menuBtn.addEventListener("click", () => {
            sidebar.classList.toggle("open");
        });
    }

    // Command palette (Ctrl+K)
    const cmdBackdrop = document.getElementById("cmdBackdrop");
    const cmdTrigger = document.getElementById("cmdTrigger");
    const cmdInput = document.getElementById("cmdInput");
    const cmdResults = document.getElementById("cmdResults");

    if (cmdBackdrop && cmdInput && cmdResults) {
        const items = Array.from(cmdResults.querySelectorAll(".cmd-item"));

        const openPalette = () => {
            cmdBackdrop.classList.add("open");
            cmdInput.value = "";
            items.forEach((el) => { el.style.display = "flex"; });
            setTimeout(() => cmdInput.focus(), 20);
        };

        const closePalette = () => {
            cmdBackdrop.classList.remove("open");
        };

        if (cmdTrigger) {
            cmdTrigger.addEventListener("click", openPalette);
        }

        document.addEventListener("keydown", (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
                e.preventDefault();
                if (cmdBackdrop.classList.contains("open")) {
                    closePalette();
                } else {
                    openPalette();
                }
            } else if (e.key === "Escape" && cmdBackdrop.classList.contains("open")) {
                closePalette();
            }
        });

        cmdBackdrop.addEventListener("click", (e) => {
            if (e.target === cmdBackdrop) {
                closePalette();
            }
        });

        cmdInput.addEventListener("input", () => {
            const term = cmdInput.value.trim().toLowerCase();
            items.forEach((el) => {
                const text = el.textContent.toLowerCase();
                el.style.display = text.includes(term) ? "flex" : "none";
            });
        });
    }

    // Department quick-filter pills on /directory
    const deptPills = document.querySelectorAll("[data-dept-filter]");
    const dirRows = document.querySelectorAll("[data-dept-row]");
    if (deptPills.length && dirRows.length) {
        deptPills.forEach((pill) => {
            pill.addEventListener("click", () => {
                deptPills.forEach((p) => p.classList.remove("active"));
                pill.classList.add("active");
                const targetDept = pill.getAttribute("data-dept-filter");
                dirRows.forEach((row) => {
                    const rowDept = row.getAttribute("data-dept-row");
                    row.style.display = targetDept === "all" || rowDept === targetDept ? "" : "none";
                });
            });
        });
    }

    // Copy-to-clipboard buttons
    document.querySelectorAll("[data-copy]").forEach((btn) => {
        btn.addEventListener("click", async () => {
            const val = btn.getAttribute("data-copy");
            try {
                await navigator.clipboard.writeText(val);
                showToast(`Copied: ${val}`, "success");
            } catch {
                showToast("Copy not supported in this browser context", "error");
            }
        });
    });

    // Profile edit handler (/profile)
    const profileForm = document.getElementById("profileForm");
    if (profileForm) {
        profileForm.addEventListener("submit", async (event) => {
            event.preventDefault();
            const alertBox = document.getElementById("profileAlert");
            const payload = {
                personal_phone: document.getElementById("personal_phone").value,
                bio: document.getElementById("bio").value,
            };

            try {
                const res = await fetch("/api/profile", {
                    method: "PATCH",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(payload),
                });
                const data = await res.json();
                if (!res.ok) {
                    alertBox.innerHTML = `<div class="alert alert-error">${data.error || "Failed to update profile."}</div>`;
                    showToast(data.error || "Update failed", "error");
                    return;
                }
                alertBox.innerHTML = `<div class="alert alert-success">Profile updated successfully.</div>`;
                showToast("Profile saved", "success");
            } catch {
                alertBox.innerHTML = `<div class="alert alert-error">Network error while saving profile.</div>`;
                showToast("Network error", "error");
            }
        });
    }
});

window.initAdminConsole = async function initAdminConsole() {
    const alertBox = document.getElementById("adminAlert");
    try {
        const [statsRes, usersRes] = await Promise.all([
            fetch("/api/admin"),
            fetch("/api/admin/users"),
        ]);

        if (!statsRes.ok || !usersRes.ok) {
            alertBox.innerHTML = `<div class="alert alert-error">Failed to load administrative data.</div>`;
            return;
        }

        const stats = await statsRes.json();
        const usersData = await usersRes.json();

        document.getElementById("statEmployees").textContent = stats.total_employees;
        document.getElementById("statPayroll").textContent = `${stats.total_monthly_payroll.toFixed(0)} TND`;
        const rd = stats.role_distribution || {};
        document.getElementById("statRoles").textContent = `${rd.employee || 0} / ${rd.manager || 0} / ${rd.admin || 0}`;

        const usersBody = document.querySelector("#adminUsersTable tbody");
        usersBody.innerHTML = "";
        for (const u of usersData.users) {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td class="mono">${u.user_id}</td>
                <td class="mono">EMP-${u.employee_id}</td>
                <td class="mono">${u.username}</td>
                <td>${u.first_name} ${u.last_name}</td>
                <td>${u.department}</td>
                <td>
                    <select data-user-role="${u.user_id}">
                        <option value="employee" ${u.role === "employee" ? "selected" : ""}>employee</option>
                        <option value="manager" ${u.role === "manager" ? "selected" : ""}>manager</option>
                        <option value="admin" ${u.role === "admin" ? "selected" : ""}>admin</option>
                    </select>
                </td>
                <td>
                    <select data-user-status="${u.user_id}">
                        <option value="active" ${u.account_status === "active" ? "selected" : ""}>active</option>
                        <option value="suspended" ${u.account_status === "suspended" ? "selected" : ""}>suspended</option>
                    </select>
                </td>
                <td><button type="button" class="btn btn-primary btn-sm" data-save-user="${u.user_id}">Save</button></td>
            `;
            usersBody.appendChild(tr);
        }

        usersBody.querySelectorAll("button[data-save-user]").forEach((btn) => {
            btn.addEventListener("click", async () => {
                const userId = btn.getAttribute("data-save-user");
                const role = usersBody.querySelector(`select[data-user-role="${userId}"]`).value;
                const account_status = usersBody.querySelector(`select[data-user-status="${userId}"]`).value;

                const res = await fetch(`/api/admin/users/${userId}`, {
                    method: "PATCH",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ role, account_status }),
                });
                const body = await res.json();
                if (!res.ok) {
                    alertBox.innerHTML = `<div class="alert alert-error">${body.error || "Update failed."}</div>`;
                    showToast(body.error || "Update failed", "error");
                    return;
                }
                alertBox.innerHTML = `<div class="alert alert-success">Updated user #${userId} (${body.user.username}).</div>`;
                showToast(`Saved ${body.user.username}`, "success");
            });
        });

        const auditBody = document.querySelector("#adminAuditTable tbody");
        auditBody.innerHTML = "";
        for (const ev of stats.recent_audit_events || []) {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td class="mono">${ev.event_id}</td>
                <td class="mono">${ev.username || "-"}</td>
                <td><span class="pill pill-neutral">${ev.event_type}</span></td>
                <td class="mono">${ev.target_resource || "-"}</td>
                <td>${ev.details || "-"}</td>
                <td class="tabular">${new Date(ev.created_at).toLocaleString()}</td>
            `;
            auditBody.appendChild(tr);
        }
    } catch {
        alertBox.innerHTML = `<div class="alert alert-error">Error communicating with admin API.</div>`;
    }
};
