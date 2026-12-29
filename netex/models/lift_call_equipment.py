from __future__ import annotations

from dataclasses import dataclass, field

from .lift_call_equipment_version_structure import (
    LiftCallEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LiftCallEquipment(LiftCallEquipmentVersionStructure):
    """
    Specialisation of PLACE ACCESS EQUIPMENT for calling LIFTs (provides
    specific characteristics that may differ from floor to floor like
    button height, door, etc.). +v1.3.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
