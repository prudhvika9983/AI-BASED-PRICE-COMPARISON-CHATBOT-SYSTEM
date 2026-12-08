"""
scheduler.py
============
Run this file separately from app.py.
It sends a Telegram price alert every 5 minutes automatically.

Usage:
    python scheduler.py

Keep this running in a separate terminal while app.py is also running.
"""

import time
import re
import requests
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import scrapers
except ImportError:
    print("ERROR: scrapers.py not found. Make sure scheduler.py is in the same folder as scrapers.py")
    sys.exit(1)

# ─────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8688460692:AAFNH-exFQjug3LAgmSrr9SKiuN-QFJ1J4w")
TELEGRAM_CHAT_ID   = os.environ.get("TELEGRAM_CHAT_ID",   "1849213687")

PRODUCTS_TO_TRACK = [
    "iPhone",
    "Samsung",
    "Laptop",
    "Television",
    "Air Conditioner"
]

INTERVAL_SECONDS = 5 * 60   # 5 minutes


def send_telegram(message: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        r = requests.post(url, json=payload, timeout=5)
        if r.status_code == 200:
            print(f"  ✅ Telegram sent!")
        else:
            print(f"  ❌ Telegram error: {r.text}")
    except Exception as e:
        print(f"  ❌ Telegram exception: {e}")


def send_price_report():
    from datetime import datetime
    now = datetime.now().strftime("%d %b %Y, %I:%M %p")

    print(f"\n[{now}] Fetching prices and sending Telegram report...")

    lines = [
        f"🤖 <b>PriceIntel — Live Price Report</b>",
        f"🕐 <i>{now}</i>",
        f"━━━━━━━━━━━━━━━━━━━━"
    ]

    for product in PRODUCTS_TO_TRACK:
        results = [
            scrapers.get_flipkart_price(product),
            scrapers.get_amazon_price(product),
            scrapers.get_croma_price(product)
        ]

        prices = []
        for r in results:
            try:
                val = int(re.sub(r'[^\d]', '', str(r.get('price', '0'))))
                if val > 0:
                    prices.append((val, r.get('site', '?')))
            except:
                continue

        if not prices:
            continue

        cheapest_val, cheapest_site = min(prices, key=lambda x: x[0])

        lines.append(f"\n📦 <b>{product}</b>")
        for r in results:
            site = r.get('site', '?')
            price = r.get('price', '?')
            star = " 🏆" if site == cheapest_site else ""
            lines.append(f"  • {site}: <b>{price}</b>{star}")

        lines.append(f"  ✅ Best: {cheapest_site} @ ₹{cheapest_val:,}")

    lines.append(f"\n━━━━━━━━━━━━━━━━━━━━")
    lines.append(f"🔔 Next update in 5 minutes")

    message = "\n".join(lines)
    send_telegram(message)


if __name__ == "__main__":
    print("=" * 50)
    print("  PriceIntel Telegram Scheduler")
    print("  Sending price alerts every 5 minutes")
    print("=" * 50)

    send_price_report()

    while True:
        print(f"\nWaiting {INTERVAL_SECONDS // 60} minutes for next update...")
        time.sleep(INTERVAL_SECONDS)
        send_price_report()