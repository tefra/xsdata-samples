from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .waiting_equipment_version_structure import (
    WaitingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeatingEquipmentVersionStructure(WaitingEquipmentVersionStructure):
    """
    Type for a SEATING EQUIPMENT.

    Attributes:
        arm_rest: Whether there is an armrest. +v1.1
        back_rest: Whether the seat has a backrest to rest your back
            (default is true). +v2.0
        seat_height: Height of the seating. +v1.1
    """

    class Meta:
        name = "SeatingEquipment_VersionStructure"

    arm_rest: bool | None = field(
        default=None,
        metadata={
            "name": "ArmRest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    back_rest: bool | None = field(
        default=None,
        metadata={
            "name": "BackRest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    seat_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "SeatHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
