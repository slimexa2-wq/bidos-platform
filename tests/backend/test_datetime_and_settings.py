"""Contract test locking BidOS FastAPI routes and datetime/settings SSOT."""

from __future__ import annotations

from datetime import datetime, timezone

from app.core.config import settings
from app.main import app
from app.utils.datetime_utils import as_aware


def test_as_aware_normalizes_naive_and_iso_strings() -> None:
    naive = datetime(2026, 11, 28, 12, 0, 0)
    aware = as_aware(naive)
    assert aware is not None
    assert aware.tzinfo == timezone.utc

    iso = as_aware("2026-11-28T12:00:00Z")
    assert iso == datetime(2026, 11, 28, 12, 0, 0, tzinfo=timezone.utc)
    assert as_aware("") is None
    assert as_aware(None) is None


def test_settings_exposes_centralized_bidos_flags() -> None:
    assert isinstance(settings.auto_scan, bool)
    assert isinstance(settings.enable_auto_sync, bool)
    assert isinstance(settings.profile_library, str)


def test_fastapi_core_route_contract_preserved() -> None:
    route_paths = {getattr(r, "path", None) for r in app.routes}
    for expected in (
        "/health",
        "/api/ai/status",
        "/api/dashboard",
        "/api/opportunities",
        "/api/documents/decision-brief",
    ):
        assert expected in route_paths, f"Missing core route: {expected}"
