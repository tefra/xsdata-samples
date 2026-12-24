from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class AnimalPresenceTypeEnum1(StrEnum):
    ANIMALS_ON_THE_ROAD = "animalsOnTheRoad"
    HERD_OF_ANIMALS_ON_THE_ROAD = "herdOfAnimalsOnTheRoad"
    LARGE_ANIMALS_ON_THE_ROAD = "largeAnimalsOnTheRoad"
    SMALL_ANIMALS_ON_THE_ROAD = "smallAnimalsOnTheRoad"
    WILD_ANIMALS_ON_THE_ROAD = "wildAnimalsOnTheRoad"
    EXTENDED = "_extended"
