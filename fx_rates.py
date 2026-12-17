"""
Fetch current USD FX conversion rates via ExchangeRate-API using EXCHANGE_API_KEY
from .env (gitignored) without ever printing or exposing the key.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

import pandas as pd


def load_api_key(env_path: Path) -> str:
    key = os.environ.get("EXCHANGE_API_KEY", "").strip()
    if key:
        return key
    if not env_path.exists():
        raise FileNotFoundError(f"Missing {env_path}")
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        if k.strip() == "EXCHANGE_API_KEY":
            return v.strip().strip('"').strip("'")
    raise KeyError("EXCHANGE_API_KEY not found in .env")


def fetch_usd_rates(api_key: str) -> dict:
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/USD"
    req = urllib.request.Request(url, headers={"User-Agent": "qss-algo/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"ExchangeRate-API HTTP {exc.code}: {body}") from None
    except urllib.error.URLError as exc:
        raise RuntimeError(f"ExchangeRate-API network error: {exc.reason}") from None

    if data.get("result") != "success":
        raise RuntimeError(f"ExchangeRate-API error: {data.get('error-type', data)}")
    return data


def main() -> None:
    root = Path(__file__).resolve().parent
    api_key = load_api_key(root / ".env")
    data = fetch_usd_rates(api_key)
    rates = data["conversion_rates"]

    print(f"Status: {data['result']} | Base: {data['base_code']} | Currencies: {len(rates)}")
    print(f"Last update (UTC): {data.get('time_last_update_utc')}")
    print(f"Next update (UTC): {data.get('time_next_update_utc')}")

    eur_per_usd = float(rates["EUR"])
    gbp_per_usd = float(rates["GBP"])
    usdjpy = float(rates["JPY"])
    eurusd = 1.0 / eur_per_usd
    gbpusd = 1.0 / gbp_per_usd

    print("\n--- Live FX Rates ---")
    print(f"EURUSD : {eurusd:.5f}  (1 USD = {eur_per_usd:.5f} EUR)")
    print(f"GBPUSD : {gbpusd:.5f}  (1 USD = {gbp_per_usd:.5f} GBP)")
    print(f"USDJPY : {usdjpy:.3f}")
    for code in ["CHF", "CAD", "AUD", "NZD", "XAU", "XAG"]:
        if code in rates:
            print(f"USD/{code}: {rates[code]}")

    print("\n--- $10,000 Account (0.5% = $50 Risk) FX Sizing Helpers ---")
    print(f"DAX (EUR-quoted): $50.00 risk = {50.0 * eur_per_usd:.2f} EUR max loss")
    print(f"USDJPY ($50 risk, 0.123 JPY stop): ~{50.0 * usdjpy / 0.123:,.0f} units")
    print(f"GBPUSD ($50 risk, 0.00073 GBPUSD stop): ~{50.0 / 0.00073:,.0f} units")

    # Compare against latest local Dukascopy CSV closes if present
    checks = [
        ("USDJPY", root / "data" / "usdjpy-m5-bid-2024-01-01-2026-12-14.csv", usdjpy),
        ("GBPUSD", root / "data" / "gbpusd-m5-bid-2024-01-01-2026-12-14.csv", gbpusd),
    ]
    print("\n--- Cross-Check vs Latest Local Dukascopy 5m Close (2026-12-14) ---")
    for name, csv_path, live_px in checks:
        if csv_path.exists():
            last_row = pd.read_csv(csv_path).iloc[-1]
            ts = pd.to_datetime(last_row["timestamp"], unit="ms", utc=True)
            print(f"{name}: Dukascopy close {last_row['close']:.5f} ({ts:%Y-%m-%d %H:%M UTC}) vs Live API {live_px:.5f}")


if __name__ == "__main__":
    main()
