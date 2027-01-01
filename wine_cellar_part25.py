# === Stage 25: Активность по дням недели ===
# Project: WineCellar
from collections import Counter

DAY_NAMES = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
]


class WeekActivityView:
    """Формирует текстовую карту активности дегустаций по дням недели.

    Для каждого дня недели выводится общее число проведённых дегустаций.
    Дополнительно показываются дни, на которых дегустаций не было,
    чтобы визуализировать «окна» без активности.
    """

    def __init__(self, tastings, tasting_day_map):
        self.tastings = tastings
        self.tasting_day_map = tasting_day_map

    def build(self):
        counts = Counter()
        for tasting in self.tastings:
            day = self.tasting_day_map.get(tasting)
            if day is not None:
                counts[day] += 1
        return self._render(counts)

    def _render(self, counts):
        lines = []
        lines.append("Карта активности по дням недели:")
        lines.append("=" * 40)
        for index, day_name in enumerate(DAY_NAMES, start=1):
            count = counts.get(day_name, 0)
            marker = "X" * count if count else "."
            lines.append(f"{index:>2}. {day_name:<12} {marker} ({count})")
        lines.append("=" * 40)
        total = sum(counts.values())
        lines.append(f"Всего дегустаций: {total}")
        return "\n".join(lines)


def format_week_activity(tastings, tasting_day_map):
    """Генерирует строку с текстовой картой активности по дням недели."""
    return WeekActivityView(tastings, tasting_day_map).build()


if __name__ == "__main__":
    demo_tastings = [
        "2024-01-01",
        "2024-01-02",
        "2024-01-05",
        "2024-01-06",
        "2024-01-07",
        "2024-01-08",
        "2024-01-09",
    ]
    demo_map = {
        "2024-01-01": "Пятница",
        "2024-01-02": "Суббота",
        "2024-01-05": "Вторник",
        "2024-01-06": "Среда",
        "2024-01-07": "Четверг",
        "2024-01-08": "Пятница",
        "2024-01-09": "Суббота",
    }
    print(format_week_activity(demo_tastings, demo_map))
