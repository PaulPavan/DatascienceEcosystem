from datetime import date
from pathlib import Path

from openpyxl import Workbook

from src.schedule import load_schedule, next_friday_entry, pick_entry


HEADER = [
    "date", "type", "theme", "time", "speaker_name", "host_name",
    "venue_name", "address", "footer_text", "verse_index", "notes",
]


def _write_xlsx(path: Path, rows: list[tuple]) -> None:
    wb = Workbook()
    ws = wb.active
    ws.append(HEADER)
    for r in rows:
        ws.append(r)
    wb.save(path)


def test_next_friday_picks_upcoming_row(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [
            (date(2026, 4, 24), "central", "autumn", "6:45 PM", "Pr. Maniram", "",
             "Bethel of Brandon", "2106 Lithia Pinecrest Rd", "Potluck Follows", "", ""),
            (date(2026, 5, 1),  "home",    "default", "6:45 PM", "", "Kumar Family",
             "", "22 Park Rd", "Potluck Follows", "", ""),
        ],
    )
    entries = load_schedule(xlsx)
    entry = next_friday_entry(entries, today=date(2026, 4, 22))
    assert entry.date == date(2026, 4, 24)
    assert entry.theme == "autumn"
    assert entry.type == "central"


def test_home_entry_keeps_host(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [(date(2026, 5, 1), "home", "default", "6:45 PM", "", "Vishal and Prathyusha's Home",
          "", "11614 Winterset Cove Dr, Riverview", "Potluck Follows", "", "")],
    )
    entries = load_schedule(xlsx)
    entry = pick_entry(entries, date(2026, 5, 1))
    assert entry.type == "home"
    assert entry.host_name == "Vishal and Prathyusha's Home"
    assert entry.speaker_name == ""


def test_missing_row_raises(tmp_path):
    xlsx = tmp_path / "schedule.xlsx"
    _write_xlsx(
        xlsx,
        [(date(2026, 4, 24), "central", "default", "6:45 PM", "Pr. Maniram", "",
          "Bethel of Brandon", "2106 Lithia Pinecrest Rd", "Potluck Follows", "", "")],
    )
    entries = load_schedule(xlsx)
    try:
        pick_entry(entries, date(2030, 1, 3))
    except LookupError:
        return
    raise AssertionError("expected LookupError for missing date")
