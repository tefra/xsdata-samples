from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfBatteryChemistryRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfBatteryChemistry.
    """

    TYPE_OF_BATTERY_CHEMISTRY = "TypeOfBatteryChemistry"
    TYPE_OF_ENTITY = "TypeOfEntity"
