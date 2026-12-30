# === Stage 24: Взвешенный рейтинг ===
# Project: WineCellar
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Mapping, Tuple


@dataclass(frozen=True)
class ScoreWeights:
    """Набор настраиваемых весов для взвешенной оценки бутылки.

    Все веса должны быть неотрицательными числами. Сумма весов не нормируется
    автоматически, поэтому метод apply сам делит результат на общую сумму весов,
    чтобы вернуть величину в диапазоне от 0 до 1.
    """

    quality: float = 0.0
    rarity: float = 0.0
    age: float = 0.0
    region_popularity: float = 0.0
    price: float = 0.0

    def total(self) -> float:
        return sum(self.values())

    def apply(
        self,
        *,
        quality: float,
        rarity: float,
        age: float,
        region_popularity: float,
        price: float,
    ) -> float:
        if self.total() <= 0:
            return 0.0

        if not -1.0 <= quality <= 1.0:
            raise ValueError("quality must be in [-1, 1]")
        if not -1.0 <= rarity <= 1.0:
            raise ValueError("rarity must be in [-1, 1]")
        if not -1.0 <= age <= 1.0:
            raise ValueError("age must be in [-1, 1]")
        if not -1.0 <= region_popularity <= 1.0:
            raise ValueError("region_popularity must be in [-1, 1]")
        if not -1.0 <= price <= 1.0:
            raise ValueError("price must be in [-1, 1]")

        weighted = (
            self.quality * quality
            + self.rarity * rarity
            + self.age * age
            + self.region_popularity * region_popularity
            + self.price * price
        )
        return max(0.0, min(1.0, weighted / self.total()))


@dataclass
class ScoreBreakdown:
    quality: float
    rarity: float
    age: float
    region_popularity: float
    price: float
    weights: ScoreWeights
    total: float

    @property
    def value(self) -> float:
        return self.weights.apply(
            quality=self.quality,
            rarity=self.rarity,
            age=self.age,
            region_popularity=self.region_popularity,
            price=self.price,
        )


def compute_score(
    weights: ScoreWeights,
    indicators: Mapping[str, float],
) -> ScoreBreakdown:
    expected = {
        "quality": 0.0,
        "rarity": 0.0,
        "age": 0.0,
        "region_popularity": 0.0,
        "price": 0.0,
    }
    for key, value in indicators.items():
        if key not in expected:
            raise KeyError(f"unknown indicator: {key!r}")
        expected[key] = value

    return ScoreBreakdown(
        quality=expected["quality"],
        rarity=expected["rarity"],
        age=expected["age"],
        region_popularity=expected["region_popularity"],
        price=expected["price"],
        weights=weights,
        total=weights.total(),
    )


def rank_bottles(
    bottles: Iterable[Tuple[object, ScoreBreakdown]],
    weights: ScoreWeights,
) -> list[Tuple[object, ScoreBreakdown]]:
    scored = [
        (bottle, compute_score(weights, breakdown.indicators()))
        for bottle, breakdown in bottles
    ]
    scored.sort(key=lambda pair: pair[1].value, reverse=True)
    return scored


class BottleRanker:
    def __init__(self, weights: ScoreWeights) -> None:
        self.weights = weights

    def score(self, bottle: object) -> float:
        return compute_score(self.weights, bottle.indicators()).value

    def rank(self, bottles: Iterable[object]) -> list[Tuple[object, float]]:
        return [
            (bottle, compute_score(self.weights, bottle.indicators()).value)
            for bottle in rank_bottles(bottles, self.weights)
        ]

    def indicators(self, bottle: object) -> Mapping[str, float]:
        raise NotImplementedError
