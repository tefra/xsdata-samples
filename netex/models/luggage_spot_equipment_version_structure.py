from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .luggage_spot_type_enumeration import LuggageSpotTypeEnumeration
from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotEquipmentVersionStructure(SpotEquipmentVersionStructure):
    """
    Type for a LUGGAGE SPOT EQUIPMENT.

    Attributes:
        luggage_spot_type: TYPE OF LUGGAGE SPOT
        headroom_for_luggage: Height available for LUGGAGE
        is_lockable: Whether LUGGAGE SPOT is lockable.
        has_door: Whether LUGGAGE SPOT is has a door.
    """

    class Meta:
        name = "LuggageSpotEquipment_VersionStructure"

    luggage_spot_type: LuggageSpotTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "LuggageSpotType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headroom_for_luggage: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeadroomForLuggage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_lockable: bool | None = field(
        default=None,
        metadata={
            "name": "IsLockable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    has_door: bool | None = field(
        default=None,
        metadata={
            "name": "HasDoor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
