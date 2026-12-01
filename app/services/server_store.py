"""Local demo inventory.

SSH username and auth values are stored for the form only.
Nothing in this module opens a connection, and auth values are omitted
from values returned to routes so they are not logged or rendered.
"""

from __future__ import annotations

import json
import os
import uuid
from pathlib import Path

AUTH_TYPES = ("password", "key_path")
_MAX_NAME = 80
_MAX_HOST = 255
_MAX_USERNAME = 64
_MAX_SECRET = 512


def _data_path() -> Path:
    configured = os.getenv("SERVER_DATA_PATH")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parents[2] / "data" / "servers.json"


def _load() -> list[dict]:
    path = _data_path()
    if not path.exists():
        return []
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return []
    data = json.loads(raw)
    if not isinstance(data, list):
        return []
    return [item for item in data if isinstance(item, dict)]


def _save(servers: list[dict]) -> None:
    path = _data_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(servers, indent=2), encoding="utf-8")
    temporary.replace(path)


def redact_server(server: dict) -> dict:
    """Return a copy safe to render or log. The auth secret is never included."""
    return {
        "id": server.get("id", ""),
        "name": server.get("name", ""),
        "host": server.get("host", ""),
        "ssh_username": server.get("ssh_username", ""),
        "ssh_auth_type": server.get("ssh_auth_type", ""),
        "ssh_auth_set": bool(server.get("ssh_auth_value")),
    }


def list_servers() -> list[dict]:
    return [redact_server(server) for server in _load()]


def get_server(server_id: str) -> dict | None:
    for server in _load():
        if server.get("id") == server_id:
            return redact_server(server)
    return None


def add_server(
    name: str,
    host: str,
    ssh_username: str = "",
    ssh_auth_type: str = "password",
    ssh_auth_value: str = "",
) -> dict:
    clean_name = name.strip()
    clean_host = host.strip()
    clean_username = ssh_username.strip()
    auth_type = ssh_auth_type if ssh_auth_type in AUTH_TYPES else ""
    if not clean_name or not clean_host:
        raise ValueError("Name and host are required.")
    if len(clean_name) > _MAX_NAME or len(clean_host) > _MAX_HOST:
        raise ValueError("Name or host is too long.")
    if len(clean_username) > _MAX_USERNAME or len(ssh_auth_value) > _MAX_SECRET:
        raise ValueError("SSH fields are too long.")
    if ssh_auth_value and not auth_type:
        raise ValueError("Choose password or key path for the SSH auth value.")

    record = {
        "id": uuid.uuid4().hex,
        "name": clean_name,
        "host": clean_host,
        "ssh_username": clean_username,
        "ssh_auth_type": auth_type or "password",
        "ssh_auth_value": ssh_auth_value,
    }
    servers = _load()
    servers.append(record)
    _save(servers)
    return redact_server(record)


def remove_server(server_id: str) -> bool:
    servers = _load()
    kept = [server for server in servers if server.get("id") != server_id]
    if len(kept) == len(servers):
        return False
    _save(kept)
    return True
