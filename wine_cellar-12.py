# === Stage 12: Поиск дубликатов ===
# Project: WineCellar
import re
from collections import defaultdict


def normalize_title(title):
    if not title:
        return ""
    result = re.sub(r"\s+", " ", str(title)).strip().lower()
    result = re.sub(r"[^\w\s]", "", result)
    return re.sub(r"\s+", " ", result)


def normalize_year(year):
    if year is None:
        return None
    match = re.search(r"\d{4}", str(year))
    if match:
        return int(match.group())
    return None


def normalize_region(region):
    if not region:
        return ""
    result = re.sub(r"\s+", " ", str(region)).strip().lower()
    return re.sub(r"[^\w\s]", "", result)


def normalize_count(count):
    if count is None:
        return 0
    try:
        return int(count)
    except (TypeError, ValueError):
        return 0


def normalize_bottle(bottle):
    return (
        normalize_title(getattr(bottle, "title", None)),
        normalize_region(getattr(bottle, "region", None)),
        normalize_year(getattr(bottle, "year", None)),
        normalize_count(getattr(bottle, "count", None)),
    )


def find_duplicates(bottles):
    groups = defaultdict(list)
    for bottle in bottles:
        key = normalize_bottle(bottle)
        groups[key].append(bottle)
    duplicates = [group for group in groups.values() if len(group) > 1]
    return duplicates


def get_duplicate_keys(bottles):
    groups = defaultdict(list)
    for bottle in bottles:
        key = normalize_bottle(bottle)
        groups[key].append(bottle)
    return [key for key, group in groups.items() if len(group) > 1]
