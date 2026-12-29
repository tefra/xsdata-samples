from __future__ import annotations

from dataclasses import dataclass, field

from .help_point_equipment_version_structure import (
    HelpPointEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HelpPointEquipment(HelpPointEquipmentVersionStructure):
    """
    Specialisation of PASSENGER EQUIPMENT for HELP POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
