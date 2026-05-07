"""Layout coordinates and typography per seasonal template.

Title art ("Friday Fellowship"), brand logo, and decorative elements are baked
into each template PNG by the designer. The renderer overlays only dynamic
fields: Bible verse, date, time, speaker (optional), host name (home only),
venue, address, and footer.

Add a new theme by:
  1. dropping templates/<theme>.png  (1080 x 1350)
  2. adding an entry below with x/y/font/size/color for each dynamic field
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEMPLATES_DIR = ROOT / "templates"
FONTS_DIR = ROOT / "fonts"
POSTERS_DIR = ROOT / "posters"
DATA_FILE = ROOT / "data" / "schedule.xlsx"
VERSES_FILE = ROOT / "data" / "verses.json"

CANVAS_SIZE = (1080, 1350)

FONT_BOLD = "Inter-Bold.ttf"
FONT_REGULAR = "Inter-Regular.ttf"
FONT_ITALIC = "Inter-Italic.ttf"

KNOWN_THEMES = {"default", "autumn", "christmas", "winter"}

# Each theme's layout. `verse` and `verse_ref` are the top-of-poster Bible
# verse + reference. `host` is only rendered for home fellowships.
LAYOUTS = {
    "default": {
        "template": "default.png",
        "verse":      {"xy": (540, 90),   "font": FONT_ITALIC,  "size": 28, "color": "#1F3A6B", "anchor": "mm", "wrap": 60},
        "verse_ref":  {"xy": (540, 130),  "font": FONT_ITALIC,  "size": 26, "color": "#1F3A6B", "anchor": "mm"},
        "date_time":  {"xy": (540, 800),  "font": FONT_BOLD,    "size": 56, "color": "#1F3A6B", "anchor": "mm"},
        "speaker":    {"xy": (540, 880),  "font": FONT_BOLD,    "size": 40, "color": "#1F3A6B", "anchor": "mm"},
        "host":       {"xy": (540, 950),  "font": FONT_BOLD,    "size": 36, "color": "#1F3A6B", "anchor": "mm"},
        "venue":      {"xy": (540, 1010), "font": FONT_REGULAR, "size": 32, "color": "#333333", "anchor": "mm"},
        "address":    {"xy": (540, 1060), "font": FONT_REGULAR, "size": 30, "color": "#333333", "anchor": "mm", "wrap": 40},
        "footer":     {"xy": (540, 1280), "font": FONT_ITALIC,  "size": 28, "color": "#1F3A6B", "anchor": "mm"},
    },
    "autumn": {
        "template": "autumn.png",
        "verse":      {"xy": (540, 100),  "font": FONT_ITALIC,  "size": 28, "color": "#5A2E0E", "anchor": "mm", "wrap": 60},
        "verse_ref":  {"xy": (540, 140),  "font": FONT_ITALIC,  "size": 26, "color": "#5A2E0E", "anchor": "mm"},
        "date_time":  {"xy": (540, 600),  "font": FONT_BOLD,    "size": 52, "color": "#3A1F0E", "anchor": "mm"},
        "speaker":    {"xy": (540, 720),  "font": FONT_BOLD,    "size": 56, "color": "#5A2E0E", "anchor": "mm"},
        "host":       {"xy": (540, 800),  "font": FONT_BOLD,    "size": 44, "color": "#5A2E0E", "anchor": "mm"},
        "venue":      {"xy": (540, 880),  "font": FONT_REGULAR, "size": 36, "color": "#3A1F0E", "anchor": "mm"},
        "address":    {"xy": (540, 950),  "font": FONT_REGULAR, "size": 32, "color": "#3A1F0E", "anchor": "mm", "wrap": 40},
        "footer":     {"xy": (540, 1290), "font": FONT_ITALIC,  "size": 30, "color": "#9A2E0E", "anchor": "mm"},
    },
    "christmas": {
        "template": "christmas.png",
        "verse":      {"xy": (540, 90),   "font": FONT_ITALIC,  "size": 28, "color": "#FFD54A", "anchor": "mm", "wrap": 60},
        "verse_ref":  {"xy": (540, 130),  "font": FONT_ITALIC,  "size": 26, "color": "#FFD54A", "anchor": "mm"},
        "date_time":  {"xy": (540, 600),  "font": FONT_BOLD,    "size": 56, "color": "#B22222", "anchor": "mm"},
        "speaker":    {"xy": (540, 740),  "font": FONT_BOLD,    "size": 50, "color": "#1B7F3F", "anchor": "mm"},
        "host":       {"xy": (540, 820),  "font": FONT_BOLD,    "size": 44, "color": "#1B7F3F", "anchor": "mm"},
        "venue":      {"xy": (540, 900),  "font": FONT_REGULAR, "size": 38, "color": "#FFFFFF", "anchor": "mm"},
        "address":    {"xy": (540, 970),  "font": FONT_REGULAR, "size": 32, "color": "#FFFFFF", "anchor": "mm", "wrap": 40},
        "footer":     {"xy": (540, 1290), "font": FONT_ITALIC,  "size": 30, "color": "#FFD54A", "anchor": "mm"},
    },
    "winter": {
        "template": "winter.png",
        "verse":      {"xy": (540, 90),   "font": FONT_ITALIC,  "size": 28, "color": "#FFB74D", "anchor": "mm", "wrap": 60},
        "verse_ref":  {"xy": (540, 130),  "font": FONT_ITALIC,  "size": 26, "color": "#FFB74D", "anchor": "mm"},
        "date_time":  {"xy": (540, 620),  "font": FONT_BOLD,    "size": 56, "color": "#FFB74D", "anchor": "mm"},
        "speaker":    {"xy": (540, 740),  "font": FONT_BOLD,    "size": 50, "color": "#FFFFFF", "anchor": "mm"},
        "host":       {"xy": (540, 820),  "font": FONT_BOLD,    "size": 44, "color": "#FFFFFF", "anchor": "mm"},
        "venue":      {"xy": (540, 900),  "font": FONT_REGULAR, "size": 38, "color": "#FFFFFF", "anchor": "mm"},
        "address":    {"xy": (540, 970),  "font": FONT_REGULAR, "size": 32, "color": "#E0E0E0", "anchor": "mm", "wrap": 40},
        "footer":     {"xy": (540, 1290), "font": FONT_ITALIC,  "size": 30, "color": "#FFB74D", "anchor": "mm"},
    },
}
