from datetime import date
from pathlib import Path

from openpyxl import Workbook

from src.schedule import load_schedule, next_friday_entry, pick_entry


def _write_xlsx(path: Path, rows: list[tuple]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.append(
        [
            "date",
            "type",
            "speaker_name",
            "speaker_kind",
            "speaker_photo",
            "venue_name",
            "address",
            "notes",
        ]
    )
    for r in rows:
        ws.append(r)
    wb.save(path)


def test_next_friday_picks_upcoming_row(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [
            (date(2026, 4, 24), "central", "Pr. John", "regular", "", "Main Hall", "12 Church St", ""),
            (date(2026, 5, 1), "home", "Bro. Ravi", "guest", "ravi.jpg", "Kumar Family", "22 Park Rd", ""),
        ],
    )
    entries = load_schedule(xlsx)
    # Wednesday before Fri Apr 24 2026
    entry = next_friday_entry(entries, today=date(2026, 4, 22))
    assert entry.date == date(2026, 4, 24)
    assert entry.layout_key == "central_regular"


def test_guest_entry_has_photo(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [
            (date(2026, 5, 1), "home", "Bro. Ravi", "guest", "ravi.jpg", "Kumar Family", "22 Park Rd", ""),
        ],
    )
    entries = load_schedule(xlsx)
    entry = pick_entry(entries, date(2026, 5, 1))
    assert entry.layout_key == "home_guest"
    assert entry.speaker_photo == "ravi.jpg"


def test_missing_row_raises(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [(date(2026, 4, 24), "central", "Pr. John", "regular", "", "Main Hall", "12 Church St", "")],
    )
    entries = load_schedule(xlsx)
    try:
        pick_entry(entries, date(2030, 1, 3))
    except LookupError:
        return
    raise AssertionError("expected LookupError for missing date")
