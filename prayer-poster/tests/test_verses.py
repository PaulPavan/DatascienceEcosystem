import json
from datetime import date

from src.verses import load_verses, pick_verse


def _write(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")


def test_pick_rotates_weekly(tmp_path):
    f = tmp_path / "v.json"
    _write(f, [
        {"verse": "A", "reference": "1:1"},
        {"verse": "B", "reference": "2:2"},
        {"verse": "C", "reference": "3:3"},
    ])
    verses = load_verses(f)
    a = pick_verse(verses, date(2026, 4, 24))
    b = pick_verse(verses, date(2026, 5, 1))
    assert a is not None and b is not None
    assert a.text != b.text  # 7 days apart -> different bucket


def test_override_index(tmp_path):
    f = tmp_path / "v.json"
    _write(f, [
        {"verse": "A", "reference": "1:1"},
        {"verse": "B", "reference": "2:2"},
    ])
    verses = load_verses(f)
    v = pick_verse(verses, date(2026, 4, 24), override_index=1)
    assert v is not None and v.text == "B"


def test_missing_file_returns_none(tmp_path):
    verses = load_verses(tmp_path / "missing.json")
    assert pick_verse(verses, date(2026, 4, 24)) is None
