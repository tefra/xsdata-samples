from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfTariffRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfTariff.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_TARIFF = "TypeOfTariff"
