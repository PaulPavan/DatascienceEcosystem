"""Entry point: pick the right schedule row, render, save."""
from __future__ import annotations

import argparse
from datetime import date, datetime
from pathlib import Path

from . import config
from .render import render
from .schedule import load_schedule, next_friday_entry, pick_entry


def _parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate the weekly prayer poster.")
    parser.add_argument(
        "--date",
        type=_parse_date,
        help="Friday date to render (YYYY-MM-DD). Default: the next upcoming Friday.",
    )
    parser.add_argument(
        "--schedule",
        type=Path,
        default=config.DATA_FILE,
        help=f"Path to schedule.xlsx (default: {config.DATA_FILE})",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output PNG path. Default: posters/<date>.png",
    )
    args = parser.parse_args(argv)

    entries = load_schedule(args.schedule)
    entry = pick_entry(entries, args.date) if args.date else next_friday_entry(entries)

    out = args.out or (config.POSTERS_DIR / f"{entry.date.isoformat()}.png")
    result = render(entry, out)
    print(f"Rendered {entry.theme} ({entry.type}) poster for {entry.date} -> {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
