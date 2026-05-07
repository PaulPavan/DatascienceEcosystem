"""Read schedule.xlsx and return the row for the next upcoming Friday."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = ["date", "type", "theme", "time", "address"]
OPTIONAL_COLUMNS = ["speaker_name", "host_name", "venue_name", "footer_text", "verse_index", "notes"]
VALID_TYPE = {"central", "home"}


@dataclass
class ScheduleEntry:
    date: date
    type: str
    theme: str
    time: str
    address: str
    speaker_name: str = ""
    host_name: str = ""
    venue_name: str = ""
    footer_text: str = ""
    verse_index: int | None = None
    notes: str = ""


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


def _coerce_optional_int(value) -> int | None:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    s = str(value).strip()
    if not s:
        return None
    return int(float(s))


def load_schedule(path: Path) -> list[ScheduleEntry]:
    df = pd.read_excel(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"schedule.xlsx is missing required columns: {missing}")

    entries: list[ScheduleEntry] = []
    for _, row in df.iterrows():
        type_ = _clean(row["type"]).lower()
        if type_ not in VALID_TYPE:
            raise ValueError(f"Row {row['date']}: type must be one of {VALID_TYPE}, got {type_!r}")
        entries.append(
            ScheduleEntry(
                date=_coerce_date(row["date"]),
                type=type_,
                theme=_clean(row["theme"]).lower() or "default",
                time=_clean(row["time"]),
                address=_clean(row["address"]),
                speaker_name=_clean(row.get("speaker_name", "")),
                host_name=_clean(row.get("host_name", "")),
                venue_name=_clean(row.get("venue_name", "")),
                footer_text=_clean(row.get("footer_text", "")),
                verse_index=_coerce_optional_int(row.get("verse_index")),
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
