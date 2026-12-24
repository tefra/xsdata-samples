from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class RateTypeEnum2(StrEnum):
    CONTRACT = "contract"
    DAILY = "daily"
    EVENT = "event"
    HOURLY = "hourly"
    EXTENDED = "_extended"
