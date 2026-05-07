"""Bible verse rotation. Verses live in data/verses.json; the renderer picks
one deterministically per Friday so the same date always yields the same verse.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Verse:
    text: str
    reference: str


def load_verses(path: Path) -> list[Verse]:
    if not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list) or not raw:
        return []
    out: list[Verse] = []
    for i, item in enumerate(raw):
        if not isinstance(item, dict) or "verse" not in item or "reference" not in item:
            raise ValueError(f"verses.json[{i}] must have 'verse' and 'reference' keys")
        out.append(Verse(text=str(item["verse"]).strip(), reference=str(item["reference"]).strip()))
    return out


def pick_verse(verses: list[Verse], for_date: date, override_index: int | None = None) -> Verse | None:
    if not verses:
        return None
    if override_index is not None:
        return verses[override_index % len(verses)]
    # Rotate weekly: same verse for the whole week, different each Friday.
    return verses[(for_date.toordinal() // 7) % len(verses)]
