#!/usr/bin/env python3
"""Count production restarts/crashes from Render's own event log — read-only.

Why (run 16, 2026-12-15): the backend sat in a ~76-minute crash loop
(`server_failed` — health check timed out — then Render restarted it) from
February until the owner's fix on 2026-12-13: 544 failures. Fifteen supervisor
rounds checked `/health` once per run, always landed between two crashes, and
reported «healthy». A single snapshot cannot see a loop; the event history can.

Usage:
    python3 scripts/supervisor/restarts.py [--days 7] [--service backend|frontend]

Prints JSON: failures in the window, the last failure, the median gap between
failures (a steady gap = a loop, not bad luck), and the live deploy.
Exit codes: 0 = no `server_failed` since the last deploy in the window (older ones are still
reported — a fix that a deploy brought must be confirmed by the gap that follows it); 4 = failures
after the last deploy (or with no deploy in the window) — a finding;
3 = could not look (Render API unreachable) — never «looked and found nothing»;
5 = the service is suspended (not serving at all) — report who/when; never resume it yourself.

Why exit 5 (run 17, 2026-12-18): the owner suspended the frontend on 2026-12-17 and the
site answered 503 «Service Suspended», yet this script said `ok` for it: a suspended
service has no `server_failed` events, so «no crashes» looked like «healthy».
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from client import BACKEND_SERVICE_ID, FRONTEND_SERVICE_ID, SupervisorError, _render_get  # noqa: E402


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def events_since(service_id: str, since: datetime, max_pages: int = 30) -> list[dict]:
    out: list[dict] = []
    cursor = None
    for _ in range(max_pages):
        q = {"limit": "100"}
        if cursor:
            q["cursor"] = cursor
        page = _render_get(f"/services/{service_id}/events?{urllib.parse.urlencode(q)}") or []
        if not page:
            break
        for row in page:
            ev = row.get("event", row)
            out.append(ev)
        cursor = page[-1].get("cursor")
        oldest = page[-1].get("event", page[-1]).get("timestamp")
        if not cursor or (oldest and _ts(oldest) < since):
            break
    return [e for e in out if e.get("timestamp") and _ts(e["timestamp"]) >= since]


def summarize(events: list[dict], days: float) -> dict:
    fails = sorted(_ts(e["timestamp"]) for e in events if e.get("type") == "server_failed")
    gaps = [(b - a).total_seconds() / 60 for a, b in zip(fails, fails[1:])]
    reasons: dict[str, int] = {}
    for e in events:
        if e.get("type") == "server_failed":
            r = ((e.get("details") or {}).get("reason") or {})
            key = r.get("unhealthy") or ("evicted" if r.get("evicted") else "other")
            reasons[key] = reasons.get(key, 0) + 1
    deploys = [e for e in events if e.get("type") == "deploy_ended"]
    last_dep = max((_ts(e["timestamp"]) for e in deploys), default=None)
    after = [f for f in fails if last_dep is None or f > last_dep]
    return {
        "window_days": days,
        "events_seen": len(events),
        "server_failed": len(fails),
        "last_failure": fails[-1].isoformat() if fails else None,
        "median_gap_minutes": round(statistics.median(gaps), 1) if gaps else None,
        "reasons": reasons,
        "server_failed_since_last_deploy": len(after),
        "deploys_ended": len(deploys),
        "last_deploy_ended": deploys[0].get("timestamp") if deploys else None,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=float, default=7.0)
    ap.add_argument("--service", choices=("backend", "frontend"), default="backend")
    a = ap.parse_args()
    sid = BACKEND_SERVICE_ID if a.service == "backend" else FRONTEND_SERVICE_ID
    since = datetime.now(timezone.utc) - timedelta(days=a.days)
    try:
        evs = events_since(sid, since)
    except SupervisorError as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 3
    s = summarize(evs, a.days)
    s.update(ok=True, service=a.service)
    s.update(suspension(sid, evs))
    print(json.dumps(s, ensure_ascii=False))
    if s.get("suspended"):
        return 5
    return 4 if s["server_failed_since_last_deploy"] else 0


def suspension(service_id: str, events: list[dict]) -> dict:
    """Is the service suspended right now, by whom and since when (read-only)."""
    try:
        svc = _render_get(f"/services/{service_id}") or {}
    except SupervisorError as e:
        return {"suspended": None, "suspension_error": str(e)}
    out = {"suspended": svc.get("suspended") == "suspended", "suspenders": svc.get("suspenders") or []}
    if out["suspended"]:
        hits = [e for e in events if e.get("type") == "service_suspended"]
        if not hits:
            # Run 19 (2026-12-25): a suspension older than --days fell out of the window and
            # «since» went null. Look further back (read-only) before saying «unknown».
            try:
                older = events_since(service_id, datetime.now(timezone.utc) - timedelta(days=365))
                hits = [e for e in older if e.get("type") == "service_suspended"]
            except SupervisorError:
                hits = []
        out["suspended_since"] = hits[0].get("timestamp") if hits else None  # newest first
    return out


if __name__ == "__main__":
    sys.exit(main())
