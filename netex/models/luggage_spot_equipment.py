from __future__ import annotations

from dataclasses import dataclass, field

from .luggage_spot_equipment_version_structure import (
    LuggageSpotEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotEquipment(LuggageSpotEquipmentVersionStructure):
    """
    A specialisation of SPOT EQUIPMENT describing the detailed properties
    of a LUGGAGE SPOT. +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
