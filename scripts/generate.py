#!/usr/bin/env python3
"""Render README.md, STATUS.md and FREE-TIER-CHANGELOG.md from data/.

README/STATUS are fully generated — never hand-edit them; edit
data/providers.json instead. The changelog is append-only: each run diffs
providers.json against data/snapshot.json and appends change events.
"""
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MY = {"yes": "✅ 可註冊", "no": "⛔ 馬來西亞卡關", "unknown": "❓ 未驗證"}


def load(name, default):
    p = ROOT / "data" / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def uptime():
    """Return {provider_id: (ok_count, checked_count)} from history.jsonl."""
    counts = defaultdict(lambda: [0, 0])
    hist = ROOT / "data/history.jsonl"
    if hist.exists():
        for line in hist.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r["ok"] is None:
                continue
            counts[r["id"]][1] += 1
            counts[r["id"]][0] += 1 if r["ok"] else 0
    return counts


def dot(result):
    if not result or result["ok"] is None:
        return "⚪ 未檢查"
    return "🟢 在線" if result["ok"] else "🔴 離線"


def render_readme(data, status):
    rows = []
    for p in data["providers"]:
        r = status.get("results", {}).get(p["id"])
        models = ", ".join(p["models"]) or "—"
        rows.append(
            f"| **{p['name']}** | {dot(r)} | {MY[p['malaysia_signup']]} | "
            f"{'要綁卡' if p['card_required'] else '免綁卡'} | {p['free_limits']} | {models} |"
        )
    return f"""# Free API MY — 馬來西亞能用的免費 AI API 目錄

免費 API 來來去去：模型下架、免費層開始要綁卡、試用悄悄結束。這個 repo 每天自動檢查每家還活著嗎，並特別標出**馬來西亞能不能註冊**（+86 實名那種直接標 ⛔）。

最後檢查：{status.get('checked_at', '尚未檢查')}（UTC）· 存活看板見 [STATUS.md](STATUS.md) · 變更日誌見 [FREE-TIER-CHANGELOG.md](FREE-TIER-CHANGELOG.md)

| Provider | 狀態 | 馬來西亞註冊 | 綁卡 | 免費額度 | 免費模型 |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

## 怎麼維護

- 資料在 `data/providers.json`，README/STATUS 由 `scripts/generate.py` 產生，不要手改
- `scripts/check.py` 每天 ping 每家 endpoint（免 key，401/403 也算在線）
- GitHub Actions 每天自動跑檢查＋產生＋commit
- 發現哪家變了（下架、要綁卡、額度縮水），開 issue 回報

靈感來自 [nejib1/Free-LLM](https://github.com/nejib1/Free-LLM)，差異化在馬來西亞註冊可行性與實測標記。
"""


def render_status(data, status, rates):
    rows = []
    for p in data["providers"]:
        r = status.get("results", {}).get(p["id"], {})
        ok, total = rates.get(p["id"], [0, 0])
        rate = f"{ok / total:.0%}（{ok}/{total}）" if total else "—"
        latency = f"{r['latency_ms']} ms" if r.get("latency_ms") is not None else "—"
        rows.append(f"| {p['name']} | {dot(r)} | {r.get('http') or '—'} | {latency} | {rate} |")
    return f"""# 存活看板

最後檢查：{status.get('checked_at', '尚未檢查')}（UTC）。檢查方式：免 key ping endpoint，HTTP < 500 算在線。

| Provider | 狀態 | HTTP | 延遲 | 累計在線率 |
| --- | --- | --- | --- | --- |
{chr(10).join(rows)}
"""


def changelog_events(old, new):
    events = []
    old_by = {p["id"]: p for p in old.get("providers", [])}
    new_by = {p["id"]: p for p in new["providers"]}
    for pid, p in new_by.items():
        if pid not in old_by:
            events.append(f"🆕 **{p['name']}** — 新增 provider")
        elif old_by[pid] != p:
            changed = [k for k in p if old_by[pid].get(k) != p.get(k)]
            events.append(f"✏️ **{p['name']}** — 欄位變更：{', '.join(changed)}")
    for pid, p in old_by.items():
        if pid not in new_by:
            events.append(f"⛔ **{p['name']}** — 移除 provider")
    return events


def main():
    data = load("providers.json", {"providers": []})
    status = load("status.json", {})
    snapshot = load("snapshot.json", {"providers": []})
    (ROOT / "README.md").write_text(render_readme(data, status), encoding="utf-8")
    (ROOT / "STATUS.md").write_text(render_status(data, status, uptime()), encoding="utf-8")
    events = changelog_events(snapshot, data)
    log = ROOT / "FREE-TIER-CHANGELOG.md"
    if not log.exists():
        log.write_text("# 免費層變更日誌\n\n哪家新增、哪家下架、哪家開始要綁卡，每天自動記錄。\n", encoding="utf-8")
    if events:
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        with open(log, "a", encoding="utf-8") as f:
            f.write(f"\n## {today}\n\n" + "\n".join(f"- {e}" for e in events) + "\n")
    (ROOT / "data/snapshot.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"generated README.md, STATUS.md; {len(events)} changelog event(s)")


if __name__ == "__main__":
    main()
