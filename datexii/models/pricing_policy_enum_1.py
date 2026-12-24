from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


class PricingPolicyEnum1(StrEnum):
    PRICE_PER_CHARGING_TIME = "pricePerChargingTime"
    PRICE_PER_DELIVERY_UNIT = "pricePerDeliveryUnit"
    CONTRACT = "contract"
    FLAT_RATE = "flatRate"
    UNKNOWN = "unknown"
    FREE = "free"
    OTHER = "other"
    EXTENDED = "_extended"
