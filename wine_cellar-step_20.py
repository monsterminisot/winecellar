# === Stage 20: Окно употребления ===
# Project: WineCellar
"""Etage: определяет, готово ли вино к употреблению по году и сорту.

Модуль самодостаточный: работает со стандартной библиотекой и не ссылается
на другие файлы проекта. Вино считается готовым к употреблению, если прошло
минимальное количество лет выдержки для своего сорта и не испорчено.
"""

import datetime

MIN_AGE_YEARS = {
    "merlot": 3,
    "cabernet sauvignon": 5,
    "pinot noir": 3,
    "syrah": 4,
    "chardonnay": 2,
    "riesling": 1,
    "pinot gris": 2,
    "malbec": 4,
    "zinfandel": 2,
    "sangiovese": 4,
    "nebbiolo": 6,
    "shiraz": 4,
    "tempranillo": 4,
}

DEFAULT_MIN_AGE_YEARS = 2

SPOILED_YEARS = {
    1994,
    1998,
    2005,
    2011,
    2019,
}


def is_ready_to_drink(variety, vintage, today=None):
    """Возвращает True, если вино с года винификации готово к употреблению.

    Аргументы:
        variety: название сорта в нижнем регистре (без учёта регистра).
        vintage: год винификации, целое число.
        today: текущая дата для расчёта возраста (по умолчанию сегодня).
    """
    today = today or datetime.date.today()
    variety = variety.strip().lower()

    if vintage < 1900 or vintage > today.year:
        return False

    if vintage in SPOILED_YEARS:
        return False

    min_age = MIN_AGE_YEARS.get(variety, DEFAULT_MIN_AGE_YEARS)
    age = today.year - vintage
    return age >= min_age


def recommend_wait_years(variety, vintage, today=None):
    """Возвращает количество лет, которое нужно подождать до дегустации.

    Если вино уже готово, возвращается 0.
    """
    today = today or datetime.date.today()
    variety = variety.strip().lower()
    vintage = int(vintage)

    if vintage in SPOILED_YEARS:
        return -1

    min_age = MIN_AGE_YEARS.get(variety, DEFAULT_MIN_AGE_YEARS)
    wait = max(0, min_age - (today.year - vintage))
    return wait
