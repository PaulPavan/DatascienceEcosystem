"""Create a sample schedule.xlsx + placeholder templates + a dummy speaker photo.

Run once when the user hasn't yet provided real assets, so the pipeline is
runnable end-to-end. Safe to re-run; it skips files that already exist.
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
            "speaker_name",
            "speaker_kind",
            "speaker_photo",
            "venue_name",
            "address",
            "notes",
        ]
    )
    fridays = _fridays_starting(date.today(), 8)
    rows = [
        (fridays[0], "central", "Pr. John", "regular", "", "Main Hall", "12 Church St, City", ""),
        (fridays[1], "central", "Pr. Daniel", "regular", "", "Main Hall", "12 Church St, City", ""),
        (fridays[2], "central", "Bro. Ravi", "guest", "sample_guest.jpg", "Main Hall", "12 Church St, City", "Visiting speaker"),
        (fridays[3], "home", "Pr. John", "regular", "", "Smith Family", "7 Oak Avenue, City", ""),
        (fridays[4], "home", "Pr. Daniel", "regular", "", "Kumar Family", "22 Park Road, City", ""),
        (fridays[5], "central", "Pr. John", "regular", "", "Main Hall", "12 Church St, City", ""),
        (fridays[6], "central", "Pr. Daniel", "regular", "", "Main Hall", "12 Church St, City", ""),
        (fridays[7], "home", "Pr. John", "regular", "", "Thomas Family", "3 Lake View, City", ""),
    ]
    for r in rows:
        ws.append(r)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    print(f"wrote {path}")


def _placeholder_template(path: Path, label: str, color: tuple[int, int, int]) -> None:
    if path.exists():
        print(f"skip (exists): {path}")
        return
    img = Image.new("RGB", config.CANVAS_SIZE, color)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 72)
    except OSError:
        font = ImageFont.load_default(size=72)
    draw.text((540, 200), "PRAYER GATHERING", font=font, fill="#FFFFFF", anchor="mm")
    try:
        small = ImageFont.truetype("DejaVuSans.ttf", 36)
    except OSError:
        small = ImageFont.load_default(size=36)
    draw.text((540, 300), f"[{label} placeholder]", font=small, fill="#FFFFFF", anchor="mm")
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)
    print(f"wrote {path}")


def make_placeholder_templates() -> None:
    palette = {
        "central_regular": (30, 58, 95),
        "central_guest": (30, 58, 95),
        "home_regular": (60, 40, 90),
        "home_guest": (60, 40, 90),
    }
    for key, color in palette.items():
        _placeholder_template(config.TEMPLATES_DIR / f"{key}.png", key, color)


def make_sample_speaker(path: Path) -> None:
    if path.exists():
        print(f"skip (exists): {path}")
        return
    img = Image.new("RGB", (600, 600), (200, 200, 200))
    draw = ImageDraw.Draw(img)
    draw.ellipse((100, 100, 500, 500), fill=(120, 120, 120))
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 96)
    except OSError:
        font = ImageFont.load_default(size=96)
    draw.text((300, 300), "BR", font=font, fill="#FFFFFF", anchor="mm")
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, format="JPEG")
    print(f"wrote {path}")


def main() -> int:
    make_sample_schedule(config.DATA_FILE)
    make_placeholder_templates()
    make_sample_speaker(config.SPEAKERS_DIR / "sample_guest.jpg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
