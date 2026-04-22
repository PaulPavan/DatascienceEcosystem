# Prayer Poster Automation

Generates the weekly prayer-gathering poster every Wednesday evening from a
schedule in `data/schedule.xlsx` and commits the PNG to `posters/`.

## Quick start

```bash
cd prayer-poster
pip install -r requirements.txt

# One-time: create sample schedule + placeholder templates so the pipeline runs
python scripts/bootstrap_samples.py

# Render the next upcoming Friday
python -m src.main

# Or render a specific Friday
python -m src.main --date 2026-04-24
```

Output lands in `posters/YYYY-MM-DD.png` (1080x1350, WhatsApp-friendly).

## Replacing the placeholders with real assets

1. **Templates** — Drop the real backgrounds in `templates/` with these exact filenames:
   - `central_regular.png` — central venue, regular pastor (name only)
   - `central_guest.png` — central venue, guest speaker (photo region)
   - `home_regular.png` — home fellowship, regular pastor
   - `home_guest.png` — home fellowship, guest speaker
   - Canvas: **1080 x 1350** (portrait, WhatsApp-friendly).
2. **Fonts** — Drop the TTFs used in the original posters into `fonts/`. Update
   `DEFAULT_FONT` / `DEFAULT_FONT_REGULAR` in `src/config.py` if names differ.
3. **Coordinates** — Tweak `LAYOUTS` in `src/config.py` so text lands in the
   right regions on your templates.
4. **Speaker photos** — JPG per guest, saved as `speakers/<filename>`. Put the
   same filename in the `speaker_photo` column of the Excel.
5. **Schedule** — Fill `data/schedule.xlsx` with one row per Friday (see schema
   below).

## Excel schema (`data/schedule.xlsx`)

| Column | Required | Values |
|---|---|---|
| `date` | yes | Friday date |
| `type` | yes | `central` or `home` |
| `speaker_name` | yes | Pastor / speaker name shown on poster |
| `speaker_kind` | yes | `regular` or `guest` |
| `speaker_photo` | if guest | filename inside `speakers/` |
| `venue_name` | yes | e.g. "Main Hall" or "Kumar Family" |
| `address` | yes | Full address for the poster |
| `notes` | no | Free text, not shown on poster |

## Automation

`.github/workflows/weekly-poster.yml` runs every **Wednesday 11:30 UTC
(= 17:00 IST)** and commits the generated PNG. Adjust the cron in the workflow
if your timezone differs. You can also trigger it manually via the Actions tab
("Run workflow") and optionally pass a date override.

## Tests

```bash
cd prayer-poster
pip install -r requirements.txt pytest
PYTHONPATH=. pytest
```

## Layout

```
prayer-poster/
├── data/schedule.xlsx
├── templates/*.png
├── speakers/*.jpg
├── fonts/*.ttf
├── posters/YYYY-MM-DD.png   # generated
├── src/{config,schedule,render,main}.py
├── scripts/bootstrap_samples.py
└── tests/test_*.py
```
