# Agent Guidelines — VIDYAVERSE

> **CRITICAL RULE — READ FIRST**
> **NEVER update, create, edit, delete, migrate, install, commit, or push anything without asking the project owner first and receiving explicit approval.**

This document applies to every AI agent working on the **VIDYAVERSE** School Management System backend repository.

---

## 1. Mandatory Permission Policy (Zero Unapproved Changes)

Before making **any** modification to the workspace or repository, an agent **MUST**:

1. **Ask first** — Clearly explain *what* you plan to change, *which files* or commands are involved, and *why*.
2. **Wait for explicit approval** from the owner before running write operations.
3. **Stay strictly within scope** — Only perform the exact changes approved by the owner.

This rule applies to:
- Creating, editing, renaming, or deleting any file (code, docs, config, tests).
- Running dependency commands (`uv add`, `uv remove`, `uv sync`, `pip install`, etc.).
- Running Django database or project commands (`makemigrations`, `migrate`, `createsuperuser`, `flush`, etc.).
- Running Git state-changing commands (`git add`, `git commit`, `git push`, `git reset`, `git rebase`, branch/remote changes).
- Modifying security, authentication, permissions, or environment settings (see [`sequrity.md`](./sequrity.md)).

Read-only inspection (reading files, searching code, checking `git status`) is allowed to answer questions or prepare a proposal, unless restricted by [`sequrity.md`](./sequrity.md).

---

## 2. Project Overview

- **Project Name**: VIDYAVERSE (`vidyaverse`)
- **Purpose**: Backend for a School Management System.
- **Tech Stack**:
  - Python `>= 3.14` (managed via `uv`)
  - Django `6.1.4`
  - Django REST Framework `3.18.3`
  - Database: SQLite (`vidyaVerse/db.sqlite3` in local development)

## Architecture and Role Scope

VIDYAVERSE is distributed school-management software, with one software clone per school, not a centralized SaaS platform. General Management handles school-wide roles and responsibilities separately from Class Management, which handles class-related responsibilities.

---

## 3. Repository Structure

```text
vidyaVerse/
├── pyproject.toml              # Project metadata and uv dependencies
├── requirements.txt            # Pip/uv dependency list
├── README.md                   # Project description
├── agent.md                    # Agent rules and workflow (this file)
├── sequrity.md                 # Security rules for all agents
├── src/vidyaverse/             # uv package source
└── vidyaVerse/                 # Django project root
    ├── manage.py               # Django management script
    ├── vidyaVerse/             # Core Django configuration (settings, urls, asgi, wsgi)
    └── mainServer/             # Primary Django app (models, views, admin, tests, migrations)
```

---

## 4. Engineering & Workflow Standards

When approved to work on a task:

1. **Read Security Rules First**: Follow every requirement in [`sequrity.md`](./sequrity.md).
2. **Use `uv` for Python Execution**:
   - Run project commands through `uv run` (e.g., `uv run python vidyaVerse/manage.py check`) rather than global Python.
3. **Keep Changes Clean & Minimal**:
   - Avoid duplicating logic; reuse Django/DRF patterns, serializers, permissions, and helpers.
   - Preserve existing comments, docstrings, and unrelated code.
4. **Database & Migrations**:
   - Never hand-edit existing applied migrations or delete `db.sqlite3` without explicit approval.
5. **Testing & Verification**:
   - After approved edits, verify with relevant checks (e.g., `uv run python vidyaVerse/manage.py check` / `test`) if permitted.
   - Never fabricate test results, file paths, or behavior—only report what was directly observed.
6. **Communication**:
   - Be concise, cite exact file paths, and flag any risks, missing requirements, or security concerns immediately before acting.

## about readme.md
- Keep updating Readme file when it is nesseary

## Coding Style 
- Keep coding style simple and biggner frrendily
- use function based view writing
- don't use depricated and unsecure module and methods. And if User try to use give him alert.

- during writing view use following style:
   Write all API endpoints using Django REST Framework (DRF) consistently. Follow these rules:
1. Always use DRF views: Use @api_view (or APIView) and DRF's Response for every endpoint—including login, logout, and utility views—even if they don't use a serializer.
2. Never use plain Django HTTP helpers: Do not use JsonResponse, json.loads(request.body), @require_POST, @require_http_methods, or @csrf_exempt.
3. Use DRF request & auth decorators: Read payloads via request.data, return errors as Response({"detail": "..."}, status=status.HTTP_...), and manage access using @authentication_classes([SessionAuthentication]) and @permission_classes([...]).
4. Unwrap Django's request when needed: When calling Django's built-in authenticate(), login(), or logout(), pass request._request.
Match the exact style of this example:
python
@api_view(["POST"])
@authentication_classes([SessionAuthentication])
@permission_classes([IsAuthenticated])
def example_view(request):
    value = request.data.get("key")
    if not value:
        return Response({"detail": "Key is required."}, status=status.HTTP_400_BAD_REQUEST)
    return Response({"detail": "Success"}, status=status.HTTP_200_OK)

- Don't use plain django functionality without askin.

