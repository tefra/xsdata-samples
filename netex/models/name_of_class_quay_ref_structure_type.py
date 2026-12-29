from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassQuayRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    Quay.
    """

    QUAY = "Quay"
    TAXI_STAND = "TaxiStand"
