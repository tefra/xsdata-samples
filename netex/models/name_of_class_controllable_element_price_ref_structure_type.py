from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassControllableElementPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ControllableElementPrice.
    """

    CONTROLLABLE_ELEMENT_PRICE = "ControllableElementPrice"
