# === Stage 19: Серии по дням ===
# Project: WineCellar
from datetime import date, timedelta
from collections import namedtuple


WineAction = namedtuple("WineAction", ["type", "date"])


def group_consecutive_days(actions):
    """Группирует действия в серии подряд идущих дней.

    Каждое действие должно иметь атрибут date. Действия, у которых
    даты не отличаются ровно на один день, группируются в отдельную
    серию. Порядок групп определяется по дате первого действия.
    """
    ordered = sorted(actions, key=lambda a: a.date)
    groups = []
    current_group = []
    previous_date = None

    for action in ordered:
        if previous_date is None:
            current_group.append(action)
            previous_date = action.date
        elif action.date == previous_date + timedelta(days=1):
            current_group.append(action)
            previous_date = action.date
        else:
            groups.append(current_group)
            current_group = [action]
            previous_date = action.date

    if current_group:
        groups.append(current_group)

    return groups


def longest_streak(actions):
    """Возвращает длительность самой длинной серии подряд идущих дней."""
    groups = group_consecutive_days(actions)
    return max((len(group) for group in groups), default=0)


def group_by_region(consecutive_groups, bottles_by_region):
    """Группирует серии действий по региону бутылки.

    bottles_by_region — словарь вида {регион: {год: список бутылок}}.
    Для каждой серии определяется регион по дате последнего действия
    и году, если это возможно.
    """
    grouped = {}

    for group in consecutive_groups:
        last_action = group[-1]
        region = last_action.region
        grouped.setdefault(region, []).append(group)

    return grouped


def annotate_series(series, note):
    """Добавляет метку заметки к серии действий."""
    series.note = note
    return series
