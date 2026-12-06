# === Stage 15: Статусы записей ===
# Project: WineCellar
from enum import Enum


class BottleLifecycleStatus(Enum):
    BUY = "куплена"
    IN_CELLAR = "в погребе"
    OPENED = "открыта"
    TASTED = "дегустирована"
    FINISHED = "выпитая"
    DISCARDED = "выброшена"
    SPOILED = "испорчена"


TRANSITIONS = {
    BottleLifecycleStatus.BUY: [BottleLifecycleStatus.IN_CELLAR],
    BottleLifecycleStatus.IN_CELLAR: [BottleLifecycleStatus.OPENED, BottleLifecycleStatus.DISCARDED],
    BottleLifecycleStatus.OPENED: [BottleLifecycleStatus.TASTED, BottleLifecycleStatus.SPOILED, BottleLifecycleStatus.FINISHED],
    BottleLifecycleStatus.TASTED: [BottleLifecycleStatus.FINISHED],
    BottleLifecycleStatus.FINISHED: [],
    BottleLifecycleStatus.DISCARDED: [],
    BottleLifecycleStatus.SPOILED: [],
}


class BottleLifecycle:
    def __init__(self, status=BottleLifecycleStatus.BUY):
        if status not in TRANSITIONS:
            raise ValueError(f"Неизвестный статус бутылки: {status!r}")
        self.status = status

    def transitions(self):
        return list(TRANSITIONS[self.status])

    def can_transition(self, target):
        return target in TRANSITIONS[self.status]

    def transition(self, target):
        if not self.can_transition(target):
            raise ValueError(
                f"Переход из {self.status.value!r} в {target.value!r} не допустим"
            )
        self.status = target
        return self.status
