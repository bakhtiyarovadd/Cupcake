"""Local Python server and JSON API for the Cupcake Bakery demo."""

from __future__ import annotations

import json
import re
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data.json"
HOST = "127.0.0.1"
PORT = 8000
MAX_BODY = 1_000_000
LOCK = threading.Lock()

PRICES = {
    "standard": 30_000,
    "family": 55_000,
    "honey": 75_000,
    "croissant": 12_000,
    "almond": 18_000,
    "cookie": 10_000,
    "oat": 8_000,
    "baguette": 14_000,
    "sourdough": 20_000,
    "samsa": 15_000,
    "cinnamon": 14_000,
    "lemonade": 12_000,
    "tea": 10_000,
    "americano": 15_000,
    "cappuccino": 20_000,
}


def read_state() -> dict:
    if not DATA_FILE.exists():
        return {}
    try:
        value = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def valid_phone(value: object) -> bool:
    return value in (None, "") or (isinstance(value, str) and re.fullmatch(r"\d{7,15}", value) is not None)


def validate_state(state: dict) -> str | None:
    profile = state.get("profile", {})
    if not isinstance(profile, dict) or not valid_phone(profile.get("phone", "")):
        return "Phone numbers must contain 7 to 15 digits only."

    orders = state.get("orders", [])
    if not isinstance(orders, list) or len(orders) > 500:
        return "Order history is invalid."

    for order in orders:
        if not isinstance(order, dict) or not valid_phone(order.get("phone", "")):
            return "An order phone number must contain digits only."
        lines = order.get("lines", [])
        if not isinstance(lines, list) or len(lines) > len(PRICES):
            return "An order has an invalid product list."
        subtotal = 0
        for line in lines:
            if not isinstance(line, dict):
                return "An order line is invalid."
            product_id = line.get("id")
            quantity = line.get("qty")
            if product_id not in PRICES or not isinstance(quantity, int) or isinstance(quantity, bool) or not 1 <= quantity <= 99:
                return "An order line has an invalid product or quantity."
            if line.get("price") != PRICES[product_id]:
                return "An order line price does not match the catalog."
            subtotal += PRICES[product_id] * quantity
        expected_discount = round(subtotal * 0.1) if order.get("discount") and subtotal >= 100_000 else 0
        if order.get("subtotal") != subtotal or order.get("discount") != expected_discount or order.get("total") != subtotal - expected_discount:
            return "An order total does not match its product prices and quantities."

    stock = state.get("stock", {})
    if not isinstance(stock, dict) or any(
        product_id not in PRICES or not isinstance(count, int) or isinstance(count, bool) or not 0 <= count <= 999
        for product_id, count in stock.items()
    ):
        return "Inventory values must be whole numbers from 0 to 999."
    return None


class BakeryHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_json(self, status: int, value: dict) -> None:
        payload = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self) -> None:
        if self.path == "/api/state":
            with LOCK:
                self.send_json(200, read_state())
            return
        if self.path.startswith("/api/"):
            self.send_json(404, {"error": "API route not found."})
            return
        super().do_GET()

    def do_POST(self) -> None:
        if self.path != "/api/state":
            self.send_json(404, {"error": "API route not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "Invalid request length."})
            return
        if length < 1 or length > MAX_BODY:
            self.send_json(413, {"error": "Request is empty or too large."})
            return
        try:
            state = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Request body must be valid JSON."})
            return
        if not isinstance(state, dict):
            self.send_json(400, {"error": "Request body must be a JSON object."})
            return
        error = validate_state(state)
        if error:
            self.send_json(400, {"error": error})
            return
        try:
            encoded = json.dumps(state, ensure_ascii=False, indent=2)
            with LOCK:
                temporary = DATA_FILE.with_suffix(".tmp")
                temporary.write_text(encoded, encoding="utf-8")
                temporary.replace(DATA_FILE)
        except OSError:
            self.send_json(500, {"error": "Could not save local bakery data."})
            return
        self.send_json(200, {"saved": True})


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), BakeryHandler)
    print(f"Cupcake Bakery is running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop. Demo data is saved in data.json.")
    webbrowser.open(f"http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Cupcake Bakery server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
