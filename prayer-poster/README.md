# Friday Fellowship Poster Automation

Generates the weekly **Friday Fellowship** poster (Telugu Fellowship of Tampa)
every Wednesday evening from a schedule in `data/schedule.xlsx` and commits the
PNG to `posters/`. Designer-supplied seasonal templates carry the title art
and branding; the script overlays only the dynamic fields (verse, date, time,
speaker, host, address, footer).

## Quick start

```bash
cd prayer-poster
pip install -r requirements.txt

# One-time: create a sample schedule.xlsx and placeholder themed templates
python scripts/bootstrap_samples.py

# Render the next upcoming Friday
python -m src.main

# Or render a specific Friday
python -m src.main --date 2026-04-24
```

Output: `posters/YYYY-MM-DD.png` (1080×1350, WhatsApp-friendly).

## Replacing placeholders with real assets

1. **Templates** — Replace `templates/{theme}.png` with real branded backgrounds.
   Each must be **1080×1350** with the title ("Friday Fellowship"), brand logo,
   "Faith | Love | Serve", and any decorative elements baked in.
   Default themes: `default`, `autumn`, `christmas`, `winter`. Add more by:
   - dropping `templates/<new_theme>.png`
   - adding a `<new_theme>` entry to `LAYOUTS` in `src/config.py`
2. **Fonts** — Drop the TTFs you use (Inter / brand font) into `fonts/` and
   update `FONT_BOLD` / `FONT_REGULAR` / `FONT_ITALIC` in `src/config.py`.
3. **Coordinates** — Tweak each theme's xy/size/color in `src/config.py` so
   text lands where the template's empty regions are.
4. **Verses** — Edit `data/verses.json`. The renderer rotates them weekly so
   each Friday gets a stable, repeatable verse.
5. **Schedule** — Fill `data/schedule.xlsx`.

## Excel schema (`data/schedule.xlsx`)

| Column | Required | Notes |
|---|---|---|
| `date` | yes | Friday date |
| `type` | yes | `central` (Bethel of Brandon) or `home` |
| `theme` | yes | `default`, `autumn`, `christmas`, `winter`, ... |
| `time` | yes | e.g. `6:45 PM` |
| `address` | yes | Full address |
| `speaker_name` | optional | Pastor / guest speaker name (text only, no photo) |
| `host_name` | optional | For home fellowships, e.g. "Vishal and Prathyusha's Home" |
| `venue_name` | optional | Defaults to "Bethel of Brandon" for central, blank for home |
| `footer_text` | optional | e.g. `Potluck Follows`, `Thanksgiving Potluck follows` |
| `verse_index` | optional | Force a specific verse (0-based index into `verses.json`) |
| `notes` | optional | Free text, not rendered |

## Verses (`data/verses.json`)

Array of `{verse, reference}` objects. The renderer picks one deterministically
per Friday; the same date always yields the same verse. Override per-row via
the Excel `verse_index` column.

## Automation

`.github/workflows/weekly-poster.yml` runs every **Wednesday 11:30 UTC
(= Wed 17:00 IST)** and commits the generated PNG. Adjust the cron in the
workflow if your timezone differs. Manual trigger: Actions → "Weekly Prayer
Poster" → Run workflow (optional date override).

## Tests

```bash
cd prayer-poster
pip install -r requirements.txt pytest
PYTHONPATH=. python -m pytest -q
```

## Layout

```
prayer-poster/
├── data/
│   ├── schedule.xlsx
│   └── verses.json
├── templates/{default,autumn,christmas,winter}.png
├── fonts/*.ttf
├── posters/YYYY-MM-DD.png   # generated, committed by Actions
├── src/{config,schedule,verses,render,main}.py
├── scripts/bootstrap_samples.py
└── tests/test_*.py
```
