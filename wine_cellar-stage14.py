# === Stage 14: Избранное ===
# Project: WineCellar
from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class WineBottle:
    name: str
    region: str
    year: int
    quantity: int
    is_favorite: bool = False

    def mark_favorite(self) -> None:
        self.is_favorite = True

    def unmark_favorite(self) -> None:
        self.is_favorite = False

    def toggle_favorite(self) -> None:
        self.is_favorite = not self.is_favorite


@dataclass
class Cellar:
    bottles: List[WineBottle] = field(default_factory=list)

    def add_bottle(self, name: str, region: str, year: int, quantity: int = 1) -> WineBottle:
        bottle = WineBottle(name=name, region=region, year=year, quantity=quantity)
        self.bottles.append(bottle)
        return bottle

    def get_favorite_bottles(self) -> List[WineBottle]:
        return [bottle for bottle in self.bottles if bottle.is_favorite]

    def is_favorite(self, bottle: WineBottle) -> bool:
        return any(bottle is b for b in self.bottles if b.is_favorite)
