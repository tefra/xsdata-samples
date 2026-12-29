from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSanitaryEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SanitaryEquipment.
    """

    SANITARY_EQUIPMENT = "SanitaryEquipment"
