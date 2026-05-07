"""Render a poster by overlaying schedule data onto a themed PNG template."""
from __future__ import annotations

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from . import config
from .schedule import ScheduleEntry
from .verses import Verse, load_verses, pick_verse


def _load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    path = config.FONTS_DIR / name
    if path.exists():
        return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default(size=size)


def _draw_text(draw: ImageDraw.ImageDraw, text: str, spec: dict) -> None:
    if not text:
        return
    font = _load_font(spec["font"], spec["size"])
    wrap = spec.get("wrap")
    if wrap:
        text = "\n".join(textwrap.wrap(text, width=wrap)) or text
    draw.multiline_text(
        spec["xy"],
        text,
        font=font,
        fill=spec["color"],
        anchor=spec.get("anchor", "la"),
        align="center",
    )


def _format_date(d) -> str:
    day = d.day
    suffix = "th" if 11 <= day % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return d.strftime(f"%B {day}{suffix}")


def _venue_for(entry: ScheduleEntry) -> str:
    if entry.venue_name:
        return entry.venue_name
    return "" if entry.type == "home" else "Bethel of Brandon"


def render(entry: ScheduleEntry, output_path: Path) -> Path:
    if entry.theme not in config.LAYOUTS:
        raise ValueError(
            f"Unknown theme {entry.theme!r}. Add it to LAYOUTS in src/config.py and "
            f"drop templates/{entry.theme}.png. Known: {sorted(config.LAYOUTS)}"
        )
    layout = config.LAYOUTS[entry.theme]
    template_path = config.TEMPLATES_DIR / layout["template"]
    if not template_path.exists():
        raise FileNotFoundError(
            f"Missing template {template_path}. Drop the background PNG in templates/."
        )

    canvas = Image.open(template_path).convert("RGBA")
    if canvas.size != config.CANVAS_SIZE:
        canvas = canvas.resize(config.CANVAS_SIZE, Image.LANCZOS)
    draw = ImageDraw.Draw(canvas)

    verse: Verse | None = pick_verse(
        load_verses(config.VERSES_FILE),
        entry.date,
        override_index=entry.verse_index,
    )
    if verse:
        _draw_text(draw, f'"{verse.text}"', layout["verse"])
        _draw_text(draw, verse.reference, layout["verse_ref"])

    date_time = _format_date(entry.date)
    if entry.time:
        date_time = f"{date_time}  |  {entry.time}"
    _draw_text(draw, date_time, layout["date_time"])

    if entry.speaker_name:
        _draw_text(draw, f"Speaker: {entry.speaker_name}", layout["speaker"])
    if entry.host_name and entry.type == "home":
        _draw_text(draw, entry.host_name, layout["host"])
    _draw_text(draw, _venue_for(entry), layout["venue"])
    _draw_text(draw, entry.address, layout["address"])
    _draw_text(draw, entry.footer_text, layout["footer"])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(output_path, format="PNG", optimize=True)
    return output_path
