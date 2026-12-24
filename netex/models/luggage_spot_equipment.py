from __future__ import annotations

from dataclasses import dataclass, field

from .luggage_spot_equipment_version_structure import (
    LuggageSpotEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotEquipment(LuggageSpotEquipmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
