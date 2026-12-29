from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassPreassignedFareProductRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    PreassignedFareProduct.
    """

    PREASSIGNED_FARE_PRODUCT = "PreassignedFareProduct"
    SUPPLEMENT_PRODUCT = "SupplementProduct"
