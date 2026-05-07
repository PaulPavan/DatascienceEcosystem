from datetime import date
from pathlib import Path

from PIL import Image

from src import config
from src.render import render
from src.schedule import ScheduleEntry


def _fake_template(path: Path, size=(1080, 1350)) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, (20, 40, 80)).save(path)


def test_render_central(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TEMPLATES_DIR", tmp_path / "templates")
    monkeypatch.setattr(config, "VERSES_FILE", tmp_path / "verses.json")
    _fake_template(config.TEMPLATES_DIR / "default.png")

    entry = ScheduleEntry(
        date=date(2026, 4, 24),
        type="central",
        theme="default",
        time="6:45 PM",
        address="2106 Lithia Pinecrest Rd, Valrico FL",
        speaker_name="Pr. Maniram",
        venue_name="Bethel of Brandon",
        footer_text="Potluck Follows",
    )
    out = tmp_path / "out.png"
    render(entry, out)
    assert out.exists()
    with Image.open(out) as img:
        assert img.size == config.CANVAS_SIZE


def test_render_home_without_speaker(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TEMPLATES_DIR", tmp_path / "templates")
    monkeypatch.setattr(config, "VERSES_FILE", tmp_path / "verses.json")
    _fake_template(config.TEMPLATES_DIR / "default.png")

    entry = ScheduleEntry(
        date=date(2026, 5, 1),
        type="home",
        theme="default",
        time="6:45 PM",
        address="11614 Winterset Cove Dr, Riverview",
        host_name="Vishal and Prathyusha's Home",
        footer_text="Potluck Follows",
    )
    out = tmp_path / "home.png"
    render(entry, out)
    assert out.exists()


def test_render_unknown_theme_raises(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "TEMPLATES_DIR", tmp_path / "templates")
    monkeypatch.setattr(config, "VERSES_FILE", tmp_path / "verses.json")

    entry = ScheduleEntry(
        date=date(2026, 4, 24),
        type="central",
        theme="nonexistent",
        time="6:45 PM",
        address="x",
    )
    try:
        render(entry, tmp_path / "out.png")
    except ValueError:
        return
    raise AssertionError("expected ValueError for unknown theme")
