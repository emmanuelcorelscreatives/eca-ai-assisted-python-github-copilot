"""Minimal stdlib HTTP web UI for TeamLunch menu browsing and group-discount previews."""
from __future__ import annotations

import html
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from teamlunch.group_discounts import TIER_DISCOUNT_PCT, TIER_THRESHOLD_CENTS, compute_line_discount_cents
from teamlunch.menu import SAMPLE_MENU, get_item_by_id


def format_cents(cents: int) -> str:
    return f"${cents / 100:.2f}"


def render_page(selected_id: str = "jollof", qty: int = 1, diet: str = "") -> str:
    diet_clean = diet.strip().lower()
    items = [
        it for it in SAMPLE_MENU
        if not diet_clean or any(t.lower() == diet_clean for t in it.dietary_tags)
    ]
    chosen = get_item_by_id(selected_id) or SAMPLE_MENU[0]
    qty_safe = max(1, min(qty, 50))
    subtotal_cents = chosen.price_cents * qty_safe
    discount_cents = compute_line_discount_cents(subtotal_cents, subtotal_cents) if chosen.available else 0
    total_cents = subtotal_cents - discount_cents

    rows = []
    for it in items:
        tags = ", ".join(it.dietary_tags) if it.dietary_tags else "standard"
        status = "Available" if it.available else "Sold Out"
        badge_cls = "badge-ok" if it.available else "badge-soldout"
        rows.append(
            f"<tr data-item-id='{html.escape(it.id)}'>"
            f"<td><strong>{html.escape(it.name)}</strong></td>"
            f"<td>{html.escape(tags)}</td>"
            f"<td>{format_cents(it.price_cents)}</td>"
            f"<td><span class='{badge_cls}'>{status}</span></td>"
            f"</tr>"
        )

    options = []
    for it in SAMPLE_MENU:
        sel = " selected" if it.id == chosen.id else ""
        dis = " disabled" if not it.available else ""
        label = f"{it.name} ({format_cents(it.price_cents)})" + ("" if it.available else " — Sold Out")
        options.append(f"<option value='{html.escape(it.id)}'{sel}{dis}>{html.escape(label)}</option>")

    discount_note = (
        f"{TIER_DISCOUNT_PCT}% group discount applied (-{format_cents(discount_cents)})"
        if discount_cents > 0
        else f"Orders of {format_cents(TIER_THRESHOLD_CENTS)}+ unlock {TIER_DISCOUNT_PCT}% off"
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>TeamLunch — Live Menu & Group Order Calculator</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #e2e8f0; margin: 0; padding: 32px; }}
  .wrap {{ max-width: 880px; margin: 0 auto; }}
  h1 {{ margin: 0 0 6px; color: #f8fafc; }}
  .sub {{ color: #94a3b8; margin: 0 0 24px; }}
  .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 20px; margin-bottom: 20px; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid #334155; }}
  th {{ color: #94a3b8; font-size: 13px; text-transform: uppercase; letter-spacing: 0.04em; }}
  .badge-ok {{ background: #064e3b; color: #6ee7b7; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  .badge-soldout {{ background: #7f1d1d; color: #fca5a5; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  form {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; }}
  label {{ display: flex; flex-direction: column; gap: 6px; font-size: 13px; color: #cbd5e1; }}
  select, input, button {{ padding: 9px 12px; border-radius: 8px; border: 1px solid #475569; background: #0f172a; color: #f8fafc; font-size: 14px; }}
  button {{ background: #2563eb; border-color: #2563eb; font-weight: 600; cursor: pointer; }}
  .summary {{ margin-top: 16px; padding: 14px 16px; background: #0f172a; border-radius: 8px; border-left: 4px solid #38bdf8; }}
  .total {{ font-size: 20px; font-weight: 700; color: #38bdf8; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>TeamLunch Menu &amp; Group Order Calculator</h1>
  <p class="sub">All prices stored internally in integer cents &bull; Tiered 10% discount on orders of $50.00+</p>

  <div class="card">
    <h2>Today's Menu</h2>
    <table>
      <thead><tr><th>Item</th><th>Dietary</th><th>Price</th><th>Status</th></tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table>
  </div>

  <div class="card">
    <h2>Calculate Group Order</h2>
    <form method="GET" action="/">
      <label>Menu Item
        <select name="item" id="item-select">{"".join(options)}</select>
      </label>
      <label>Quantity
        <input type="number" name="qty" id="qty-input" min="1" max="50" value="{qty_safe}" />
      </label>
      <button type="submit" id="calc-btn">Calculate Total</button>
    </form>
    <div class="summary" id="order-summary">
      <div>Selected: <strong>{html.escape(chosen.name)}</strong> &times; {qty_safe}</div>
      <div>Subtotal: <strong>{format_cents(subtotal_cents)}</strong> &bull; {html.escape(discount_note)}</div>
      <div class="total" id="final-total">Total: {format_cents(total_cents)}</div>
    </div>
  </div>
</div>
</body>
</html>
"""


class TeamLunchHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        if parsed.path == "/health":
            body = json.dumps({"status": "ok", "items": len(SAMPLE_MENU)}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        item_id = params.get("item", ["jollof"])[0]
        try:
            qty = int(params.get("qty", ["1"])[0])
        except ValueError:
            qty = 1
        diet = params.get("diet", [""])[0]
        body = render_page(selected_id=item_id, qty=qty, diet=diet).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        return


def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:
    server = HTTPServer((host, port), TeamLunchHandler)
    print(f"TeamLunch Web UI listening on http://{host}:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    run_server(port=int(os.environ.get("TEAMLUNCH_PORT", "8765")))
