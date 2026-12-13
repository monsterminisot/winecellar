# === Stage 18: Скользящее среднее ===
# Project: WineCellar
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("окно должно быть положительным")
    if not values:
        return []
    window = min(window, len(values))
    result = []
    for i in range(window - 1, len(values)):
        window_values = values[i - window + 1: i + 1]
        result.append(sum(window_values) / len(window_values))
    return result


def calculate_rating_trend(bottles, window=3):
    ratings = []
    for bottle in bottles:
        if getattr(bottle, "rating", None) is not None:
            ratings.append(bottle.rating)
    return moving_average(ratings, window)


class WineBottle:
    def __init__(self, name, region, year, quantity, rating=None):
        self.name = name
        self.region = region
        self.year = year
        self.quantity = quantity
        self.rating = rating

    def __repr__(self):
        return f"WineBottle(name={self.name!r}, region={self.region!r}, year={self.year}, quantity={self.quantity}, rating={self.rating})"


if __name__ == "__main__":
    sample_bottles = [
        WineBottle("Cabernet Sauvignon", "Bordeaux", 2015, 6, rating=9.2),
        WineBottle("Merlot", "Bordeaux", 2016, 4, rating=8.8),
        WineBottle("Pinot Noir", "Burgundy", 2017, 3, rating=9.5),
        WineBottle("Syrah", "Rhone", 2018, 5, rating=9.0),
        WineBottle("Chardonnay", "Burgundy", 2019, 4, rating=8.7),
    ]

    trend = calculate_rating_trend(sample_bottles, window=3)
    print("Окно скользящего среднего по рейтингам:")
    for value in trend:
        print(f"  {value:.2f}")
