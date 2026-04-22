from datetime import date
from pathlib import Path

from PIL import Image

from src import config
from src.render import render
from src.schedule import ScheduleEntry


def _fake_template(path: Path, size=(1080, 1350)) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, (20, 40, 80)).save(path)


def _fake_photo(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (600, 600), (180, 180, 180)).save(path, format="JPEG")


def test_render_regular(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TEMPLATES_DIR", tmp_path / "templates")
    monkeypatch.setattr(config, "SPEAKERS_DIR", tmp_path / "speakers")
    _fake_template(config.TEMPLATES_DIR / "central_regular.png")

    entry = ScheduleEntry(
        date=date(2026, 4, 24),
        type="central",
        speaker_name="Pr. John",
        speaker_kind="regular",
        speaker_photo=None,
        venue_name="Main Hall",
        address="12 Church St, City",
    )
    out = tmp_path / "out.png"
    render(entry, out)
    assert out.exists()
    with Image.open(out) as img:
        assert img.size == config.CANVAS_SIZE


def test_render_guest_requires_photo(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TEMPLATES_DIR", tmp_path / "templates")
    monkeypatch.setattr(config, "SPEAKERS_DIR", tmp_path / "speakers")
    _fake_template(config.TEMPLATES_DIR / "home_guest.png")
    _fake_photo(config.SPEAKERS_DIR / "ravi.jpg")

    entry = ScheduleEntry(
        date=date(2026, 5, 1),
        type="home",
        speaker_name="Bro. Ravi",
        speaker_kind="guest",
        speaker_photo="ravi.jpg",
        venue_name="Kumar Family",
        address="22 Park Rd",
    )
    out = tmp_path / "guest.png"
    render(entry, out)
    assert out.exists()
