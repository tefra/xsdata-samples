from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeatEquipmentVersionStructure(SpotEquipmentVersionStructure):
    """
    Type for a SEAT EQUIPMENT.

    Attributes:
        seat_back_height: Height of Seat back from seat bottom.
        seat_depth: Depth of Seat from front to back.
        is_foldup: Whether seat folds up. Default is false.
        is_reclining: Whether seat reclines. Default is false.
        maximum_recline: Maximum seat reclines angle in degrees.
        is_reversible: Whether seat can be reversed in direction.
            Default is false.
        can_rotate: Whether seat can be rotated. Default is false.
    """

    class Meta:
        name = "SeatEquipment_VersionStructure"

    seat_back_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "SeatBackHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    seat_depth: Decimal | None = field(
        default=None,
        metadata={
            "name": "SeatDepth",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_foldup: bool | None = field(
        default=None,
        metadata={
            "name": "IsFoldup",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    is_reclining: bool | None = field(
        default=None,
        metadata={
            "name": "IsReclining",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    maximum_recline: int | None = field(
        default=None,
        metadata={
            "name": "MaximumRecline",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    is_reversible: bool | None = field(
        default=None,
        metadata={
            "name": "IsReversible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    can_rotate: bool | None = field(
        default=None,
        metadata={
            "name": "canRotate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
