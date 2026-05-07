"""Create a sample schedule.xlsx + placeholder themed templates so the pipeline
runs end-to-end before the designer drops in real branded backgrounds.

Safe to re-run; existing files are skipped.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src import config  # noqa: E402

# Title art that real templates will replace; placeholder shows where it goes.
THEME_PLACEHOLDERS = {
    "default":   {"bg": (245, 245, 250), "fg": "#1F3A6B", "label": "FRIDAY FELLOWSHIP"},
    "autumn":    {"bg": (160, 82, 30),   "fg": "#FFE0B2", "label": "FRIDAY FELLOWSHIP"},
    "christmas": {"bg": (16, 38, 60),    "fg": "#1B7F3F", "label": "Friday Fellowship"},
    "winter":    {"bg": (15, 24, 50),    "fg": "#FFB74D", "label": "Friday Fellowship"},
}


def _fridays_starting(start: date, n: int) -> list[date]:
    first = start + timedelta(days=(4 - start.weekday()) % 7)
    return [first + timedelta(weeks=i) for i in range(n)]


def make_sample_schedule(path: Path) -> None:
    if path.exists():
        print(f"skip (exists): {path}")
        return
    wb = Workbook()
    ws = wb.active
    ws.title = "schedule"
    ws.append(
        [
            "date",
            "type",
            "theme",
            "time",
            "speaker_name",
            "host_name",
            "venue_name",
            "address",
            "footer_text",
            "verse_index",
            "notes",
        ]
    )
    fridays = _fridays_starting(date.today(), 8)
    rows = [
        (fridays[0], "central", "default",   "6:45 PM", "Pr. Maniram",            "", "Bethel of Brandon", "2106 Lithia Pinecrest Rd, Valrico FL", "Potluck Follows",            "", ""),
        (fridays[1], "central", "default",   "6:45 PM", "Pr. Daniel",             "", "Bethel of Brandon", "2106 Lithia Pinecrest Rd, Valrico FL", "Potluck Follows",            "", ""),
        (fridays[2], "central", "autumn",    "6:45 PM", "Pr. Maniram",            "", "Bethel of Brandon", "2106 Lithia Pinecrest Rd, Valrico FL", "Thanksgiving Potluck follows", "", ""),
        (fridays[3], "home",    "default",   "6:45 PM", "",                       "Vishal and Prathyusha's Home", "", "11614 Winterset Cove Dr, Riverview", "Potluck Follows",            "", ""),
        (fridays[4], "home",    "default",   "6:45 PM", "",                       "Kumar Family",                 "", "22 Park Road, City",                  "Potluck Follows",            "", ""),
        (fridays[5], "central", "christmas", "6:45 PM", "Dr. James Elisha Taneti", "", "Bethel of Brandon", "2106 Lithia Pinecrest Rd, Valrico FL", "Potluck Follows",            "", "Children's Program"),
        (fridays[6], "central", "winter",    "6:45 PM", "",                       "", "Bethel of Brandon", "2106 Lithia Pinecrest Rd, Valrico FL", "Potluck Follows",            "", ""),
        (fridays[7], "home",    "default",   "6:45 PM", "",                       "Thomas Family",                "", "3 Lake View, City",                   "Potluck Follows",            "", ""),
    ]
    for r in rows:
        ws.append(r)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    print(f"wrote {path}")


def _placeholder_template(path: Path, theme: str, spec: dict) -> None:
    if path.exists():
        print(f"skip (exists): {path}")
        return
    img = Image.new("RGB", config.CANVAS_SIZE, spec["bg"])
    draw = ImageDraw.Draw(img)
    try:
        title = ImageFont.truetype("DejaVuSans-Bold.ttf", 96)
    except OSError:
        title = ImageFont.load_default(size=96)
    try:
        small = ImageFont.truetype("DejaVuSans.ttf", 32)
    except OSError:
        small = ImageFont.load_default(size=32)
    draw.text((540, 320), spec["label"], font=title, fill=spec["fg"], anchor="mm")
    draw.text((540, 420), f"[{theme} theme placeholder]", font=small, fill=spec["fg"], anchor="mm")
    draw.text((540, 1200), "TELUGU FELLOWSHIP OF TAMPA", font=small, fill=spec["fg"], anchor="mm")
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)
    print(f"wrote {path}")


def make_placeholder_templates() -> None:
    for theme, spec in THEME_PLACEHOLDERS.items():
        _placeholder_template(config.TEMPLATES_DIR / f"{theme}.png", theme, spec)


def main() -> int:
    make_sample_schedule(config.DATA_FILE)
    make_placeholder_templates()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
