from __future__ import annotations

from dataclasses import dataclass, field

from .ramp_equipment_version_structure import RampEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RampEquipment(RampEquipmentVersionStructure):
    """
    Specialisation of PLACE ACCESS EQUIPMENT for ramps (provides ramp
    characteristics like length, gradient, etc.).
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
