from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfDeliveryVariantRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfDeliveryVariant.
    """

    TYPE_OF_DELIVERY_VARIANT = "TypeOfDeliveryVariant"
    TYPE_OF_ENTITY = "TypeOfEntity"
