# Security Policy for Agents — VIDYAVERSE

> **CRITICAL RULE — READ FIRST**
> **NEVER update any code, configuration, secret, dependency, permission, or security setting without asking the project owner first and receiving explicit approval.**

Every AI agent working on **VIDYAVERSE** must follow this security policy alongside [`agent.md`](./agent.md).

---

## 1. Approval & Change Control

- **Ask before modifying anything**: Even if you spot a security issue, misconfiguration, or missing `.gitignore` entry, **do not silently edit or fix it**. Report the finding to the owner and ask for permission first.
- **No unapproved installs or external commands**: Never install packages, run untrusted scripts, or send repository data to external services without explicit owner consent.

---

## 2. Secrets, Credentials & Environment Safety

- **Never hardcode secrets** in source files (`SECRET_KEY`, database passwords, API keys, JWT secrets, SMTP credentials, OAuth secrets).
- **Never commit sensitive files**: `.env`, `db.sqlite3`, private keys, logs, or credential files must never be committed or pushed.
- **Never expose secrets in output**: Do not print environment variables, tokens, passwords, or private keys in terminal logs, responses, or comments.
- **Current Development Note**: `vidyaVerse/vidyaVerse/settings.py` currently uses Django's generated development `SECRET_KEY`, `DEBUG = True`, and `ALLOWED_HOSTS = []`. Do not treat this as production-safe, and ask the owner before refactoring settings to environment variables or updating `.gitignore`.

---

## 3. School Data & Access Control (PII Protection)

A School Management System handles sensitive Personal Identifiable Information (PII) (students, parents/guardians, teachers, staff, attendance, grades, financial/fee records).

- **Deny by default**: Every API endpoint and view must enforce explicit authentication and authorization (`permission_classes` in DRF, login/role checks in Django views). Never use `AllowAny` on sensitive or mutating endpoints unless explicitly approved by the owner.
- **Role-Based & Object-Level Authorization**:
  - Verify both **role** (e.g., Admin, Teacher, Student, Parent) and **ownership/scope** (e.g., a student or parent can only access their own records, not another student's).
  - Always scope `get_queryset()` / object lookups to the authorized user.
- **Minimize Data Exposure**:
  - Do not use `fields = "__all__"` blindly on serializers for user or sensitive models.
  - Never expose password hashes, internal tokens, or unnecessary PII in API responses.

---

## 4. Input Validation & Common Vulnerability Prevention

- **SQL Injection**: Use Django ORM parameterized queries. Avoid `.raw()`, `.extra()`, or raw cursor string formatting.
- **Mass Assignment / Over-posting**: Explicitly list allowed writable fields in DRF serializers and mark sensitive fields (such as `role`, `is_staff`, `is_superuser`, `is_active`) as `read_only=True` unless managed by an approved admin-only flow.
- **XSS & Template Injection**: Do not bypass Django auto-escaping (`|safe`, `mark_safe`) on user-supplied input.
- **CSRF & Middleware**: Never disable `CsrfViewMiddleware`, `SecurityMiddleware`, `XFrameOptionsMiddleware`, or `AUTH_PASSWORD_VALIDATORS` without explicit owner approval.
- **File Uploads**: If file uploads are added later, validate file extensions, MIME types, and size limits, and never execute or serve uploaded files unsafely.
- **Unsafe Deserialization**: Never use `pickle`, `yaml.load` (unsafe loader), `eval()`, or `exec()` on user-controlled data.

---

## 5. Reporting Security Findings

If you discover a vulnerability, leaked secret, insecure dependency, or overly permissive endpoint:

1. **Stop and do not alter files automatically.**
2. **Explain the risk clearly** with the exact file path and line numbers.
3. **Propose a fix and ask the owner for approval** before making any changes.
