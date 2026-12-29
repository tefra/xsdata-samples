from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LuggageChargingBasisEnumeration(StrEnum):
    """
    Allowed values for LUGGAGE CHARGING BASIS.
    """

    FREE = "free"
    CHARGED_BY_ITEM = "chargedByItem"
    CHARGED_BY_WEIGHT = "chargedByWeight"
    OTHER = "other"
