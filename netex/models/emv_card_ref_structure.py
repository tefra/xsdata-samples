from __future__ import annotations

from dataclasses import dataclass, field

from .medium_access_device_ref_structure import MediumAccessDeviceRefStructure
from .name_of_class_emv_card_ref_structure_type import (
    NameOfClassEmvCardRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EmvCardRefStructure(MediumAccessDeviceRefStructure):
    """
    Type for a reference to a EMV CARD.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EmvCardRefStructure
    """

    name_of_ref_class: NameOfClassEmvCardRefStructureType = field(
        default=NameOfClassEmvCardRefStructureType.EMV_CARD,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
