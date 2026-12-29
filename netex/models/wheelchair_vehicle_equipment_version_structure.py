from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .actual_vehicle_equipment_version_structure import (
    ActualVehicleEquipmentVersionStructure,
)
from .type_of_wheelchair_refs_rel_structure import (
    TypeOfWheelchairRefsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WheelchairVehicleEquipmentVersionStructure(
    ActualVehicleEquipmentVersionStructure
):
    """
    Type for a WHEELCHAIR VEHICLE EQUIPMENT.

    Attributes:
        has_wheelchair_spaces: Whether there are any wheelchair spaces.
            Should be true if Number of Wheelchair spaces is greater
            than zero.
        number_of_wheelchair_areas: Number of wheelchair places on
            vehicle.
        width_of_access_area: Width of Access Area.
        length_of_access_area: Length of Access Area.
        height_of_access_area: Height of Access Area.
        wheelchair_turning_circle: Diameter of the turning circle
            available for a wheelchair.
        companion_seat: Whether there is a companion seat.
        suitable_for: Wheelchair types for which EQUIPMENT is suitable.
            v2.0
    """

    class Meta:
        name = "WheelchairVehicleEquipment_VersionStructure"

    has_wheelchair_spaces: bool | None = field(
        default=None,
        metadata={
            "name": "HasWheelchairSpaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_wheelchair_areas: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfWheelchairAreas",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    width_of_access_area: Decimal | None = field(
        default=None,
        metadata={
            "name": "WidthOfAccessArea",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length_of_access_area: Decimal | None = field(
        default=None,
        metadata={
            "name": "LengthOfAccessArea",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    height_of_access_area: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightOfAccessArea",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_turning_circle: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairTurningCircle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    companion_seat: bool | None = field(
        default=None,
        metadata={
            "name": "CompanionSeat",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suitable_for: TypeOfWheelchairRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "suitableFor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
