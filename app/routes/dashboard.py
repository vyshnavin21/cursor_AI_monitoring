import hmac
import secrets

from flask import Blueprint, abort, jsonify, redirect, render_template, request, session, url_for

from app.services.local_monitor import get_live_metrics
from app.services.mock_monitor import get_mock_metrics
from app.services.server_store import add_server, list_servers, remove_server

dashboard_bp = Blueprint("dashboard", __name__)

METRIC_SERVERS = {
    "demo": {"name": "Demo Linux Host", "host": "192.0.2.10", "source": "mock"},
    "local": {"name": "This machine (live)", "host": "127.0.0.1", "source": "local"},
}


@dashboard_bp.route("/")
def index():
    return render_template("index.html")


def _csrf_token() -> str:
    token = session.get("csrf_token")
    if not isinstance(token, str) or not token:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def _reject_bad_csrf() -> None:
    sent = request.form.get("csrf_token", "")
    expected = session.get("csrf_token", "")
    if not isinstance(sent, str) or not isinstance(expected, str):
        abort(400)
    if not expected or not hmac.compare_digest(sent, expected):
        abort(400)


@dashboard_bp.route("/servers", methods=["GET", "POST"])
def servers():
    error = None
    if request.method == "POST":
        _reject_bad_csrf()
        try:
            add_server(
                name=request.form.get("name", ""),
                host=request.form.get("host", ""),
                ssh_username=request.form.get("ssh_username", ""),
                ssh_auth_type=request.form.get("ssh_auth_type", "password"),
                ssh_auth_value=request.form.get("ssh_auth_value", ""),
            )
        except ValueError as exc:
            error = str(exc)
        else:
            return redirect(url_for("dashboard.servers"))
    return render_template(
        "servers.html",
        servers=list_servers(),
        error=error,
        csrf_token=_csrf_token(),
    )


@dashboard_bp.route("/servers/<server_id>/remove", methods=["POST"])
def remove_inventory_server(server_id: str):
    _reject_bad_csrf()
    remove_server(server_id)
    return redirect(url_for("dashboard.servers"))


@dashboard_bp.route("/servers/<server_id>")
def server_detail(server_id: str):
    meta = METRIC_SERVERS.get(server_id)
    if not meta:
        abort(404)
    return render_template(
        "server_detail.html",
        server_id=server_id,
        server_name=meta["name"],
        host=meta["host"],
        metrics_source=meta["source"],
    )


@dashboard_bp.route("/servers/demo")
def server_detail_demo():
    return server_detail("demo")


@dashboard_bp.route("/api/servers/<server_id>/metrics")
def server_metrics(server_id: str):
    if server_id not in METRIC_SERVERS:
        return jsonify({"error": "Server not found"}), 404
    if server_id == "local":
        return jsonify(get_live_metrics())
    return jsonify(get_mock_metrics(server_id))