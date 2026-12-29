from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .direction_of_use_enumeration import DirectionOfUseEnumeration
from .place_equipment_version_structure import PlaceEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessEquipmentVersionStructure(PlaceEquipmentVersionStructure):
    """
    Type for an ACCESS EQUIPMENT.

    Attributes:
        width: Width of EQUIPMENT or entrance to EQUIPMENT (e.g. Lift).
        height: Height of EQUIPMENT or entrance to EQUIPMENT (e.g.
            Lift).
        direction_of_use: Direction in which EQUIPMENT. can be used.
            Default is both.
        passengers_per_minute: Number of passengers per minute that can
            use EQUIPMENT.
        relative_weighting: Relative weighting to be given to this item
            of EQUIPMENT.
        safe_for_guide_dog: Whether the access is safe for a guide dog.
            +v1.1
    """

    class Meta:
        name = "AccessEquipment_VersionStructure"

    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height: Decimal | None = field(
        default=None,
        metadata={
            "name": "Height",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    direction_of_use: DirectionOfUseEnumeration | None = field(
        default=None,
        metadata={
            "name": "DirectionOfUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "both",
        },
    )
    passengers_per_minute: int | None = field(
        default=None,
        metadata={
            "name": "PassengersPerMinute",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relative_weighting: int | None = field(
        default=None,
        metadata={
            "name": "RelativeWeighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    safe_for_guide_dog: bool | None = field(
        default=None,
        metadata={
            "name": "SafeForGuideDog",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
