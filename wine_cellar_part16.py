# === Stage 16: Смена статуса ===
# Project: WineCellar
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional


class BottleStatus(Enum):
    IN_CELLAR = auto()
    AT_TASTING = auto()
    BACK_IN_CELLAR = auto()


@dataclass
class Tasting:
    bottle_title: str
    region: str
    year: int
    notes: str = ""


@dataclass
class Bottle:
    title: str
    region: str
    year: int
    quantity: int
    status: BottleStatus = BottleStatus.IN_CELLAR
    tasting: Optional[Tasting] = None
    transition_reason: Optional[str] = None

    def _check_transition(self, from_status: BottleStatus, to_status: BottleStatus) -> bool:
        if from_status == to_status:
            return False
        if from_status == BottleStatus.IN_CELLAR and to_status == BottleStatus.AT_TASTING:
            return True
        if from_status == BottleStatus.AT_TASTING and to_status == BottleStatus.BACK_IN_CELLAR:
            return True
        if from_status == BottleStatus.BACK_IN_CELLAR and to_status == BottleStatus.IN_CELLAR:
            return True
        return False

    def change_status(self, to_status: BottleStatus, reason: str) -> bool:
        if reason is None or reason.strip() == "":
            return False
        current = self.status
        if not self._check_transition(current, to_status):
            return False
        self.status = to_status
        if to_status == BottleStatus.AT_TASTING:
            self.tasting = Tasting(self.title, self.region, self.year)
        elif to_status == BottleStatus.BACK_IN_CELLAR:
            self.tasting = None
        self.transition_reason = reason.strip()
        return True


if __name__ == "__main__":
    bottle = Bottle("Chateau Margaux", "Bordeaux", 2015, quantity=2)
    print("Статус:", bottle.status.name)

    ok = bottle.change_status(BottleStatus.AT_TASTING, "Открыли на дегустацию")
    print("Переход в дегустацию:", ok)
    print("Заметки:", bottle.tasting)

    ok = bottle.change_status(BottleStatus.BACK_IN_CELLAR, "Возврат после дегустации")
    print("Возврат в погреб:", ok)

    ok = bottle.change_status(BottleStatus.IN_CELLAR, "")
    print("Переход без причины:", ok)

    ok = bottle.change_status(BottleStatus.AT_TASTING, "Нельзя из погреба напрямую")
    print("Запрещённый переход:", ok)
    print("Текущий статус:", bottle.status.name)
