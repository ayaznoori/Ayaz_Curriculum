"""Paginated campus shuttle API for lecture 4.2 (stdlib only)."""
from __future__ import annotations
import json, re, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 18766
VALID_KEY = "campus-shuttle-demo-2611"
DATA = json.loads((Path(__file__).parent / "bus_departures.json").read_text(encoding="utf-8"))
DEPARTURES = DATA["departures"]
_server = None
_thread = None


def paginate(stop_id: str, page: int, page_size: int):
    matched = sorted(
        [d for d in DEPARTURES if d["stop_id"] == stop_id],
        key=lambda x: (x["eta_min"], x["trip_id"]),
    )
    total = len(matched)
    pages = max(1, (total + page_size - 1) // page_size) if total else 1
    page = max(1, min(page, pages))
    start = (page - 1) * page_size
    chunk = matched[start : start + page_size]
    return {
        "stop_id": stop_id,
        "stop_name": chunk[0]["stop_name"] if chunk else "",
        "page": page,
        "page_size": page_size,
        "total_pages": pages,
        "total_count": total,
        "has_next": page < pages,
        "departures": chunk,
    }


def route_get(path, headers=None, params=None):
    headers = headers or {}
    params = params or {}
    key = headers.get("X-Bus-Key", "")
    if path == "/v1/health":
        return 200, {"service": "campus-shuttle-paged", "status": "ok"}
    m = re.fullmatch(r"/v1/stops/([A-Z0-9]+)/departures", path)
    if not m:
        return 404, {"error": "route_not_found", "path": path}
    if key != VALID_KEY:
        return 401, {"error": "missing_or_bad_key"}
    stop_id = m.group(1)
    if stop_id == "ST99":
        return 404, {"error": "stop_not_found", "stop_id": stop_id}
    page = int(params.get("page", 1))
    page_size = int(params.get("page_size", 3))
    return 200, paginate(stop_id, page, page_size)


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        return

    def do_GET(self):
        parsed = urlparse(self.path)
        qs = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        code, payload = route_get(
            parsed.path, {"X-Bus-Key": self.headers.get("X-Bus-Key", "")}, qs
        )
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def start_server(host=HOST, port=PORT):
    global _server
    if _server:
        return _server
    _server = HTTPServer((host, port), H)
    _server.serve_forever()
    return _server


def boot_background(host=HOST, port=PORT, wait=2.0):
    global _thread
    if _thread and _thread.is_alive():
        return
    _thread = threading.Thread(target=start_server, args=(host, port), daemon=True)
    _thread.start()
    import time

    time.sleep(wait)
