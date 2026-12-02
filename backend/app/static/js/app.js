document.addEventListener("DOMContentLoaded", () => {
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
                    return;
                }
                alertBox.innerHTML = `<div class="alert alert-success">Profile updated successfully.</div>`;
            } catch (err) {
                alertBox.innerHTML = `<div class="alert alert-error">Network error while saving profile.</div>`;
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
                <td>${u.user_id}</td>
                <td>EMP-${u.employee_id}</td>
                <td>${u.username}</td>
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
                    return;
                }
                alertBox.innerHTML = `<div class="alert alert-success">Updated user #${userId} (${body.user.username}).</div>`;
            });
        });

        const auditBody = document.querySelector("#adminAuditTable tbody");
        auditBody.innerHTML = "";
        for (const ev of stats.recent_audit_events || []) {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td>${ev.event_id}</td>
                <td>${ev.username || "-"}</td>
                <td>${ev.event_type}</td>
                <td>${ev.target_resource || "-"}</td>
                <td>${ev.details || "-"}</td>
                <td>${new Date(ev.created_at).toLocaleString()}</td>
            `;
            auditBody.appendChild(tr);
        }
    } catch (err) {
        alertBox.innerHTML = `<div class="alert alert-error">Error communicating with admin API.</div>`;
    }
};
