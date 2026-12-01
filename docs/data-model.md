# Server inventory

Each demo server is a record in `data/servers.json` (gitignored):

| Field | Meaning |
| --- | --- |
| `id` | Local id used to remove the row |
| `name` | Display name |
| `host` | IP or hostname |
| `ssh_username` | Demo field only |
| `ssh_auth_type` | `password` or `key_path` |
| `ssh_auth_value` | Password or key path, stored only |

SSH fields are not used to open a connection. List and detail views receive a redacted copy, so the auth value is not rendered or written to logs by the inventory service.
