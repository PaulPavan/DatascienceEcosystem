"""Read schedule.xlsx and return the row for the next upcoming Friday."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = [
    "date",
    "type",
    "speaker_name",
    "speaker_kind",
    "speaker_photo",
    "venue_name",
    "address",
]
VALID_TYPE = {"central", "home"}
VALID_KIND = {"regular", "guest"}


@dataclass
class ScheduleEntry:
    date: date
    type: str
    speaker_name: str
    speaker_kind: str
    speaker_photo: str | None
    venue_name: str
    address: str
    notes: str = ""

    @property
    def layout_key(self) -> str:
        return f"{self.type}_{self.speaker_kind}"


def _next_friday(today: date) -> date:
    days_ahead = (4 - today.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    return today + timedelta(days=days_ahead)


def _coerce_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return pd.to_datetime(value).date()


def _clean(value) -> str:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    return str(value).strip()


def load_schedule(path: Path) -> list[ScheduleEntry]:
    df = pd.read_excel(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"schedule.xlsx is missing required columns: {missing}")

    entries: list[ScheduleEntry] = []
    for _, row in df.iterrows():
        type_ = _clean(row["type"]).lower()
        kind = _clean(row["speaker_kind"]).lower()
        if type_ not in VALID_TYPE:
            raise ValueError(f"Row {row['date']}: type must be one of {VALID_TYPE}, got {type_!r}")
        if kind not in VALID_KIND:
            raise ValueError(f"Row {row['date']}: speaker_kind must be one of {VALID_KIND}, got {kind!r}")
        entries.append(
            ScheduleEntry(
                date=_coerce_date(row["date"]),
                type=type_,
                speaker_name=_clean(row["speaker_name"]),
                speaker_kind=kind,
                speaker_photo=_clean(row["speaker_photo"]) or None,
                venue_name=_clean(row["venue_name"]),
                address=_clean(row["address"]),
                notes=_clean(row.get("notes", "")),
            )
        )
    return entries


def pick_entry(entries: list[ScheduleEntry], target: date) -> ScheduleEntry:
    for e in entries:
        if e.date == target:
            return e
    raise LookupError(
        f"No row in schedule.xlsx for {target.isoformat()}. "
        "Add it to data/schedule.xlsx and re-run."
    )


def next_friday_entry(entries: list[ScheduleEntry], today: date | None = None) -> ScheduleEntry:
    today = today or date.today()
    return pick_entry(entries, _next_friday(today))
