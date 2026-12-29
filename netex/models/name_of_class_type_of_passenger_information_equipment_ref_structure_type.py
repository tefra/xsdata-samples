from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTypeOfPassengerInformationEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TypeOfPassengerInformationEquipment.
    """

    TYPE_OF_ENTITY = "TypeOfEntity"
    TYPE_OF_PASSENGER_INFORMATION_EQUIPMENT = (
        "TypeOfPassengerInformationEquipment"
    )
