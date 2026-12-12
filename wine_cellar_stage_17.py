# === Stage 17: Общая сводка ===
# Project: WineCellar
from collections import Counter

from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass
class BottleSummary:
    total_bottles: int
    by_region: Dict[str, int]
    newest_entries: List[Any]


def summarize_bottles(records: List[Any]) -> BottleSummary:
    total = 0
    region_counter: Counter = Counter()
    newest: List[Any] = []

    for record in records:
        total += int(record.get("quantity", 0) or 0)
        region = record.get("region")
        if region is not None:
            region_counter[region] += 1
        year = record.get("year")
        if year is not None:
            newest.append((year, record))

    newest.sort(key=lambda item: item[0], reverse=True)
    newest_entries = [item[1] for item in newest[:5]]

    return BottleSummary(
        total_bottles=total,
        by_region=dict(region_counter.most_common()),
        newest_entries=newest_entries,
    )
