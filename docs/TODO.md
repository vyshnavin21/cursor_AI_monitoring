# Implementation TODO — Demo Linux Server Monitoring

Track progress against [requirements.md](./requirements.md). Work **one checkbox group at a time**; each step should be a small, reviewable diff suitable for AI-assisted development.

**Legend:** Each phase ends with **Security** and **Docs** sub-tasks—do not skip them.

---

## How to use this list

- [ ] Read `docs/requirements.md` once before starting.
- [ ] After each phase: run the app locally, tick acceptance items, commit when you choose (not required for the demo).

---

## Phase 0 — Repository & local baseline

- [x] Confirm Python 3.11+ and a project root with `app/` layout (`app.py`, `config.py`, `routes/`, `templates/`, `static/`).
- [x] Add `requirements.txt` with pinned minimums (`flask`, `python-dotenv` only unless a step needs more).
- [x] Add `.env.example` with placeholders for `SECRET_KEY` and `ADMIN_PASSWORD` (no real secrets).
- [x] Add or update `.gitignore` (`.env`, `__pycache__`, `.venv`, local data files).
- [x] **Security:** Ensure `.env` is never committed; document that demo runs on `127.0.0.1` only.
- [x] **Docs:** Add a one-paragraph “Local run” pointer in `README.md` linking to `docs/requirements.md`.

---

## Phase 1 — Project initialization & basic UI *(first deliverable)*

> **Implemented:** Single `dashboard` blueprint, `layout.html`, three read-only placeholder pages. Auth/servers blueprints and extra dependencies deferred to Phase 2+ (old modules remain on disk but are not registered).

### 1.1 App factory shell

- [x] Create `create_app()` in `app/app.py`; load config via `app.config.from_object()`.
- [x] Add `run.py` at repo root calling `create_app()` with `if __name__ == "__main__":` guard.
- [x] Add `config.py` with `Dev` config class reading env via `python-dotenv`.
- [x] Register a single blueprint (e.g. `dashboard`) with route `GET /`.
- [x] **Security:** Fail fast at startup if `SECRET_KEY` is missing (no default secret in code).
- [x] **Docs:** Comment in `config.py` which env vars are required for local demo.

### 1.2 Basic attractive layout (no auth yet)

- [x] Add base Jinja template (`layout.html`) with header, nav stub, and main content block.
- [x] Add `static/css/style.css`—simple typography, cards, status colors (readable, not fancy).
- [x] Add placeholder pages: **Home / dashboard**, **Server list** (static empty state), **Server detail** (static mock labels).
- [x] Wire nav links between placeholder pages (read-only copy only; no forms that imply remote actions).
- [x] **Security:** No inline secrets; CSRF not required until POST forms exist (note in README).
- [x] **Docs:** In `README.md`, list the three pages and that metrics are placeholders in this phase.

### 1.3 Phase 1 acceptance

- [x] `python run.py` serves pages on `http://127.0.0.1:5000` with consistent styling.
- [x] **Docs:** Tick Phase 1 complete in this file or add a short “Implemented” note under Phase 1.

---

## Phase 2 — Sign-in, session protection & unit tests *(second deliverable)*

### 2.1 Authentication

- [ ] Add `auth` blueprint: `GET/POST /login`, `POST /logout`.
- [ ] Default username `admin`; validate credentials via service function (thin route).
- [ ] Load admin password from env; compare using Werkzeug password hashing (hash in env or hash-on-startup—never plain text in repo).
- [ ] Use Flask session cookie after successful login; redirect to server list or dashboard.
- [ ] **Security:** Generic error message on failed login (no “user not found” vs “bad password”).
- [ ] **Security:** Set `SESSION_COOKIE_HTTPONLY`; use `SESSION_COOKIE_SAMESITE=Lax` for local demo.
- [ ] **Docs:** Document default credentials setup in `.env.example` comments.

### 2.2 Protect routes

- [ ] Add `@login_required` helper or `before_request` guard on dashboard and server blueprints.
- [ ] Unauthenticated users redirect to login; login page remains public.
- [ ] **Security:** No sensitive paths in query strings; session cleared on logout.
- [ ] **Docs:** Update `requirements.md` acceptance checklist for auth (optional cross-link).

### 2.3 Unit tests (auth)

- [ ] Add `pytest` (and `pytest-flask` if useful) to dev dependencies or `requirements-dev.txt`.
- [ ] Test: login success with valid admin credentials (use test config / env fixture).
- [ ] Test: login failure with wrong password.
- [ ] Test: protected route returns redirect or 401/302 to login when not authenticated.
- [ ] Test: authenticated session can access a protected route.
- [ ] **Security:** Tests use a dedicated `TESTING=True` config and random `SECRET_KEY`—not production `.env`.
- [ ] **Docs:** Add “Run tests” one-liner to `README.md` (`pytest`).

### 2.4 Phase 2 acceptance

- [ ] All auth tests pass locally.
- [ ] Manual: cannot open server pages without logging in.

---

## Phase 3 — Server inventory (add / list / remove)

> **Implemented:** Inventory is a JSON file at `data/servers.json`. Sign-in (Phase 2) is not wired, so `/servers` is still public.

### 3.1 Data layer

- [x] Add `server_store` service: add, list, get-by-id, remove (in-memory or small JSON file under project data dir).
- [x] Define server fields: display name, host, SSH username, SSH auth type + value (password or key path)—**stored only**, never used to connect.
- [x] **Security:** Never log SSH password values; redact in debug output; keep data file in `.gitignore` if used.
- [x] **Docs:** Document that SSH fields are demo-only in `requirements.md` or a short `docs/data-model.md` stub.

### 3.2 UI & API

- [ ] Server list page shows inventory table/cards after login.
- [x] Add-server form (POST) with basic validation (required name + host).
- [x] Remove server action (POST) from inventory only—not on the remote host.
- [x] **Security:** Enable CSRF for POST forms (Flask-WTF or manual token) once forms exist.
- [x] **Security:** Sanitize/escape all user-supplied names in templates (Jinja autoescape on).
- [x] **Docs:** Update README with “Add your first demo server” steps.

### 3.3 Phase 3 acceptance

- [ ] Add, list, and remove work after login; refresh keeps inventory (if persisted).

---

## Phase 4 — Mock metrics & read-only live view

### 4.1 Mock metrics service

- [ ] Add `mock_monitor` (or extend `base_monitor`) returning CPU %, memory used/total, network in/out, port list.
- [ ] Deterministic or seeded randomness per server id so values look stable between polls.
- [ ] Optional: reachable/unreachable badge in mock layer.
- [ ] **Security:** Metrics endpoint requires login; no server-side command execution.
- [ ] **Docs:** Comment in service: “No SSH; PRD §5 mock only.”

### 4.2 JSON API + detail page

- [ ] `GET /api/servers/<id>/metrics` (or equivalent) returns `jsonify()` payload for one server.
- [ ] Server detail page renders current metrics; no edit/kill/restart controls.
- [ ] **Security:** Authorize only logged-in users; validate server id exists (404 via `abort(404)`).
- [ ] **Docs:** Describe API shape in a short comment block or `docs/api.md` (optional, minimal).

### 4.3 Auto-refresh (5s polling)

- [ ] Add small `static/js/dashboard.js` (or `monitor.js`) to poll metrics every 5 seconds on detail page.
- [ ] Handle errors gracefully (show “unable to load metrics” without breaking the page).
- [ ] **Security:** Use same-origin fetch only; no eval of API responses.
- [ ] **Docs:** Note polling interval in README.

### 4.4 Phase 4 acceptance

- [ ] Detail page updates numbers without full reload.
- [ ] UI remains read-only for remote host operations.

---

## Phase 5 — Polish & PRD acceptance

- [ ] Walk through [requirements.md §8 Acceptance](./requirements.md) and tick each item in the app.
- [ ] Empty states: no servers yet, server not found.
- [ ] **Security:** Quick pass: no secrets in templates/JS; `.env` ignored; sessions required on all inventory/metrics routes.
- [ ] **Docs:** Align `README.md` local run steps with `requirements.md §7`.

---

## Phase 6 — CI/CD (GitHub Actions)

### 6.1 Workflow

- [ ] Add `.github/workflows/ci.yml` triggered on `push` and `pull_request` to `main` (or default branch).
- [ ] Jobs: checkout, setup Python 3.11, `pip install -r app/requirements.txt` (+ dev deps for pytest), run `pytest`.
- [ ] Optional: `ruff` or `flake8` lint step (keep minimal—one linter only).
- [ ] **Security:** CI uses env vars from workflow secrets only if needed; use dummy `SECRET_KEY` in workflow `env` for tests.
- [ ] **Docs:** Add “CI” section to README (badge optional) explaining checks run on every PR.

### 6.2 Phase 6 acceptance

- [ ] Workflow passes on a clean clone with tests green.
- [ ] Failed login / auth tests fail the build (proves tests are wired).

---

## Phase 7 — Final local demo checklist

- [ ] Fresh venv, copy `.env.example` → `.env`, set passwords locally.
- [ ] Login → add server → open detail → watch metrics refresh for ~30s.
- [ ] Logout → confirm protected URLs redirect to login.
- [ ] **Security:** Confirm repo has no committed `.env` or real SSH credentials.
- [ ] **Docs:** `docs/requirements.md`, `docs/TODO.md`, and `README.md` are consistent.

---

## Suggested implementation order (summary)

| Order | Phase | Outcome |
| --- | --- | --- |
| 1 | Phase 0–1 | Runnable app + basic UI |
| 2 | Phase 2 | Sign-in + tests |
| 3 | Phase 3 | Server inventory |
| 4 | Phase 4 | Mock live metrics |
| 5 | Phase 5–7 | Acceptance, CI, demo ready |

---

## Notes for AI-assisted work

- Prefer **one blueprint or one test file** per prompt.
- After each phase, run `pytest` and manual browser check on `127.0.0.1`.
- If the repo already implements a step, verify behavior, add missing **Security** / **Docs** items, then check the box—do not rewrite working code without need.