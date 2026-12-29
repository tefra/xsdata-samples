from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .site_equipment_version_structure import SiteEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WaitingEquipmentVersionStructure(SiteEquipmentVersionStructure):
    """
    Type for Waiting EQUIPMENT.

    Attributes:
        seats: Number of seats in Area.
        width: Width of area.
        length: Length of Area.
        height: Height of Area.
        step_free: Whether area is step free.
        wheelchair_area_width: Width of Wheelchair Area.
        wheelchair_area_length: Width of Wheelchair Area.
        smoking_allowed: Whether smoking is allowed in area.
        heated: Whether shelter has heating.
        air_conditioned: Whether shelter has air conditioning.
    """

    class Meta:
        name = "WaitingEquipment_VersionStructure"

    seats: int | None = field(
        default=None,
        metadata={
            "name": "Seats",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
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
    step_free: bool | None = field(
        default=None,
        metadata={
            "name": "StepFree",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_area_width: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairAreaWidth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_area_length: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairAreaLength",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    smoking_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "SmokingAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    heated: bool | None = field(
        default=None,
        metadata={
            "name": "Heated",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    air_conditioned: bool | None = field(
        default=None,
        metadata={
            "name": "AirConditioned",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
