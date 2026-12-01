# Product Requirements Document — Demo Linux Server Monitoring

**Status:** Demo  
**Audience:** Internal L1 / L2 / L3 infrastructure and application teams  
**Stack:** Python 3.11+, Flask, Jinja2, CSS/JS  
**Run:** Local machine where Cursor is running  

This is a **local demo only**. Keep implementation small: one Flask app, mock metrics, no agents, no SSH collection, no production hardening.

---

## 1. Problem

Operators today log in to Linux servers to inspect live memory, CPU, network, and port usage. This demo gives a **read-only web UI** so the same checks can be done from a browser.

---

## 2. Goals (demo)

- Sign in as a single `admin` user with a hashed password.
- Register Linux servers in the UI (including SSH fields for realism).
- Show **current** CPU, memory, network, and listening-port style metrics.
- Auto-refresh those numbers every few seconds.
- Everything visible after login is **read-only** (no remote actions: no restart, no kill process, no shell).

Out of scope: real remote collection, agents, multi-user roles, alerts, email, historical charts, persistence beyond a local file/SQLite, production deploy.

---

## 3. Users

| Role in real org | Demo access |
| --- | --- |
| L1 / L2 / L3 infra and app teams | Same shared `admin` account |

No per-team accounts or RBAC in this demo.

---

## 4. Features

### 4.1 Read-only UI

- After login, the operator can **view** dashboards and server lists only.
- No buttons that change a remote host.
- Adding/removing a server from the **demo inventory** is allowed (that is local app data, not a change on the Linux host).
- Layout should be simple and clear: status at a glance, then detail.

**Pages (minimal)**

1. Login  
2. Server list (inventory)  
3. Server detail / live metrics (CPU, memory, network, ports)

### 4.2 Sign in

- Default username: **`admin`**.
- Password stored **hashed** (e.g. Werkzeug `generate_password_hash` / `check_password_hash`).
- Default password comes from a local env file (`.env`), never hardcoded in source.
- Session cookie after successful login; unauthenticated users are sent to login.
- Logout is enough; no password-reset flow.

### 4.3 Add Linux servers

From the UI, add a server with at least:

| Field | Purpose |
| --- | --- |
| Display name | Label in the list |
| Host (IP or hostname) | Identity |
| SSH username | Demo field only |
| SSH auth (password or key path) | Demo field only |

- SSH fields are **stored for the demo form**, not used to connect. Field list: [data-model.md](data-model.md).
- Metrics are **simulated** (see §5).
- Operator can list servers and remove one from the inventory.
- Optional: mark a server as reachable / unreachable in the mock layer so the UI can show a simple status badge.

---

## 5. Metrics (mock, live snapshot)

**Source:** generated in-process. No SSH, SNMP, or Prometheus.

**Refresh:** UI auto-refreshes every **5 seconds** (polling an API). No WebSockets.

**History:** none. Show **current values only** (no time-series charts).

**Per server, show:**

| Area | What to display |
| --- | --- |
| CPU | Usage % (0–100) |
| Memory | Used / total (or %) |
| Network | Simple in/out rates (mock numbers + units) |
| Ports | Small list of mock listening ports (e.g. 22, 80, 443) |

Keep the payload small JSON from Flask (`jsonify`).

---

## 6. Non-functional (demo)

- Local only: `flask run` or `python run.py` on localhost.
- One process; default Flask secret and admin hash from `.env`.
- Attractive but lightweight UI (one CSS file, no large frontend framework required).
- Inventory can live in memory or a tiny local JSON/SQLite file; restart may reset mock numbers.

---

## 7. Local run (minimal)

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env   # set SECRET_KEY and ADMIN_PASSWORD (plain; app hashes on first use or stores a hash)
python ../run.py
```

Open `http://127.0.0.1:5000`, sign in as `admin`.

---

## 8. Acceptance (demo)

- [ ] Unauthenticated user cannot see server pages.
- [ ] Login works with `admin` + password; stored secret is hashed, not plain text in code.
- [ ] Operator can add a Linux server (name, host, SSH fields) and see it in the list.
- [ ] Server detail shows CPU, memory, network, and ports.
- [ ] Numbers update on an auto-refresh without logging in again.
- [ ] UI has no controls that imply changing the remote server.
- [ ] App runs locally with Flask; no extra infrastructure.

---

## 9. Decisions captured from intake

| Topic | Decision |
| --- | --- |
| Metrics | Mock / simulated |
| Freshness | Auto-refresh (polling) |
| History | Live snapshot only |
| Auth | Single `admin` user, hashed password |
| Add server | Include SSH credential fields (not used for collection) |
