# === Stage 13: Массовое обновление ===
# Project: WineCellar
data_winecellar_update.py

from typing import Callable, Optional

# Типы данных, используемые в этом модуле.
Bottle = dict  # {'id': int, 'name': str, 'region': str, 'year': int, 'quantity': int}
UpdateFn = Callable[[Bottle], None]  # функция, применяющая изменение к бутылке


def _build_filter_predicate(
    conditions: list[dict],
    bottles: list[Bottle],
) -> Callable[[Bottle], bool]:
    """Собирает предикат из списка условий подбора."""
    if not conditions:
        return lambda bottle: True

    def matches(bottle: Bottle) -> bool:
        for key, value in conditions.items():
            if key == "name_contains":
                if value not in bottle.get("name", ""):
                    return False
            elif key == "region":
                if bottle.get("region") != value:
                    return False
            elif key == "year":
                if bottle.get("year") != value:
                    return False
            elif key == "year_range":
                if not (value["min"] <= bottle.get("year", 0) <= value["max"]):
                    return False
            elif key == "quantity":
                if bottle.get("quantity") != value:
                    return False
            elif key == "quantity_range":
                if not (value["min"] <= bottle.get("quantity", 0) <= value["max"]):
                    return False
        return True

    return matches


def preview_update(
    bottles: list[Bottle],
    conditions: list[dict],
    update_fn: UpdateFn,
) -> list[Bottle]:
    """Предварительный просмотр: применяет обновление к копиям и возвращает их."""
    matches = _build_filter_predicate(conditions, bottles)
    previewed: list[Bottle] = []
    for bottle in bottles:
        if not matches(bottle):
            continue
        candidate: Bottle = dict(bottle)
        update_fn(candidate)
        previewed.append(candidate)
    return previewed


def apply_update(
    bottles: list[Bottle],
    conditions: list[dict],
    update_fn: UpdateFn,
) -> list[Bottle]:
    """Применяет массовое обновление к бутылкам, подходящим под условия."""
    matches = _build_filter_predicate(conditions, bottles)
    for bottle in bottles:
        if not matches(bottle):
            continue
        update_fn(bottle)
    return bottles


def build_update_fn(operations: list[dict]) -> UpdateFn:
    """Собирает функцию обновления из списка операций."""
    ops = operations or []
    if not ops:
        return lambda bottle: None

    def update(bottle: Bottle) -> None:
        for op in ops:
            if op["operation"] == "set":
                bottle[op["field"]] = op["value"]
            elif op["operation"] == "add":
                bottle[op["field"]] = bottle.get(op["field"], 0) + op["value"]
            elif op["operation"] == "subtract":
                bottle[op["field"]] = bottle.get(op["field"], 0) - op["value"]
            elif op["operation"] == "multiply":
                bottle[op["field"]] = bottle.get(op["field"], 0) * op["value"]
            elif op["operation"] == "delete":
                bottle.pop(op["field"], None)
    return update


if __name__ == "__main__":
    sample: list[Bottle] = [
        {"id": 1, "name": "Chateau Margaux", "region": "Bordeaux", "year": 2010, "quantity": 3},
        {"id": 2, "name": "Opus One", "region": "Napa", "year": 2015, "quantity": 1},
        {"id": 3, "name": "Chateau Margaux", "region": "Bordeaux", "year": 2005, "quantity": 2},
    ]
    conditions = [{"region": "Bordeaux"}]
    operations = [{"operation": "add", "field": "quantity", "value": 1}]
    print("Предпросмотр:")
    for bottle in preview_update(sample, conditions, build_update_fn(operations)):
        print(bottle)
    print("После применения:")
    for bottle in apply_update(sample, conditions, build_update_fn(operations)):
        print(bottle)
