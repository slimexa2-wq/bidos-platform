"""Canonical datetime utilities for BidOS API."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def as_aware(value: Any) -> datetime | None:
    """Normalize a datetime or ISO-8601 string to timezone-aware UTC datetime."""
    if value is None:
        return None
    if isinstance(value, datetime):
        dt = value
    elif isinstance(value, str):
        raw = value.strip()
        if not raw:
            return None
        try:
            dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        except ValueError:
            return None
    else:
        return None
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)
