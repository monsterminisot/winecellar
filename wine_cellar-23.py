# === Stage 23: Календарная сетка ===
# Project: WineCellar
from datetime import date, timedelta

MONTHS = [
    "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
]

WEEKDAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def tasting_grid(tasting, year, month):
    """Возвращает строку с календарной сеткой дегустаций за указанный месяц."""
    first = date(year, month, 1)
    last = first.replace(day=1) + timedelta(days=32)
    grid = []

    grid.append(" ".join(WEEKDAYS))
    grid.append("-" * 3 * len(WEEKDAYS))

    row = []
    day = first
    while day < last:
        if day.weekday() == 0:
            if row:
                grid.append(" ".join(_format(row, tasting, year, month)))
                row = []
            grid.append("   ")
        label = _cell(day, tasting, year, month)
        row.append(label)
        day += timedelta(days=1)

    if row:
        grid.append(" ".join(_format(row, tasting, year, month)))

    return "\n".join(grid)


def _format(row, tasting, year, month):
    return " ".join(_cell(day, tasting, year, month) for day in row)


def _cell(day, tasting, year, month):
    label = day.day
    marker = " "
    for entry in tasting.entries:
        if entry.date.year == year and entry.date.month == month and entry.date.day == day.day:
            marker = entry.note.strip()
            break
    return f"{label}{marker}"


def _month_name(year, month):
    return f"{MONTHS[month - 1]} {year}"
