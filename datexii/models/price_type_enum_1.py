from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class PriceTypeEnum1(StrEnum):
    PRICE_PER_MINUTE = "pricePerMinute"
    PRICE_PER_KG = "pricePerKg"
    PRICE_PER_KWH = "pricePerKWh"
    BASE_PRICE = "basePrice"
    FLAT_RATE = "flatRate"
    FREE = "free"
    OTHER = "other"
    EXTENDED = "_extended"
