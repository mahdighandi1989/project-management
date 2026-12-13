# -*- coding: utf-8 -*-
"""(2026-12-13, owner decision) Scheduled oversight deep scans are OFF by default
and a scan killed by a restart is quarantined instead of auto-retried.

Why: the scheduled scan killed the whole backend on a ~76-minute cycle — scan
starts, ~14 min later the process goes silent, Render restarts it, the old
interrupted-scan recovery booked a retry ~1 h later, repeat (544 server_failed
events since February). Manual deep scans must keep working."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def test_auto_scan_is_off_by_default_and_env_reenables(monkeypatch):
    from app.services import oversight_deep_scan_service as ds

    monkeypatch.delenv("OVERSIGHT_AUTO_SCAN_ENABLED", raising=False)
    assert ds.auto_scan_enabled() is False
    for off in ("0", "false", "no", "off", ""):
        monkeypatch.setenv("OVERSIGHT_AUTO_SCAN_ENABLED", off)
        assert ds.auto_scan_enabled() is False, off
    for on in ("1", "true", "yes", "on", " TRUE "):
        monkeypatch.setenv("OVERSIGHT_AUTO_SCAN_ENABLED", on)
        assert ds.auto_scan_enabled() is True, on


def test_killed_scan_is_quarantined_without_one_hour_retry(tmp_path, monkeypatch):
    from app.services import oversight_deep_scan_service as ds

    monkeypatch.setattr(ds, "PROGRESS_DIR", tmp_path)
    (tmp_path / "w1.json").write_text(json.dumps(
        {"status": "phase3_x", "scan_id": "stuck-1", "interrupted_count": 6}))
    (tmp_path / "w2.json").write_text(json.dumps({"status": "completed"}))

    watched = SimpleNamespace(scan_interval_hours=168.0, last_scan_at=None, next_scan_at=None)
    saved = []
    fake_svc = SimpleNamespace(
        _find_watched=lambda wid: watched if wid == "w1" else None,
        _save_watched=lambda: saved.append(True),
    )
    monkeypatch.setattr(ds, "get_oversight_service", lambda: fake_svc)

    before = datetime.now(timezone.utc)
    assert ds.mark_interrupted_scans() == 1

    rec = json.loads((tmp_path / "w1.json").read_text())
    assert rec["status"] == "quarantined"
    assert rec["scan_id"] == "stuck-1"  # record kept, never deleted
    assert rec["interrupted_count"] == 7
    assert rec["quarantine_reason"] and rec["quarantined_at"]
    assert json.loads((tmp_path / "w2.json").read_text())["status"] == "completed"

    # No +1 h retry booking (that re-armed the death loop): normal cadence only.
    assert saved == [True]
    next_scan = datetime.fromisoformat(watched.next_scan_at)
    assert next_scan >= before + timedelta(hours=167)
    assert datetime.fromisoformat(watched.last_scan_at) >= before

    # Idempotent: a quarantined record is terminal, never re-marked.
    assert ds.mark_interrupted_scans() == 0


def test_scheduler_scan_section_is_gated_by_the_flag():
    src = (Path(__file__).resolve().parents[1]
           / "app/services/oversight_service.py").read_text(encoding="utf-8")
    tick = src[src.index("# ----- 1) Scan"):]
    tick = tick[:tick.index("# ----- 2)")]
    assert "_auto_scan_enabled() and w.scan_interval_hours" in tick
    # and the spawned scan itself refuses to run while the flag is off
    scheduled = src[src.index("async def _scheduled_scan"):]
    scheduled = scheduled[:scheduled.index("async def scheduler_tick")]
    assert "if not auto_scan_enabled():" in scheduled


def test_legacy_interrupted_record_is_quarantined_once(tmp_path, monkeypatch):
    from app.services import oversight_deep_scan_service as ds

    monkeypatch.setattr(ds, "PROGRESS_DIR", tmp_path)
    (tmp_path / "w1.json").write_text(json.dumps({"status": "interrupted", "scan_id": "stuck-1"}))
    monkeypatch.setattr(ds, "get_oversight_service",
                        lambda: SimpleNamespace(_find_watched=lambda wid: None,
                                                _save_watched=lambda: None))
    assert ds.mark_interrupted_scans() == 1
    rec = json.loads((tmp_path / "w1.json").read_text())
    assert rec["status"] == "quarantined" and rec["interrupted_count"] == 1
    assert ds.mark_interrupted_scans() == 0  # once only
