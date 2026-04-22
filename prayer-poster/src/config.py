"""Layout coordinates and typography per template.

Every template (central_regular, central_guest, home_regular, home_guest) has
its own entry. Coordinates are in pixels on a 1080x1350 canvas. Adjust these
once after the real background templates are dropped in /templates/.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEMPLATES_DIR = ROOT / "templates"
SPEAKERS_DIR = ROOT / "speakers"
FONTS_DIR = ROOT / "fonts"
POSTERS_DIR = ROOT / "posters"
DATA_FILE = ROOT / "data" / "schedule.xlsx"

CANVAS_SIZE = (1080, 1350)

DEFAULT_FONT = "Inter-Bold.ttf"
DEFAULT_FONT_REGULAR = "Inter-Regular.ttf"

LAYOUTS = {
    "central_regular": {
        "template": "central_regular.png",
        "date": {"xy": (540, 520), "font": DEFAULT_FONT, "size": 56, "color": "#FFFFFF", "anchor": "mm"},
        "speaker": {"xy": (540, 820), "font": DEFAULT_FONT, "size": 64, "color": "#FFD54A", "anchor": "mm"},
        "venue": {"xy": (540, 1040), "font": DEFAULT_FONT_REGULAR, "size": 40, "color": "#FFFFFF", "anchor": "mm"},
        "address": {"xy": (540, 1110), "font": DEFAULT_FONT_REGULAR, "size": 32, "color": "#DDDDDD", "anchor": "mm", "wrap": 40},
    },
    "central_guest": {
        "template": "central_guest.png",
        "photo_box": (390, 420, 690, 720),
        "date": {"xy": (540, 820), "font": DEFAULT_FONT, "size": 48, "color": "#FFFFFF", "anchor": "mm"},
        "speaker": {"xy": (540, 900), "font": DEFAULT_FONT, "size": 56, "color": "#FFD54A", "anchor": "mm"},
        "venue": {"xy": (540, 1080), "font": DEFAULT_FONT_REGULAR, "size": 36, "color": "#FFFFFF", "anchor": "mm"},
        "address": {"xy": (540, 1140), "font": DEFAULT_FONT_REGULAR, "size": 28, "color": "#DDDDDD", "anchor": "mm", "wrap": 40},
    },
    "home_regular": {
        "template": "home_regular.png",
        "date": {"xy": (540, 520), "font": DEFAULT_FONT, "size": 56, "color": "#FFFFFF", "anchor": "mm"},
        "speaker": {"xy": (540, 780), "font": DEFAULT_FONT, "size": 60, "color": "#FFD54A", "anchor": "mm"},
        "venue": {"xy": (540, 980), "font": DEFAULT_FONT, "size": 44, "color": "#FFFFFF", "anchor": "mm"},
        "address": {"xy": (540, 1070), "font": DEFAULT_FONT_REGULAR, "size": 32, "color": "#DDDDDD", "anchor": "mm", "wrap": 40},
    },
    "home_guest": {
        "template": "home_guest.png",
        "photo_box": (390, 360, 690, 660),
        "date": {"xy": (540, 760), "font": DEFAULT_FONT, "size": 44, "color": "#FFFFFF", "anchor": "mm"},
        "speaker": {"xy": (540, 840), "font": DEFAULT_FONT, "size": 52, "color": "#FFD54A", "anchor": "mm"},
        "venue": {"xy": (540, 1020), "font": DEFAULT_FONT, "size": 40, "color": "#FFFFFF", "anchor": "mm"},
        "address": {"xy": (540, 1090), "font": DEFAULT_FONT_REGULAR, "size": 28, "color": "#DDDDDD", "anchor": "mm", "wrap": 40},
    },
}


def layout_key(type_: str, speaker_kind: str) -> str:
    return f"{type_}_{speaker_kind}"
