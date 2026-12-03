
from werkzeug.security import generate_password_hash
from app.db import get_db_cursor

SYNTHETIC_EMPLOYEES = [
    {
        "employee_id": 1000,
        "first_name": "Hela",
        "last_name": "Lajmi",
        "corporate_email": "hela.lajmi@nexora.tn",
        "department": "Executive Leadership",
        "position": "Founder & Chief Executive Officer (CEO)",
        "personal_phone": "+216 98 001 985",
        "salary": 12500.00,
        "hr_notes": "CEO Executive Note: Refuses to sign off on production deployment until 100% of ISTQB test cases pass. Former REGIM-Lab Quality & Communication Co-Manager; IEEE Region 8 veteran.",
        "bio": "Founder & CEO of NEXORA Technologies. Ph.D. in Computer Engineering (ENIS), ISTQB-certified Agile Tester, and Associate Professor of Software Testing (ISIMG). Researching intelligent systems, automated testing, and V2V/V2I communications.",
        "username": "hela.lajmi",
        "password": "NexoraCEO#ISTQB2026",
        "role": "admin",
    },
    {
        "employee_id": 1001,
        "first_name": "Amine",
        "last_name": "Benali",
        "corporate_email": "amine.benali@nexora.tn",
        "department": "Engineering",
        "position": "Software Engineer",
        "personal_phone": "+216 52 140 811",
        "salary": 3600.00,
        "hr_notes": "Annual review Q1: Meets expectations. Approved for cloud certification stipend.",
        "bio": "Full-stack developer working on internal enterprise tooling.",
        "username": "amine.benali",
        "password": "NexoraEmp1!2026",
        "role": "employee",
    },
    {
        "employee_id": 1002,
        "first_name": "Sarah",
        "last_name": "Trabelsi",
        "corporate_email": "sarah.trabelsi@nexora.tn",
        "department": "Engineering",
        "position": "QA Analyst",
        "personal_phone": "+216 55 219 402",
        "salary": 3450.00,
        "hr_notes": "CONFIDENTIAL: Requested medical leave accommodation for Q2; pending HR medical certificate verification.",
        "bio": "Quality assurance specialist focused on regression and API testing.",
        "username": "sarah.trabelsi",
        "password": "NexoraEmp2!2026",
        "role": "employee",
    },
    {
        "employee_id": 1003,
        "first_name": "Karim",
        "last_name": "Mansouri",
        "corporate_email": "karim.mansouri@nexora.tn",
        "department": "Engineering",
        "position": "Engineering Manager",
        "personal_phone": "+216 98 304 115",
        "salary": 6400.00,
        "hr_notes": "Leadership track. Eligible for 12% performance bonus based on portal delivery.",
        "bio": "Leading the core platform engineering teams in Tunis.",
        "username": "karim.mansouri",
        "password": "NexoraMgr1!2026",
        "role": "manager",
    },
    {
        "employee_id": 1004,
        "first_name": "Youssef",
        "last_name": "Gharbi",
        "corporate_email": "youssef.gharbi@nexora.tn",
        "department": "Security & IT",
        "position": "IT Systems Administrator",
        "personal_phone": "+216 22 918 770",
        "salary": 5900.00,
        "hr_notes": "Privileged infrastructure custodian. Holds emergency break-glass portal admin privileges.",
        "bio": "Enterprise infrastructure, Linux servers, and internal identity systems.",
        "username": "youssef.gharbi",
        "password": "NexoraAdm#9042",
        "role": "admin",
    },
    {
        "employee_id": 1005,
        "first_name": "Nadia",
        "last_name": "Khelifi",
        "corporate_email": "nadia.khelifi@nexora.tn",
        "department": "Human Resources",
        "position": "HR Operations Director",
        "personal_phone": "+216 98 774 205",
        "salary": 7800.00,
        "hr_notes": "Executive committee member. Authorized custodian for compensation bands.",
        "bio": "Overseeing people operations, compensation, and compliance at NEXORA.",
        "username": "nadia.khelifi",
        "password": "NexoraHrAdm#7718",
        "role": "admin",
    },
    {
        "employee_id": 1006,
        "first_name": "Mehdi",
        "last_name": "Bouazizi",
        "corporate_email": "mehdi.bouazizi@nexora.tn",
        "department": "Operations",
        "position": "Operations Manager",
        "personal_phone": "+216 50 612 908",
        "salary": 6150.00,
        "hr_notes": "Strong delivery record; recommended for Q4 salary band adjustment.",
        "bio": "Coordinating client delivery operations and internal SLAs.",
        "username": "mehdi.bouazizi",
        "password": "NexoraOpsMgr#4410",
        "role": "manager",
    },
    {
        "employee_id": 1007,
        "first_name": "Ines",
        "last_name": "Jaziri",
        "corporate_email": "ines.jaziri@nexora.tn",
        "department": "Human Resources",
        "position": "HR Specialist",
        "personal_phone": "+216 24 551 319",
        "salary": 3250.00,
        "hr_notes": "Completed onboarding policy revision. No disciplinary flags.",
        "bio": "Employee relations, onboarding, and talent coordination.",
        "username": "ines.jaziri",
        "password": "NexoraEmp!3307",
        "role": "employee",
    },
    {
        "employee_id": 1008,
        "first_name": "Omar",
        "last_name": "Belhadj",
        "corporate_email": "omar.belhadj@nexora.tn",
        "department": "Finance",
        "position": "Financial Analyst",
        "personal_phone": "+216 29 883 412",
        "salary": 4100.00,
        "hr_notes": "CONFIDENTIAL: Placed on informal performance check-in following Q1 forecasting delay.",
        "bio": "Budget forecasting and enterprise financial reporting.",
        "username": "omar.belhadj",
        "password": "NexoraEmp!3308",
        "role": "employee",
    },
    {
        "employee_id": 1009,
        "first_name": "Salma",
        "last_name": "Chaabane",
        "corporate_email": "salma.chaabane@nexora.tn",
        "department": "Finance",
        "position": "Payroll Coordinator",
        "personal_phone": "+216 53 409 127",
        "salary": 3800.00,
        "hr_notes": "Handles monthly payroll reconciliation. Background check renewed 2026-01.",
        "bio": "Managing payroll operations and statutory compliance.",
        "username": "salma.chaabane",
        "password": "NexoraEmp!3309",
        "role": "employee",
    },
    {
        "employee_id": 1010,
        "first_name": "Tarek",
        "last_name": "Haddad",
        "corporate_email": "tarek.haddad@nexora.tn",
        "department": "Security & IT",
        "position": "Network Engineer",
        "personal_phone": "+216 21 740 658",
        "salary": 4550.00,
        "hr_notes": "On-call rotation Tier-2. Approved for firewall architecture training.",
        "bio": "Corporate network segmentation, VPN, and perimeter defense.",
        "username": "tarek.haddad",
        "password": "NexoraEmp!3310",
        "role": "employee",
    },
    {
        "employee_id": 1011,
        "first_name": "Rim",
        "last_name": "Ayari",
        "corporate_email": "rim.ayari@nexora.tn",
        "department": "Sales & Marketing",
        "position": "Account Executive",
        "personal_phone": "+216 97 112 834",
        "salary": 4200.00,
        "hr_notes": "Exceeded Q1 enterprise quota by 18%. Commission payout scheduled.",
        "bio": "Enterprise client partnerships across North Africa and EMEA.",
        "username": "rim.ayari",
        "password": "NexoraEmp!3311",
        "role": "employee",
    },
    {
        "employee_id": 1012,
        "first_name": "Bilel",
        "last_name": "Souissi",
        "corporate_email": "bilel.souissi@nexora.tn",
        "department": "Engineering",
        "position": "DevOps Engineer",
        "personal_phone": "+216 54 902 361",
        "salary": 4900.00,
        "hr_notes": "Primary maintainer of CI/CD pipelines. Pending promotion review to Senior DevOps.",
        "bio": "Container infrastructure, CI/CD automation, and observability.",
        "username": "bilel.souissi",
        "password": "NexoraEmp!3312",
        "role": "employee",
    },
    {
        "employee_id": 1013,
        "first_name": "Meriem",
        "last_name": "Hammami",
        "corporate_email": "meriem.hammami@nexora.tn",
        "department": "Operations",
        "position": "Project Coordinator",
        "personal_phone": "+216 26 334 790",
        "salary": 3500.00,
        "hr_notes": "Relocation allowance approved through August 2026.",
        "bio": "Cross-functional project tracking and stakeholder reporting.",
        "username": "meriem.hammami",
        "password": "NexoraEmp!3313",
        "role": "employee",
    },
    {
        "employee_id": 1014,
        "first_name": "Rami",
        "last_name": "Tounsi",
        "corporate_email": "rami.tounsi@nexora.tn",
        "department": "Sales & Marketing",
        "position": "Digital Marketing Specialist",
        "personal_phone": "+216 58 721 044",
        "salary": 3300.00,
        "hr_notes": "Completed probation period successfully on 2026-03-01.",
        "bio": "B2B digital campaigns, brand presence, and product marketing.",
        "username": "rami.tounsi",
        "password": "rami2026",
        "role": "employee",
    },
    {
        "employee_id": 1015,
        "first_name": "Leila",
        "last_name": "Mejri",
        "corporate_email": "leila.mejri@nexora.tn",
        "department": "Engineering",
        "position": "Data Engineer",
        "personal_phone": "+216 23 615 982",
        "salary": 4750.00,
        "hr_notes": "CONFIDENTIAL: Written warning issued 2026-02 regarding unapproved data export test.",
        "bio": "Building reliable ETL pipelines and analytical data models.",
        "username": "leila.mejri",
        "password": "NexoraEmp!3315",
        "role": "employee",
    },
]


def ensure_seeded():
    """
    Idempotently create the 16 synthetic employee records and their user accounts.

    The transaction-level advisory lock serializes concurrent Gunicorn workers.
    It is released automatically when this transaction commits or rolls back.
    """
    with get_db_cursor(commit=True) as cur:
        # Keep the lock until the transaction finishes. Unlike pg_advisory_lock(),
        # pg_advisory_xact_lock() cannot be released before the seed transaction commits.
        cur.execute("SELECT pg_advisory_xact_lock(783451)")

        employees_inserted = 0
        users_inserted = 0

        for emp in SYNTHETIC_EMPLOYEES:
            cur.execute(
                """
                INSERT INTO employees (
                    employee_id,
                    first_name,
                    last_name,
                    corporate_email,
                    department,
                    position,
                    personal_phone,
                    salary,
                    hr_notes,
                    bio
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (employee_id) DO NOTHING
                RETURNING employee_id
                """,
                (
                    emp["employee_id"],
                    emp["first_name"],
                    emp["last_name"],
                    emp["corporate_email"],
                    emp["department"],
                    emp["position"],
                    emp["personal_phone"],
                    emp["salary"],
                    emp["hr_notes"],
                    emp["bio"],
                ),
            )
            if cur.fetchone() is not None:
                employees_inserted += 1

            cur.execute(
                """
                INSERT INTO users (
                    employee_id,
                    username,
                    password_hash,
                    role,
                    account_status
                )
                VALUES (%s, %s, %s, %s, 'active')
                ON CONFLICT (employee_id) DO NOTHING
                RETURNING employee_id
                """,
                (
                    emp["employee_id"],
                    emp["username"],
                    generate_password_hash(emp["password"]),
                    emp["role"],
                ),
            )
            if cur.fetchone() is not None:
                users_inserted += 1

        # Write the initialization audit event once, and only when this run
        # actually inserted at least one employee or user account.
        if employees_inserted or users_inserted:
            cur.execute(
                """
                INSERT INTO audit_events (
                    username,
                    event_type,
                    target_resource,
                    details
                )
                SELECT
                    'system',
                    'SEED_INIT',
                    'database',
                    'Seeded 16 synthetic NEXORA employee records and user accounts'
                WHERE NOT EXISTS (
                    SELECT 1
                    FROM audit_events
                    WHERE username = 'system'
                      AND event_type = 'SEED_INIT'
                      AND target_resource = 'database'
                )
                """
            )
