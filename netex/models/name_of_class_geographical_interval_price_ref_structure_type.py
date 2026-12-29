from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGeographicalIntervalPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GeographicalIntervalPrice.
    """

    GEOGRAPHICAL_INTERVAL_PRICE = "GeographicalIntervalPrice"
