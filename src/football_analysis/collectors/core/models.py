"""Data models for structured scraping and Excel export reports."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any, Literal

CollectorStatus = Literal[
    "OK",
    "BLOCKED_ANTI_BOT",
    "MAINTENANCE_UPSTREAM",
    "PAYWALL_METADATA_ONLY",
    "LOCAL_IMPORT",
    "NOT_FOUND",
]

CollectionMode = Literal["LIVE", "LOCAL_FILE"]


def utc_now_iso() -> str:
    """Return current UTC timestamp formatted in ISO-8601."""
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass(slots=True)
class SheetSpec:
    """Definition of a single worksheet to write in an Excel workbook."""

    name: str
    columns: list[str]
    rows: list[list[Any]] = field(default_factory=list)
    notes: str | None = None


@dataclass(slots=True)
class WorkbookReport:
    """Full structured output produced by a collector helper."""

    source: str
    query: str
    entity_type: str
    status: CollectorStatus
    fetched_at_utc: str
    provenance_url: str | None
    collection_mode: CollectionMode
    sheets: list[SheetSpec] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
