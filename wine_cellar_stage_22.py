# === Stage 22: Сравнение периодов ===
# Project: WineCellar
from __future__ import annotations


class PeriodWindow:
    """Небольшой самодостаточный модуль для сравнения двух периодов
    по ключевым показателям, связанным с винным погребом.

    Период представляет собой список метрик (название и значение),
    а функция compare_periods вычисляет разницу между двумя периодами
    и выводит сводку по каждому показателю.
    """

    def __init__(self, name: str, metrics: list[tuple[str, float]]) -> None:
        self.name = name
        self.metrics = list(metrics)

    def get_metric(self, key: str) -> float:
        for metric_key, value in self.metrics:
            if metric_key == key:
                return value
        return 0.0

    def compare(self, other: "PeriodWindow") -> dict[str, float]:
        differences = {}
        for key, _ in self.metrics:
            differences[key] = self.get_metric(key) - other.get_metric(key)
        return differences

    def summary(self, other: "PeriodWindow") -> str:
        lines = [f"Сравнение периодов: {self.name} vs {other.name}"]
        for key, _ in self.metrics:
            value_self = self.get_metric(key)
            value_other = other.get_metric(key)
            delta = value_self - value_other
            lines.append(
                f"  {key}: {value_self:.2f} -> {value_other:.2f} "
                f"(изменение: {delta:+.2f})"
            )
        return "\n".join(lines)


def compare_periods(period_a: PeriodWindow,
                    period_b: PeriodWindow) -> dict[str, float]:
    """Сравнивает два периода по ключевым показателям и возвращает
    словарь с разницей для каждого показателя."""
    return period_a.compare(period_b)


if __name__ == "__main__":
    period_2020 = PeriodWindow(
        "2020 год",
        [
            ("выпито_л", 120.5),
            ("средняя_оценка", 4.6),
            ("средний_возраст_лет", 3.2),
            ("регионы", 8),
        ],
    )
    period_2021 = PeriodWindow(
        "2021 год",
        [
            ("выпито_л", 95.3),
            ("средняя_оценка", 4.8),
            ("средний_возраст_лет", 4.1),
            ("регионы", 11),
        ],
    )

    print(period_2020.summary(period_2021))
    differences = compare_periods(period_2020, period_2021)
    print("\nРазличия:")
    for key, value in differences.items():
        print(f"  {key}: {value:+.2f}")
