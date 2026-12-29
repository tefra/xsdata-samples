from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassValidableElementPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ValidableElementPrice.
    """

    VALIDABLE_ELEMENT_PRICE = "ValidableElementPrice"
