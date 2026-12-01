# Demo Linux Server Monitoring

Local Flask demo for read-only Linux server metrics (mock data in later phases). Full product scope is in [docs/requirements.md](docs/requirements.md); implementation steps are in [docs/TODO.md](docs/TODO.md).

## Local run

Use Python **3.11+** if available (3.10 works for this demo). From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set SECRET_KEY at minimum
python run.py
```

Open **http://127.0.0.1:5002** only. This app is intended for local development on your machine, not as a network-facing service.

## Phase 1 UI (current)

| Page | URL | Notes |
| --- | --- | --- |
| Home / dashboard | `/` | Overview placeholder |
| Server list | `/servers` | Add, list, and remove demo servers |
| Live CPU & memory (this PC) | `/servers/local` | Real stats via `psutil`, refreshes every 5s |
| Demo Linux host | `/servers/demo` | Simulated metrics, refreshes every 5s |

Metric values on the detail pages are still placeholders until Phase 4. The server list form is CSRF-protected. Sign-in from Phase 2 is not wired yet, so `/servers` is still reachable without a session.

## Add your first demo server

1. Open http://127.0.0.1:5002/servers
2. Enter a display name and host. SSH username and a password or key path are optional.
3. Save. The row stays in the list after refresh (`data/servers.json` on this machine).
4. **Remove from inventory** deletes that local row only. The app does not connect to the host.

SSH values are stored for the demo form and are not shown again. See [docs/data-model.md](docs/data-model.md).

## Security

- Never commit `.env`; use `.env.example` for variable names only.
- Bind the dev server to `127.0.0.1` (see `run.py`).