"""Render a poster by overlaying schedule data onto a PNG template."""
from __future__ import annotations

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from . import config
from .schedule import ScheduleEntry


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


def _circular_photo(photo_path: Path, box: tuple[int, int, int, int]) -> tuple[Image.Image, Image.Image]:
    x0, y0, x1, y1 = box
    size = (x1 - x0, y1 - y0)
    photo = Image.open(photo_path).convert("RGBA")

    src_w, src_h = photo.size
    scale = max(size[0] / src_w, size[1] / src_h)
    new_size = (int(src_w * scale), int(src_h * scale))
    photo = photo.resize(new_size, Image.LANCZOS)
    left = (photo.width - size[0]) // 2
    top = (photo.height - size[1]) // 2
    photo = photo.crop((left, top, left + size[0], top + size[1]))

    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size[0], size[1]), fill=255)
    return photo, mask


def _format_date(d) -> str:
    return d.strftime("%A, %d %B %Y")


def render(entry: ScheduleEntry, output_path: Path) -> Path:
    key = entry.layout_key
    layout = config.LAYOUTS[key]
    template_path = config.TEMPLATES_DIR / layout["template"]
    if not template_path.exists():
        raise FileNotFoundError(
            f"Missing template {template_path}. Drop the background PNG in templates/."
        )

    canvas = Image.open(template_path).convert("RGBA")
    if canvas.size != config.CANVAS_SIZE:
        canvas = canvas.resize(config.CANVAS_SIZE, Image.LANCZOS)

    if entry.speaker_kind == "guest":
        if not entry.speaker_photo:
            raise ValueError(
                f"Guest speaker {entry.speaker_name} on {entry.date} needs speaker_photo in schedule.xlsx"
            )
        photo_path = config.SPEAKERS_DIR / entry.speaker_photo
        if not photo_path.exists():
            raise FileNotFoundError(
                f"Speaker photo missing: {photo_path}. Add it to speakers/."
            )
        photo, mask = _circular_photo(photo_path, layout["photo_box"])
        canvas.paste(photo, (layout["photo_box"][0], layout["photo_box"][1]), mask)

    draw = ImageDraw.Draw(canvas)
    _draw_text(draw, _format_date(entry.date), layout["date"])
    _draw_text(draw, entry.speaker_name, layout["speaker"])
    _draw_text(draw, entry.venue_name, layout["venue"])
    _draw_text(draw, entry.address, layout["address"])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(output_path, format="PNG", optimize=True)
    return output_path
