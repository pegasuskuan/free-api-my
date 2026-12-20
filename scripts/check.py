#!/usr/bin/env python3
"""Daily availability check for free API providers.

Pings each provider's health_url (no API key). Any HTTP response below 500
counts as reachable (401/403 without a key still proves the endpoint is up).
Writes data/status.json and appends one line per provider to
data/history.jsonl for uptime-rate calculation.
"""
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT = 15


def ping(url):
    start = time.monotonic()
    req = urllib.request.Request(url, headers={"User-Agent": "free-api-my-checker/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            code = resp.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as e:  # DNS, TLS, timeout, connection refused
        return {"ok": False, "http": None, "latency_ms": None, "error": type(e).__name__}
    latency = round((time.monotonic() - start) * 1000)
    return {"ok": code < 500, "http": code, "latency_ms": latency, "error": None}


def main():
    data = json.loads((ROOT / "data/providers.json").read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    results = {}
    for p in data["providers"]:
        url = p.get("health_url")
        if not url:
            results[p["id"]] = {"ok": None, "http": None, "latency_ms": None, "error": "no-health-url"}
        else:
            results[p["id"]] = ping(url)
        print(p["id"], results[p["id"]])
    status = {"checked_at": now, "results": results}
    (ROOT / "data/status.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with open(ROOT / "data/history.jsonl", "a", encoding="utf-8") as f:
        for pid, r in results.items():
            f.write(json.dumps({"at": now, "id": pid, **r}, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
